"""Offline guardrail and TLS expiry tests; no SSH or TLS connection."""
from pathlib import Path
import subprocess,json,sys,importlib.util,ssl
root=Path(__file__).parent
cases=[]
for folder,play in [("azure-vm-configuration","configure.yml"),("linux-network-hardening","harden.yml")]:
 path=f"{folder}/{play}";inv=f"{folder}/inventory.example.yml"
 cases.extend([(path,inv,["--syntax-check"],0,None),(path,inv,[],0,"Would configure"),(path,inv,["-e",'{"run_mode":"apply"}'],2,"Unapproved")])
cases.extend([("kubernetes-certificate-audit/audit.yml","localhost,",["--syntax-check"],0,None),("kubernetes-certificate-audit/audit.yml","localhost,",[],0,"Would verify"),("kubernetes-certificate-audit/audit.yml","localhost,",["-e",'{"run_mode":"read"}'],2,"unconfirmed")])
failed=0
for play,inv,args,expected,marker in cases:
 p=subprocess.run(["ansible-playbook","-i",inv,play,*args],cwd=root,capture_output=True,text=True,timeout=90)
 if p.returncode!=expected or marker and marker not in p.stdout+p.stderr:
  failed+=1;print("FAIL",play,args,p.stdout,p.stderr)
 else:print("PASS",play,args,flush=True)
spec=importlib.util.spec_from_file_location("audit_tls",root/"kubernetes-certificate-audit/audit_tls.py")
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
cert={"notAfter":"Jan 31 00:00:00 2027 GMT"}
now=ssl.cert_time_to_seconds("Jan  1 00:00:00 2027 GMT")
assert module.assess(cert,30,now)["healthy"]
assert not module.assess(cert,31,now)["healthy"]
print(f"{len(cases)+2} offline cases, unexpected failures: {failed}")
raise SystemExit(bool(failed))
