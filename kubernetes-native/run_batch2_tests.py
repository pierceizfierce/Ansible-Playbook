"""Offline Batch 2 checks: syntax, rendering, scoped input and live-access gates."""
from pathlib import Path
import json
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
def extra(values):
    return ["-e",json.dumps(values)]
cases=[
 ("namespace-rbac/reconcile.yml","syntax",["--syntax-check"],0,None),
 ("namespace-rbac/reconcile.yml","render",[],0,'"kind": "RoleBinding"'),
 ("namespace-rbac/reconcile.yml","protected namespace",extra({"target_namespace":"kube-system"}),2,"Invalid"),
 ("namespace-rbac/reconcile.yml","refuse default identity",extra({"service_account":"default"}),2,"Invalid"),
 ("namespace-rbac/reconcile.yml","unconfirmed apply",extra({"run_mode":"apply","kube_context":"lab","kubeconfig_path":"mock"}),2,"Live access requires"),
 ("namespace-rbac/reconcile.yml","RBAC acknowledgement required",extra({"run_mode":"apply","kube_context":"lab","confirm_context":"lab","kubeconfig_path":"mock"}),2,"RBAC apply requires"),
 ("namespace-rbac/reconcile.yml","check mode required",extra({"run_mode":"check","kube_context":"lab","kubeconfig_path":"mock"}),2,"Live access requires"),
 ("configmap-management/reconcile.yml","syntax",["--syntax-check"],0,None),
 ("configmap-management/reconcile.yml","render",[],0,'"TIMEOUT_SECONDS": "30"'),
 ("configmap-management/reconcile.yml","custom settings",extra({"log_level":"DEBUG","feature_enabled":True,"timeout_seconds":10}),0,'"FEATURE_ENABLED": "true"'),
 ("configmap-management/reconcile.yml","invalid timeout",extra({"timeout_seconds":0}),2,"Invalid"),
 ("configmap-management/reconcile.yml","protected namespace",extra({"target_namespace":"default"}),2,"Invalid"),
 ("configmap-management/reconcile.yml","unconfirmed apply",extra({"run_mode":"apply","kube_context":"lab","kubeconfig_path":"mock"}),2,"Live access requires"),
 ("configmap-management/reconcile.yml","check mode required",extra({"run_mode":"check","kube_context":"lab","kubeconfig_path":"mock"}),2,"Live access requires"),
]
def main():
    failures=[]
    for play,label,args,expected,marker in cases:
        try:
            proc=subprocess.run(["ansible-playbook","-i","localhost,",play,*args],cwd=ROOT,
                capture_output=True,text=True,timeout=90)
            output=proc.stdout+proc.stderr
            if proc.returncode!=expected or (marker and marker not in output):
                failures.append(f"{play} {label}: expected {expected}, received {proc.returncode}\n{output}")
            else:
                print(f"PASS {play}: {label}")
        except (OSError,subprocess.TimeoutExpired) as exc:
            failures.append(f"{play} {label}: {type(exc).__name__}")
    print(f"Cases: {len(cases)}; unexpected failures: {len(failures)}")
    for failure in failures:
        print(failure,file=sys.stderr)
    return int(bool(failures))
if __name__=="__main__":
    raise SystemExit(main())
