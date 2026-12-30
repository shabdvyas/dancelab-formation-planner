"""Formation Planner - stage formations and dancer travel optimisation."""
import math

def formation(name, n, width=12.0, depth=8.0):
    cx, cy = width/2, depth/2
    if name=="line":
        return [(width*(i+1)/(n+1), cy) for i in range(n)]
    if name=="v":
        pts=[]
        for i in range(n):
            offset=i-(n-1)/2
            pts.append((cx+offset*1.4, cy+abs(offset)*0.9))
        return pts
    if name=="diamond":
        return [(cx+ (depth/2-1)*math.sin(2*math.pi*i/n),
                 cy+ (depth/2-1)*math.cos(2*math.pi*i/n)) for i in range(n)]
    if name=="circle":
        r=min(width,depth)/2-1
        return [(cx+r*math.cos(2*math.pi*i/n), cy+r*math.sin(2*math.pi*i/n)) for i in range(n)]
    if name=="diagonal":
        return [(1+ (width-2)*i/(n-1), 1+(depth-2)*i/(n-1)) for i in range(n)]
    raise ValueError(name)

def assign(current, target):
    """Greedy nearest-neighbour assignment minimising travel."""
    remaining=list(range(len(target))); pairs=[]
    for i,(x,y) in enumerate(current):
        j=min(remaining, key=lambda j: math.dist((x,y),target[j]))
        remaining.remove(j); pairs.append((i,j,math.dist((x,y),target[j])))
    return pairs

def min_spacing(points):
    return min(math.dist(a,b) for i,a in enumerate(points) for b in points[i+1:])

def demo():
    n=8; names=["Asha","Rohan","Meera","Kabir","Priya","Arjun","Sana","Dev"]
    print("=== Formation Planner (8 dancers, 12m x 8m stage) ===")
    seq=["line","v","diamond","circle","diagonal"]
    current=formation(seq[0],n)
    for name in seq:
        pts=formation(name,n)
        print(f"\n{name.upper()}: min spacing {min_spacing(pts):.2f} m")
        print("  " + "  ".join(f"{names[i]}({x:.1f},{y:.1f})" for i,(x,y) in enumerate(pts[:4])) + " ...")
        if name!=seq[0]:
            pairs=assign(current,pts)
            total=sum(d for _,_,d in pairs)
            longest=max(pairs,key=lambda p:p[2])
            print(f"  Travel to reach it: total {total:.1f} m, avg {total/n:.2f} m/dancer, "
                  f"longest {names[longest[0]]} {longest[2]:.2f} m")
            current=[pts[j] for _,j,_ in sorted(pairs)]

if __name__=="__main__":
    demo()
