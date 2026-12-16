"""Diff JSON-LD snapshots using stable top-level @id values."""
import json, sys

before = {"@graph":[{"@id":"#hotel","@type":"Hotel","name":"Cedar Bay",
           "checkinTime":"16:00","address":{"addressCountry":"US","addressLocality":"Miami"}},
           {"@id":"#spa","@type":"DaySpa","name":"Cedar Spa"}]}
after = [{"@id":"#hotel","@type":"Hotel","name":"Cedar Bay","checkinTime":"15:00",
          "address":{"addressCountry":"US"}}]

def index(data):
    if isinstance(data, dict):
        data = data.get("@graph", [data])
    result = {}
    for node in data:
        uid = node.get("@id")
        if not uid or uid in result:
            raise ValueError("Each top-level entity needs a unique, stable @id")
        result[uid] = node
    return result

def diff(a,b,path=""):
    if isinstance(a,dict) and isinstance(b,dict):
        for key in sorted(a.keys() | b.keys()):
            field = path + "/" + key.replace("~","~0").replace("/","~1")
            if key not in b:
                yield "removed",field,a[key],None
            elif key not in a:
                yield "added",field,None,b[key]
            else:
                yield from diff(a[key],b[key],field)
    elif type(a) != type(b) or a != b:
        yield "changed",path,a,b

def read(path):
    with open(path,encoding="utf8") as f:
        return json.load(f)

if __name__ == "__main__":
    if len(sys.argv)==3:
        before,after=map(read,sys.argv[1:])
    elif len(sys.argv)!=1:
        sys.exit("Pass two JSON files or no arguments")
    changes=list(diff(index(before),index(after)))
    for event,path,old,new in changes:
        print(event,path,json.dumps(old,ensure_ascii=False),"->",json.dumps(new,ensure_ascii=False))
    print(len(changes),"differences")
    if changes and len(sys.argv)==3:
        sys.exit(1)
