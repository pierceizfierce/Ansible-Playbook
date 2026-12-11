"""Create an exclusive, private topology snapshot of approved cloud and on-prem scopes."""
import argparse,json,subprocess,ipaddress,os,re,stat
from pathlib import Path
def identifier(v):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.()-]{0,126}",v):raise argparse.ArgumentTypeError("Invalid scope identifier.")
    return v
def read(command):
    result=subprocess.run(command,capture_output=True,text=True,timeout=120)
    if result.returncode:raise ValueError("CLI failed.")
    return json.loads(result.stdout)
def snapshot(azure,gcp,onprem):
    if not isinstance(gcp,list) or len(gcp)>=501 or not isinstance(onprem,list) or len(onprem)>500:raise ValueError("Incomplete or oversized inventory.")
    def cidr(value):return str(ipaddress.ip_network(value,strict=True))
    return {"azure":{"name":azure["name"],"address_ranges":[cidr(x) for x in azure["addressSpace"]["addressPrefixes"]]},
            "gcp":[{"name":x["name"],"primary":cidr(x["ipCidrRange"]),"secondary":[cidr(y["ipCidrRange"]) for y in x.get("secondaryIpRanges",[])]} for x in gcp],
            "onprem":[{"name":x["name"],"cidr":cidr(x["cidr"])} for x in onprem]}
def save(path,data):
    parent=path.parent
    if not path.is_absolute() or parent.is_symlink() or not parent.is_dir():raise ValueError("Require absolute path in a private existing directory.")
    info=parent.stat()
    if info.st_uid!=os.getuid() or stat.S_IMODE(info.st_mode)&0o077:raise ValueError("Output directory must be owned by current user and mode 0700.")
    # Exclusive create; avoid clobbering an existing backup or following a final symlink.
    fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,"w",encoding="utf-8") as file:json.dump(data,file,indent=2);file.write("\n")
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("subscription","resource-group","vnet","project","network"):p.add_argument("--"+n,required=True,type=identifier)
    p.add_argument("--onprem-file",required=True,type=Path);p.add_argument("--output",required=True,type=Path)
    a=p.parse_args()
    try:
        az=read(["az","network","vnet","show","--subscription",a.subscription,"--resource-group",a.resource_group,"--name",a.vnet,"--output","json","--only-show-errors"])
        gcp=read(["gcloud","compute","networks","subnets","list","--project",a.project,"--network",a.network,"--limit=501","--format=json","--quiet"])
        data=snapshot(az,gcp,json.loads(a.onprem_file.read_text(encoding="utf-8")))
        save(a.output,data);print(json.dumps({"status":"snapshot_saved","gcp_subnets":len(data["gcp"]),"onprem_ranges":len(data["onprem"])}));return 0
    except Exception:
        print(json.dumps({"status":"snapshot_failed","message":"Check CLI, scope, private output permissions and evidence format."}));return 2
if __name__=="__main__":raise SystemExit(main())
