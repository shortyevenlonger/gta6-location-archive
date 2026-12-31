"""Reads a "New check" form from a GitHub issue.
  python submission.py check    writes the reply for the person who sent it
  python submission.py approve  saves it as additions/issue-<number>.csv
The form is text from strangers: it is only ever read as data."""
import csv,json,os,re,sys
import build,rules
LABELS={"gtadb number":"gtadb_id","Game building name":"game_building","Coordinates of the real place":"coords","Real place name":"real_place","Address":"address","Status":"status","How checked":"how_checked","Date of the picture you used":"imagery_date","Reason":"reason","Confidence %":"confidence_percent","Link":"link","Your name or handle":"contributor"}
def parse(body):
    r={}; key=None; twice=[]
    for line in (body or "").replace("\r","").split("\n"):
        m=re.fullmatch(r"### (.+?)\s*",line); n=m and m.group(1)
        if n in LABELS or n=="Before you send": key=LABELS.get(n,"_"); twice+=[n] if key in r else []; r.setdefault(key,[]); continue
        if key: r[key].append(line)
    r={k:re.sub(r"\s+"," "," ".join(v)).strip() for k,v in r.items()}; r={k:"" if v=="_No response_" else v for k,v in r.items()}
    agreed="[x]" in r.pop("_","").lower(); c=r.pop("coords",""); m=re.fullmatch(r"\(?\s*(-?\d+(?:\.\d+)?)\s*[, ]\s*(-?\d+(?:\.\d+)?)\s*\)?",c)
    r["lat"],r["lon"]=m.groups() if m else (c,c)
    d=re.fullmatch(r"[Ll]?\s*(\d+)",r.get("gtadb_id","")); r["gtadb_id"]="L"+d.group(1) if d else r.get("gtadb_id","")
    for k in("status","how_checked"):                       # accept "a+ · Sharp aerial" or "not a match"
        v=r.get(k,"").split("·")[0].strip(); r[k]=next((x for x in (rules.STATUS if k=="status" else rules.HOW) if x.lower()==v.lower()),v)
    r["confidence_percent"]=r.get("confidence_percent","").rstrip("% ")
    e=rules.problems(r)+[f"The heading \"{n}\" appears twice" for n in twice]
    if not agreed: e.append("The box agreeing to publish needs a tick")
    return r,e
def plain(s): return re.sub(r"([\\`*_{}\[\]()#+!|<>@~])",r"\\\1",str(s)).replace("\\@","@\u200b")   # no links, pictures or pings from the form
def reply(r,e,w):
    if e: return "**Not ready yet.** Please edit the form above and fix:\n\n"+"\n".join("- "+plain(x) for x in e)+"\n\nThis reply updates itself after you save."
    return ("**The form is complete.** A reviewer will look at it.\n\n"+f"Checked for {plain(r['gtadb_id'])}: {plain(r['status'])}, at {r['lat']}, {r['lon']} ([map](https://www.google.com/maps/search/?api=1&query={r['lat']},{r['lon']}))\n\n"
        +("**For the reviewer to look at:**\n\n"+"\n".join("- "+plain(x) for x in w)+"\n\n" if w else "")+"Reviewers: add the label `approved` to publish it as unreviewed, or `confirmed` if you checked the place yourself.")
def main(mode):
    ev=json.load(open(os.environ["GITHUB_EVENT_PATH"],encoding="utf-8")); i=ev["issue"]; r,e=parse(i["body"])
    if mode=="check": print(reply(r,e,rules.warnings(r,build.existing(build.load())))); return 0
    if e: print("Not published. "+"; ".join(e)); return 1
    r["date_checked"]=i["created_at"][:10]; r["reviewed_by"]=ev["sender"]["login"] if ev["label"]["name"]=="confirmed" else ""
    with open(f"{build.R}/additions/issue-{int(i['number'])}.csv","w",newline="",encoding="utf-8-sig") as f: w=csv.DictWriter(f,rules.FIELDS,extrasaction="ignore",restval=""); w.writeheader(); w.writerow(r)
    print("Saved."); return 0
if __name__=="__main__": sys.stdout.reconfigure(encoding="utf-8"); sys.exit(main(sys.argv[1]))
