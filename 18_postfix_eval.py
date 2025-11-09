def eval_post(expr):
    s=[]
    for t in expr.split():
        if t.isdigit(): s.append(int(t))
        else:
            b,a=s.pop(),s.pop()
            s.append(eval(f"{a}{t}{b}"))
    return s[0]
print(eval_post("2 3 1 * + 9 -"))