"""Builds index.html from places.json and credits.json. Edit places.json, then run: python3 build.py"""
import json,html
D=json.load(open("places.json"));C=json.load(open("credits.json"));E=html.escape
U="https://bylerent-bot.github.io/rank-2027/"
assert all(len(p["s"])==len(D["cats"]) and all(1<=x<=5 for x in p["s"]) for p in D["places"])
cr="".join(f'<li>{E(next(p["name"] for p in D["places"] if p["id"]==k))}: <a href="{E(v[2])}">{E(v[0])}</a>, {E(v[1])}</li>' for k,v in C.items())
T=open("template.html").read()
open("index.html","w").write(T.replace("__URL__",U).replace("__CREDITS__",cr).replace("__DATA__",json.dumps(D,ensure_ascii=False).replace("</","<\\/")))
