"""Builds the website into _site from source/*.csv and additions/*.csv. Needs only Python 3.8 or later.
Stops with an error, and publishes nothing, if any check breaks a rule."""
import csv,datetime,glob,hashlib,json,os,re,shutil,sys
import counties,rules
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load():
    T={n:rules.read(f"{R}/source/{n}.csv") for n in("checks","real_places","game_buildings","sweeps","needs_fixing")}
    for p in T["real_places"]:
        for k in("lat","lon"): p[k]=float(p[k]) if p[k] else ""
    T["places_index"]=rules.read(f"{R}/source/places_index.csv")      # places worth checking, never checks
    for p in T["places_index"]:
        for k in("lat","lon"): p[k]=float(p[k])
    return T
def existing(T):
    P={p["real_place_id"]:p for p in T["real_places"]}
    return [(c["check_id"],c["gtadb_id"],c["status"],P[c["real_place_id"]]["lat"],P[c["real_place_id"]]["lon"]) for c in T["checks"] if not c["superseded_by"] and P[c["real_place_id"]]["lat"]!=""]
def add(T):
    bad=[]; F=counties.Finder(f"{R}/build/us_counties_2021_census.zip"); G={g["gtadb_id"] for g in T["game_buildings"]}
    for fp in sorted(glob.glob(f"{R}/additions/*.csv")):
        f=os.path.basename(fp)
        if f=="template.csv": continue
        for i,r in enumerate(rules.read(fp),1):
            e=rules.problems(r)
            if e: bad.append(f"additions/{f} row {i}: "+"; ".join(e)); continue
            k=re.sub(r"[^A-Za-z0-9]+","-",f[:-4]).strip("-")+f"-{i}"; la,lo=float(r["lat"]),float(r["lon"]); c,_=F.find(la,lo)
            if r["gtadb_id"] not in G: G.add(r["gtadb_id"]); T["game_buildings"].append({**dict.fromkeys(T["game_buildings"][0],""),"gtadb_id":r["gtadb_id"],"name":r.get("game_building",""),"status":"Not searched","source":"Added by a contributor"})
            p=dict.fromkeys(T["real_places"][0],""); p.update(real_place_id="RP-add-"+k,name=r.get("real_place",""),address=r.get("address",""),lat=la,lon=lo,position_source="contributor",map_link=f"https://www.google.com/maps/search/?api=1&query={la},{lo}",source=f"additions/{f}")
            if c: p.update(county=c["name"],county_fips=c["fips"],state=c["state"],country="USA")
            q=dict.fromkeys(T["checks"][0],""); q.update({x:r.get(x,"") for x in("gtadb_id","status","how_checked","imagery_date","reason","confidence_percent","link","date_checked")},check_id=f"{r['gtadb_id']}-add-{k}",real_place_id=p["real_place_id"],who_checked=r["contributor"],source=f"additions/{f}",review_state=f"confirmed by {r['reviewed_by']}" if r.get("reviewed_by") else "unreviewed")
            T["real_places"].append(p); T["checks"].append(q)
    return bad
def validate(T):
    bad=[]; P={p["real_place_id"] for p in T["real_places"]}; G={g["gtadb_id"] for g in T["game_buildings"]}; I=[c["check_id"] for c in T["checks"]]; S=set(I)
    if len(S)!=len(I): bad.append("Two checks share the same ID")
    if len(P)!=len(T["real_places"]): bad.append("Two places share the same ID")
    for c in T["checks"]:
        if c["real_place_id"] not in P or c["gtadb_id"] not in G: bad.append(c["check_id"]+": its place or game building is missing")
        if c["status"] not in rules.STATUS+["Not sure it was looked at"]: bad.append(c["check_id"]+": unknown status")
        if c["superseded_by"] and c["superseded_by"] not in S: bad.append(c["check_id"]+": replaced by a check that doesn't exist")
    X=[p["index_id"] for p in T["places_index"]]
    if len(set(X))!=len(X): bad.append("Two places on the churches and water towers list share the same ID")
    bad+=[p["index_id"]+": unknown type, or not in Florida" for p in T["places_index"] if p["kind"] not in rules.KINDS or not(24<p["lat"]<31.1 and -88<p["lon"]<-79.8)]
    for d,_,fs in os.walk(R):
        if any(x in d for x in(".git"+os.sep,"_site")): continue
        bad+=[f"Picture in the project: {f}. Photos need permission first" for f in fs if re.search(r"\.(jpe?g|png|gif|webp|heic|bmp)$",f,re.I)]
    return bad
def pack(rows,cols):
    o=dict(n=len(rows),c={})
    for k in cols:
        v=[r.get(k,"") for r in rows]; u=list(dict.fromkeys(v))
        if u in([""],[]): continue
        if len(u)<len(v)*.6 or len(u)<200: m={x:i for i,x in enumerate(u)}; o["c"][k]=dict(d=u,i=[m[x] for x in v])
        else: o["c"][k]=dict(v=v)
    return o
