"""Offline render and rejection checks; no remote host or cluster is accessed."""
import subprocess,json
from pathlib import Path
root=Path(__file__).parent
cases=[
("container-runtime-configuration/configure.yml","container-runtime-configuration/inventory.example.yml",["--syntax-check"],0,None),
("container-runtime-configuration/configure.yml","container-runtime-configuration/inventory.example.yml",[],0,"Would configure HTTPS"),
("container-runtime-configuration/configure.yml","container-runtime-configuration/inventory.example.yml",["-e",json.dumps({"registry":"../unsafe"})],2,"Invalid registry"),
("container-runtime-configuration/configure.yml","container-runtime-configuration/inventory.example.yml",["-e",json.dumps({"run_mode":"apply"})],2,"unapproved host"),
("kubernetes-health-validation/validate.yml","localhost,",["--syntax-check"],0,None),
("kubernetes-health-validation/validate.yml","localhost,",[],0,"Would validate pre"),
("kubernetes-health-validation/validate.yml","localhost,",["-e",json.dumps({"phase":"post"})],0,"Would validate post"),
("kubernetes-health-validation/validate.yml","localhost,",["-e",json.dumps({"run_mode":"read"})],2,"Live read requires"),
("kubernetes-health-validation/validate.yml","localhost,",["-e",json.dumps({"phase":"invalid"})],2,"Invalid scope"),
]
failed=0
for play,inv,args,expected,marker in cases:
 p=subprocess.run(["ansible-playbook","-i",inv,play,*args],cwd=root,capture_output=True,text=True,timeout=90)
 if p.returncode!=expected or (marker and marker not in p.stdout+p.stderr):
  print("FAIL",play,args,p.returncode,p.stdout,p.stderr);failed+=1
 else:print("PASS",play,args,flush=True)
print(f"{len(cases)} cases; unexpected failures: {failed}")
raise SystemExit(bool(failed))
