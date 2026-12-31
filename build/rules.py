"""What a new check must contain. Used by the site build and by the form on GitHub."""
import csv,math,re
FIELDS="gtadb_id game_building real_place address lat lon status how_checked imagery_date reason confidence_percent link contributor date_checked reviewed_by".split()
REQUIRED={"gtadb_id":"gtadb number","lat":"coordinates","lon":"coordinates","status":"status","how_checked":"how checked","imagery_date":"imagery date","reason":"reason","contributor":"contributor"}
STATUS=["Match","Likely","Partial","Lead","Not a match","Glanced at, no match","Couldn't check"]
HOW=["SV","PH","A+","A-","A","IMG","DATA"]
KINDS=["Church","Possible church","Water tower","Possible water tower"]      # the list of places worth checking
LIMIT=dict(reason=1500,address=200,real_place=200,game_building=200,link=600,contributor=60,imagery_date=80,date_checked=20,reviewed_by=60)
def metres(a,b,c,d): r=math.pi/180; return math.hypot((d-b)*r*math.cos((a+c)/2*r),(c-a)*r)*6371000
def problems(r):
    """Reasons a check can't be accepted. An empty list means it is fine."""
    out=[f"Missing: {n}" for n in dict.fromkeys(REQUIRED[k] for k in REQUIRED if not str(r.get(k,"")).strip())]
    if r.get("gtadb_id") and not re.fullmatch(r"L\d{1,5}",r["gtadb_id"]): out.append("The gtadb number should look like L278")
    if r.get("lat") and r.get("lon"):
        try:
            a,b=float(r["lat"]),float(r["lon"])
            if not(abs(a)<=90 and abs(b)<=180): out.append("Those coordinates are not on Earth. Latitude comes first")      # also catches nan
            elif a==b==0: out.append("The coordinates are 0, 0, which is open sea")
        except ValueError: out.append("The coordinates should look like 28.24462, -81.24631")
    if r.get("status") and r["status"] not in STATUS: out.append("Status must be one of: "+"; ".join(STATUS))
    if r.get("how_checked") and r["how_checked"] not in HOW: out.append("How checked must be one of: "+", ".join(HOW))
    if r.get("status")=="Glanced at, no match" and r.get("how_checked") in("SV","PH","A+"): out.append("\"Glanced at\" is only for small tiles. For a proper look, use \"Not a match\"")
    if r.get("status") in("Match","Not a match") and r.get("how_checked") in("A-","DATA"): out.append(f"\"{r['status']}\" needs a proper look. A small tile or a computer score isn't enough")
    c=str(r.get("confidence_percent",""))
    if c and not(re.fullmatch(r"\d{1,3}",c) and int(c)<=100): out.append("Confidence should be a whole number from 0 to 100, or empty")
    if r.get("link") and not re.fullmatch(r"https?://\S+",r["link"]): out.append("The link should start with https:// and have no spaces")
    out+=[f"Too long: {k.replace('_',' ')} (limit {n} characters)" for k,n in LIMIT.items() if len(str(r.get(k,"")))>n]
    return out
def warnings(r,existing):
    """Things a reviewer should look at. existing: (check id, gtadb id, status, lat, lon)."""
    out=[]
    try: a,b=float(r["lat"]),float(r["lon"])
    except (KeyError,ValueError): return out
    for i,g,s,c,d in existing:
        if g==r.get("gtadb_id") and abs(c-a)<.001 and (m:=metres(a,b,c,d))<=30: out.append(f"Possible duplicate: {i} is {round(m)} m away for the same game building ({s})")
    if re.search(r"\bclear(ed)?\b",r.get("reason",""),re.I): out.append("The reason says \"clear\". A place is only ever checked for one game building")
    if re.search(r"\b(owner|resident|tenant|lives|family)\b",r.get("reason","")+" "+r.get("real_place",""),re.I): out.append("This may mention a resident or owner. Remove any names before approving")
    if r.get("status") in("Match","Likely"): out.append("This claims a find. Compare the pictures yourself before approving")
    return out[:12]
def read(path): return [{k:(v or "").strip() for k,v in r.items() if k} for r in csv.DictReader(open(path,encoding="utf-8-sig",newline=""))]
