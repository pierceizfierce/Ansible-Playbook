"""Batch 3: safe offline syntax/render checks and guards for two native playbooks."""
from pathlib import Path
import json
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
def extra(values):return ["-e",json.dumps(values)]
rolling="rolling-deployment/rollout.yml"
host="linux-container-host/provision.yml"
host_inv="linux-container-host/inventory.example.yml"
def case(play,label,args,expected,marker,inventory="localhost,"):
    return (play,label,args,expected,marker,inventory)
# Valid-looking digests are synthetic only; never contacted.
live={"run_mode":"apply","kube_context":"atlas-lab","kubeconfig_path":"mock",
      "expected_current_image":"registry.example.com/web@sha256:"+"a"*64,
      "new_image":"registry.example.com/web@sha256:"+"b"*64}
cases=[
 case(rolling,"syntax",["--syntax-check"],0,None),
 case(rolling,"render",[],0,"proposed_image"),
 case(rolling,"protected namespace",extra({"target_namespace":"kube-system"}),2,"Invalid"),
 case(rolling,"identical image",extra({"new_image":"registry.example.invalid/team/web:v1"}),2,"Invalid"),
 case(rolling,"missing confirmation",extra(live),2,"Live rollout requires"),
 case(rolling,"acknowledgement required",extra(dict(live,confirm_context="atlas-lab")),2,"Live rollout requires"),
 case(rolling,"check requires --check",extra(dict(live,run_mode="check")),2,"Live rollout requires"),
 case(host,"syntax",["--syntax-check"],0,None,host_inv),
 case(host,"offline render",[],0,"Would ensure containerd",host_inv),
 case(host,"unapproved host",["--check",*extra({"run_mode":"check"})],2,"explicit inventory allowlist",host_inv),
 case(host,"missing apply acknowledgement",extra({"run_mode":"apply","approved_hosts":["atlas-linux-lab"]}),2,"explicit inventory allowlist",host_inv),
 case(host,"invalid run mode",extra({"run_mode":"unsupported"}),2,"explicit inventory allowlist",host_inv),
]
def main():
    failures=[]
    for play,label,args,expected,marker,inventory in cases:
        try:
            proc=subprocess.run(["ansible-playbook","-i",inventory,play,*args],cwd=ROOT,
                                capture_output=True,text=True,timeout=90)
            out=proc.stdout+proc.stderr
            if proc.returncode!=expected or (marker and marker not in out):
                failures.append(f"{play} {label}: expected {expected}, got {proc.returncode}\n{out}")
            else:print(f"PASS {play}: {label}")
        except (OSError,subprocess.TimeoutExpired) as exc:failures.append(f"{play} {label}: {type(exc).__name__}")
    print(f"Cases: {len(cases)}; unexpected failures: {len(failures)}")
    for f in failures:print(f,file=sys.stderr)
    return int(bool(failures))
if __name__=="__main__":raise SystemExit(main())
