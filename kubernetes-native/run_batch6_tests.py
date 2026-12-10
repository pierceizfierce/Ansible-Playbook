"""Mock render, guardrail and private snapshot tests. No cloud calls/SSH."""
from pathlib import Path
import json,subprocess,sys,importlib.util,tempfile
root=Path(__file__).parent
cases=[]
for folder,play in [("gcp-vm-configuration","configure.yml"),("infrastructure-patch-automation","patch.yml")]:
 path=f"{folder}/{play}";inv=f"{folder}/inventory.example.yml"
 cases.extend([(path,inv,["--syntax-check"],0,None),(path,inv,[],0,"Would configure"),(path,inv,["-e",'{"run_mode":"apply"}'],2,"Unapproved")])
cases.append(("infrastructure-patch-automation/patch.yml","infrastructure-patch-automation/inventory.example.yml",["--check","-e",json.dumps({"run_mode":"check","approved_hosts":["atlas-linux-lab"],"packages":["*"]})],2,"Unapproved"))
cases.extend([("hybrid-network-backup/backup.yml","localhost,",["--syntax-check"],0,None),("hybrid-network-backup/backup.yml","localhost,",[],0,"Would collect"),("hybrid-network-backup/backup.yml","localhost,",["-e",'{"run_mode":"read"}'],2,"Explicit scopes")])
failed=0
for play,inv,args,expected,marker in cases:
 p=subprocess.run(["ansible-playbook","-i",inv,play,*args],cwd=root,capture_output=True,text=True,timeout=90)
 if p.returncode!=expected or marker and marker not in p.stdout+p.stderr:failed+=1;print("FAIL",play,args,p.stdout,p.stderr)
 else:print("PASS",play,args,flush=True)
spec=importlib.util.spec_from_file_location("snapshot",root/"hybrid-network-backup/snapshot.py");m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
data=m.snapshot({"name":"mock","addressSpace":{"addressPrefixes":["10.60.0.0/16"]}},[{"name":"mock","ipCidrRange":"10.70.0.0/24"}],[{"name":"branch","cidr":"10.80.0.0/24"}])
assert len(data["onprem"])==1
with tempfile.TemporaryDirectory() as tmp:
 p=Path(tmp)/"snapshot.json";m.save(p,data);assert json.loads(p.read_text())==data
 try:m.save(p,data)
 except FileExistsError:pass
 else:raise AssertionError("Backup unexpectedly overwritten")
 p.parent.chmod(0o755)
 try:m.save(p.parent/"other.json",data)
 except ValueError:pass
 else:raise AssertionError("Insecure directory accepted")
print(f"{len(cases)+4} offline cases, unexpected failures: {failed}")
raise SystemExit(bool(failed))
