# Created and owned by Shoukhin.
import argparse,json
def uint(x,hi=2**63-1):
    if type(x) is not int or not 0<=x<=hi:raise ValueError("invalid integer")
    return x
def positive(x,hi=2**63-1):
    if uint(x,hi)==0:raise ValueError("positive integer required")
    return x
def label(x,limit=256):
    if not isinstance(x,str) or not x.strip() or len(x)>limit:raise ValueError("invalid label")
    return x
def rows(x,limit=100000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid inventory")
    return x
def unique_labels(x):
    values=[label(v) for v in rows(x)]
    if len(values)!=len(set(values)):raise ValueError("duplicate label")
    return values
def pairs(xs):
    d={}
    for k,v in xs:
        if k in d:raise ValueError("duplicate JSON key")
        d[k]=v
    return d
def reject(_):raise ValueError("nonfinite JSON")
def ceil(a,b):return (a+b-1)//b
def run(d):
    seen=set();out=[]
    for x in rows(d["tensors"],100000):
        i=label(x["id"]);n=positive(x["parameters"]);bits=positive(x["bits"],64);g=positive(x["group_size"]);m=uint(x["metadata_bytes"],65536);a=positive(x["alignment"],1048576)
        if i in seen:raise ValueError("duplicate tensor")
        seen.add(i);packed=ceil(n*bits,8);meta=ceil(n,g)*m;total=ceil(packed+meta,a)*a
        out.append({"id":i,"packed_bytes":packed,"metadata_bytes":meta,"aligned_bytes":total})
    return {"total_bytes":sum(x["aligned_bytes"] for x in out),"tensors":sorted(out,key=lambda x:x["id"])}

def main():
    p=argparse.ArgumentParser();p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:d=json.load(f,object_pairs_hook=pairs,parse_constant=reject)
        if not isinstance(d,dict):raise ValueError("object required")
        r=run(d);print(json.dumps(r,indent=2,allow_nan=False))
        return 0
    except (ValueError,TypeError,KeyError,OSError,OverflowError,RecursionError):p.error("invalid input inventory")
if __name__=="__main__":raise SystemExit(main())
