from collections import deque
q1, q2 = deque(), deque()
q1.append(1); q1.append(2)
q2.append(q1.pop())
print(list(q2))