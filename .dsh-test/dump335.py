# -*- coding: utf-8 -*-
"""拆开 335（短文选词填空）的数据结构，看答案和空位怎么对应。"""
import json
import sys

path = sys.argv[1]
d = json.load(open(path, encoding="utf-8"))
block = (d.get("data") or [{}])[0]
print("顶层键:", list(block.keys()))
for k in ("q_id", "types", "answer", "wordbank", "words", "options"):
    if k in block:
        print("  %s = %r" % (k, block[k]))

q = block.get("question") or {}
print("question 键:", list(q.keys()))
items = q.get("qus_item") or []
print("qus_item 数量:", len(items))
for it in items:
    print("  -", json.dumps({k: it.get(k) for k in ("id", "orders", "answer", "types")},
                            ensure_ascii=False))

content = block.get("content") or []
text = " ".join(c.get("content", "") for c in content if isinstance(c, dict))
print("正文里 ### 个数:", text.count("###"))
print("正文前 200 字:", text[:200].replace("\n", " "))
