#!/usr/bin/env python3
import argparse,hashlib,json,pathlib,sys
def hashes(path):
    data=pathlib.Path(path).read_bytes();return {n:hashlib.new(n,data).hexdigest() for n in ("sha256","sha512","sha1","md5")}
def verify(path,expected):
    h=hashes(path);exp=expected.strip().lower();return {"file":str(path),"match":exp in h.values(),"hashes":h}
def main():
    a=argparse.ArgumentParser();a.add_argument("file");a.add_argument("--expected");a.add_argument("--json",action="store_true");x=a.parse_args()
    r=verify(x.file,x.expected) if x.expected else {"file":x.file,"hashes":hashes(x.file)}
    print(json.dumps(r,indent=2) if x.json else "\n".join([r["file"]]+[f"{k}: {v}" for k,v in r["hashes"].items()]+([f"MATCH: {r['match']}"] if x.expected else [])));return 0
if __name__=="__main__":sys.exit(main())
