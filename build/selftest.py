"""Checks the rules with good and bad examples. Runs before every publish."""
import sys
sys.dont_write_bytecode=True
import build,rules,submission
GOOD={"gtadb number":"278","Game building name":"_No response_","Coordinates of the real place":"28.24462, -81.24631","Real place name":"Test hall","Address":"_No response_","Status":"not a match","How checked":"A+ · Sharp aerial","Date of the picture you used":"May 2014","Reason":"No office strip","Confidence %":"_No response_","Link":"_No response_","Your name or handle":"tester","Before you send":"- [x] This check is my own work"}
def form(**k):
    d=dict(GOOD); d.update({a.replace("_"," "):b for a,b in k.items() if a.replace("_"," ") in d}); d.update({a:b for a,b in k.pop("raw",{}).items()}) if "raw" in k else None
    return "\r\n\r\n".join(f"### {a}\r\n\r\n{b}" for a,b in d.items())
def errs(raw=None): return submission.parse(form(raw=raw or {}))[1]
n=0
def ok(x,what):
    global n; n+=1
    if not x: print("FAILED:",what); sys.exit(1)
r,e=submission.parse(form()); ok(not e,"a good form passes: "+str(e)); ok((r["gtadb_id"],r["status"],r["how_checked"],r["lat"],r["address"])==("L278","Not a match","A+","28.24462",""),"values are tidied")
for k,v,want in [("Coordinates of the real place","somewhere","look like"),("Coordinates of the real place","-81.24631, 28.24462 5","look like"),("Coordinates of the real place","128.2, -81.2","not on Earth"),("Coordinates of the real place","0, 0","open sea"),("Coordinates of the real place","nan, nan","like"),("Status","cleared","Status must"),("How checked","A-","proper look"),("How checked","eyes","How checked must"),("Reason","_No response_","Missing: reason"),("Date of the picture you used","_No response_","Missing: imagery date"),("Your name or handle","","Missing: contributor"),("gtadb number","warehouse","L278"),("Confidence %","150","0 to 100"),("Link","javascript:alert(1)","https"),("Reason","x"*1600,"Too long"),("Before you send","- [ ] This check","tick"),("Reason","ok\n### Status\n\nMatch","twice")]:
    ok(any(want in x for x in errs({k:v})),f"{k} = {v[:30]!r} is refused")
ok(submission.parse("")[1] and submission.parse(None)[1],"an empty form is refused")
T=build.load(); X=build.existing(T); w=rules.warnings(r,X); ok(any("L278-hand-134" in x for x in w),"the St Cloud duplicate is spotted")
ok(not any("duplicate" in x for x in rules.warnings({**r,"gtadb_id":"L657"},X)),"the same place for another game building is not a duplicate")
t=submission.reply({**r},["@everyone ![x](http://x)"],[]); ok("@everyone" not in t and "![" not in t,"replies can't ping people or show pictures")
ok(build.safe("=1+1")=="'=1+1" and build.safe("-81.2")=="-81.2" and build.safe("-cmd")=="'-cmd","spreadsheet formulas are made harmless")
X=T["places_index"]; ok(len(X)>1000 and all(p["kind"] in rules.KINDS for p in X),"the churches and water towers list loads"); ok(not {"status","how_checked","gtadb_id"}&set(X[0]),"the list never claims a place was checked"); ok(not {p["index_id"] for p in X}&{p["real_place_id"] for p in T["real_places"]},"listed places stay apart from checked ones")
bad=dict(T,places_index=X+[dict(X[0])]); ok(any("share the same ID" in b for b in build.validate(bad)),"a repeated listed place is refused")
print(f"All {n} tests passed")
