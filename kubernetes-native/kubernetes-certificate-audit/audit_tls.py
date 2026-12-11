"""Inspect a TLS endpoint with normal CA and hostname validation."""
import argparse,ssl,socket,time,json,re,ipaddress
def assess(cert,minimum_days,now=None):
    expires=ssl.cert_time_to_seconds(cert["notAfter"])
    remaining=(expires-(time.time() if now is None else now))/86400
    return {"days_remaining":round(remaining,2),"healthy":remaining>=minimum_days}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--endpoint",required=True);p.add_argument("--servername",required=True)
    p.add_argument("--port",type=int,default=443);p.add_argument("--minimum-days",type=int,default=30);p.add_argument("--ca-file")
    a=p.parse_args()
    if not 1<=a.port<=65535 or not 1<=a.minimum_days<=365:p.error("Invalid port or threshold.")
    if not re.fullmatch(r"[A-Za-z0-9.-]+",a.servername):p.error("Explicit DNS server name required.")
    try:
        ctx=ssl.create_default_context(cafile=a.ca_file)
        with socket.create_connection((a.endpoint,a.port),timeout=5) as conn:
            with ctx.wrap_socket(conn,server_hostname=a.servername) as tls:
                result=assess(tls.getpeercert(),a.minimum_days)
        print(json.dumps(result));return 0 if result["healthy"] else 1
    except (OSError,ValueError,KeyError):
        print(json.dumps({"healthy":False,"status":"TLS_VALIDATION_OR_CONNECTION_FAILED"}));return 2
if __name__=="__main__":raise SystemExit(main())
