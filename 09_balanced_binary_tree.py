class Node:
    def __init__(self,v): self.v=v; self.l=self.r=None
def height(n):
    if not n: return 0
    lh,rh=height(n.l),height(n.r)
    if abs(lh-rh)>1: raise Exception
    return max(lh,rh)+1
try:
    height(Node(1))
    print("Balanced")
except: print("Not Balanced")