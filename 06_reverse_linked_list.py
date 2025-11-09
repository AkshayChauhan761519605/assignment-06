class Node:
    def __init__(self, d): self.data, self.next = d, None
a = Node(1); b = Node(2); c = Node(3)
a.next, b.next = b, c
prev, cur = None, a
while cur:
    nxt = cur.next; cur.next = prev
    prev, cur = cur, nxt
while prev: print(prev.data); prev = prev.next