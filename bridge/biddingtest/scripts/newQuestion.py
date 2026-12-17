from easygui import *

with open("script.js", "r", encoding="utf-8") as f:
    x=f.read()

y=x.index("\n//標記用")+6
category=choicebox("類別", "", ["MR", "mR", "1o1", "1o1c", "1N"])
hand=f"♤{enterbox("S")} ♡{enterbox("H")} ♢{enterbox("D")} ♧{enterbox("C")}"
bidding=[]
t=""
while True:
    t1=enterbox(f"輸入叫牌。目前叫牌為：\n{t}")
    bidding.append(t1)
    if t1=="?":
        break
    t="\n".join(bidding)
answer=enterbox("答案(小寫)")
x=x.replace(f"\n//標記用{int(x[y])}", f'Q[{int(x[y])}] = new Question({int(x[y])+1}, "{category}", "{hand}", {bidding}, "{answer}");\n\n//標記用{int(x[y])+1}', 1)
with open("script.js", "w", encoding="utf-8") as f:
    f.write(x)
codebox(x, "寫入成功")