def safe(v): return "'"+v if isinstance(v,str) and (v[:1] in("=","+","@") or v[:1]=="-" and not re.fullmatch(r"-[\d.]+",v)) else v   # stops spreadsheets running it as a formula
def write(T,out):
    shutil.rmtree(out,ignore_errors=True); shutil.copytree(f"{R}/web",out)
    for d in("data","reports","additions"): os.makedirs(f"{out}/{d}")
    P={p["real_place_id"]:p for p in T["real_places"]}
    def table(path,rows,drop=()):
        F=[k for k in rows[0] if k not in drop]
        with open(f"{out}/{path}.csv","w",newline="",encoding="utf-8-sig") as f: w=csv.writer(f); w.writerow(F); w.writerows([[safe(r.get(k,"")) for k in F] for r in rows])
        return [{k:r.get(k,"") for k in F} for r in rows]
    for n in("checks","real_places","game_buildings","sweeps"):
        rows=table("data/"+n,T[n],("states","wide")); json.dump(rows,open(f"{out}/data/{n}.json","w",encoding="utf-8"),ensure_ascii=False,indent=0)
        if n in("checks","real_places"): json.dump(dict(type="FeatureCollection",features=[dict(type="Feature",geometry=dict(type="Point",coordinates=[P[r["real_place_id"]]["lon"],P[r["real_place_id"]]["lat"]]),properties=r) for r in rows if P[r["real_place_id"]]["lat"]!=""]),open(f"{out}/data/{n}.geojson","w",encoding="utf-8"),ensure_ascii=False)
    rows=table("data/places_index",T["places_index"]); json.dump(rows,open(f"{out}/data/places_index.json","w",encoding="utf-8"),ensure_ascii=False,indent=0)
    json.dump(dict(type="FeatureCollection",features=[dict(type="Feature",geometry=dict(type="Point",coordinates=[r["lon"],r["lat"]]),properties=r) for r in rows]),open(f"{out}/data/places_index.geojson","w",encoding="utf-8"),ensure_ascii=False)
    table("reports/needs_fixing",T["needs_fixing"]); shutil.copy2(f"{R}/additions/template.csv",f"{out}/additions/template.csv")
    repo=os.environ.get("GITHUB_REPOSITORY") or json.load(open(f"{R}/build/config.json"))["repository"]
    c=lambda n:[k for k in T[n][0] if k!="map_link"]
    js=lambda x:json.dumps(x,ensure_ascii=False,separators=(",",":")).replace("</","<\\/").replace("\u2028"," ").replace("\u2029"," ")
    px="window.PLACES="+js(pack(T["places_index"],["index_id","kind","name","address","lat","lon","county","denomination","footprint_m2","height_m","condition"]))+";"      # its own file, so the site only loads it when needed
    with open(f"{out}/site/places-data.js","w",encoding="utf-8",newline="\n") as f: f.write(px)
    index=dict(n=len(T["places_index"]),kinds={k:sum(p["kind"]==k for p in T["places_index"]) for k in rules.KINDS},v=hashlib.sha256(px.encode()).hexdigest()[:10])
    db=dict(public=True,places_index=index,repo=repo,games=pack(T["game_buildings"],c("game_buildings")),places=pack(T["real_places"],c("real_places")),checks=pack(T["checks"],c("checks")),sweeps=pack(T["sweeps"],c("sweeps")),issues=pack(T["needs_fixing"],["kind","record","detail"]),built=str(datetime.date.today()))
    with open(f"{out}/site/data.js","w",encoding="utf-8") as f: f.write("window.DB="+js(db)+";")
    h=lambda m:hashlib.sha256(open(f"{out}/{m}","rb").read()).hexdigest()[:10]      # a new address for each changed file, so browsers never mix old and new
    s=open(f"{out}/index.html",encoding="utf-8").read(); s=re.sub(r'(src|href)="(site/[^"?]+)"',lambda m:f'{m[1]}="{m[2]}?v={h(m[2])}"',s)
    with open(f"{out}/index.html","w",encoding="utf-8",newline="\n") as f: f.write(s)
def main():
    T=load(); n=len(T["checks"]); bad=add(T)+validate(T)
    if bad: print("NOT BUILT. Fix these first:\n- "+"\n- ".join(bad[:40])); return 1
    write(T,f"{R}/_site"); print(f"Built _site: {len(T['checks'])} checks ({len(T['checks'])-n} added by contributors), {len(T['real_places'])} places, {len(T['game_buildings'])} game buildings, {len(T['places_index'])} churches and water towers to check"); return 0
if __name__=="__main__": sys.exit(main())
