from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess, json, sys
root=Path(__file__).resolve().parent
labs=sorted(root.glob("*/*/validate.yml"))
assert len(labs)==60
def test(p):
    first=next(iter(json.loads((p.parent/"healthy.json").read_text())["evidence"]))
    cases=[("healthy",["-e","@healthy.json"],0,"failed=0"),("unhealthy",["-e","@unhealthy.json"],2,f"{first} is missing, invalid or outside the lab threshold."),("missing",[],2,"Evidence must be a mapping.")]
    failures=[]
    for label, args, expected, marker in cases:
        try:
            proc=subprocess.run(["ansible-playbook","-i","localhost,","validate.yml",*args],cwd=p.parent,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=120)
            if proc.returncode!=expected or marker not in proc.stdout:
                failures.append(f"{p.parent.name} {label}: expected exit {expected}, got {proc.returncode}\n{proc.stdout}")
        except subprocess.TimeoutExpired:
            failures.append(f"{p.parent.name} {label}: timed out")
    return failures
all_failures=[]
with ThreadPoolExecutor(max_workers=6) as pool:
    for i, failures in enumerate(pool.map(test,labs),1):
        all_failures.extend(failures)
        if i%10==0: print(f"Completed {i}/60 labs; unexpected cases: {len(all_failures)}",flush=True)
print(f"Ansible labs: {len(labs)}; cases: {len(labs)*3}; unexpected failures: {len(all_failures)}")
for fail in all_failures: print(fail)
sys.exit(bool(all_failures))
