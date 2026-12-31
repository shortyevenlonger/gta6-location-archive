"""Finds the US county for a position, from the Census Bureau 2021 county outlines (1:5,000,000)."""
import struct,zipfile,math,collections
def load(path):
    z=zipfile.ZipFile(path); n=[x for x in z.namelist() if x.endswith(".dbf")][0]; b=z.read(n); s=z.read(n[:-3]+"shp")
    cnt,hl,rl=struct.unpack("<IHH",b[4:12]); F=[];o=32
    while b[o]!=13: F.append((b[o:o+11].split(b"\0")[0].decode(),b[o+16])); o+=32
    rec=[]
    for i in range(cnt):
        q=hl+i*rl+1; d={}
        for k,l in F: d[k]=b[q:q+l].decode("utf-8").strip(); q+=l
        rec.append(d)
    out=[];o=100;i=0
    while o<len(s):
        L=struct.unpack(">i",s[o+4:o+8])[0]*2; c=s[o+8:o+8+L]; o+=8+L
        box=struct.unpack("<4d",c[4:36]); np,nq=struct.unpack("<2i",c[36:44]); parts=list(struct.unpack(f"<{np}i",c[44:44+4*np]))+[nq]
        xy=struct.unpack(f"<{2*nq}d",c[44+4*np:44+4*np+16*nq]); r=rec[i]; i+=1
        out.append(dict(fips=r["STATEFP"]+r["COUNTYFP"],name=r["NAMELSAD"],state=r["STUSPS"],box=box,rings=[[(xy[2*j],xy[2*j+1]) for j in range(parts[k],parts[k+1])] for k in range(np)]))
    return out
def inside(c,x,y):
    r=False
    for g in c["rings"]:
        for (x1,y1),(x2,y2) in zip(g,g[1:]):
            if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1: r=not r
    return r
def gap(c,x,y):
    k=math.cos(math.radians(y))*111320; m=1e9
    for g in c["rings"]:
        for (x1,y1),(x2,y2) in zip(g,g[1:]):
            ax,ay,bx,by=(x1-x)*k,(y1-y)*111320,(x2-x)*k,(y2-y)*111320; dx,dy=bx-ax,by-ay; t=max(0,min(1,-(ax*dx+ay*dy)/((dx*dx+dy*dy) or 1)))
            m=min(m,math.hypot(ax+t*dx,ay+t*dy))
    return m
class Finder:
    def __init__(s,path):
        s.all=load(path); s.by={c["fips"]:c for c in s.all}; s.g=collections.defaultdict(list)
        for c in s.all:
            a,b,d,e=c["box"]
            if d-a>180: continue
            for i in range(math.floor(a)-1,math.floor(d)+2):
                for j in range(math.floor(b)-1,math.floor(e)+2): s.g[i,j].append(c)
    def find(s,lat,lon,slack=3000):
        """county, metres outside it (0 = inside). Outlines are simplified, so shore points get a little slack."""
        cs=s.g.get((math.floor(lon),math.floor(lat)),[])
        for c in cs:
            a,b,d,e=c["box"]
            if a<=lon<=d and b<=lat<=e and inside(c,lon,lat): return c,0
        near=[(gap(c,lon,lat),c) for c in cs if c["box"][0]-.05<lon<c["box"][2]+.05 and c["box"][1]-.05<lat<c["box"][3]+.05]
        m=min(near,key=lambda t:t[0],default=(1e9,None)); return (m[1],m[0]) if m[0]<slack else (None,m[0])
