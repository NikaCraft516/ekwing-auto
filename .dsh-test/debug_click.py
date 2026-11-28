# -*- coding: utf-8 -*-
"""点第 2 篇短文选词填空的「马上做」，截图看现场。"""
import json
import os
import sys
import time

sys.path.insert(0, r"E:\Code\ekwing-auto")
os.environ["CDP_PORT"] = "9224"
import cdp  # noqa: E402
import ekwing_auto as ea  # noqa: E402

c = cdp.CDP()
c.goto("https://www.ekwing.com/hw/do?hid=44234&param_term=", wait=7)
ea.clear_overlays(c)
time.sleep(0.5)
r = c.eval(ea.JS_TILE_RECT % (json.dumps("词汇-短文选词填空"), 1))
print("rect:", r)
print("hit test:", c.eval("(function(x,y){var e=document.elementFromPoint(x,y);"
                          "return e?(e.tagName+'.'+e.className+' | '+(e.textContent||'').trim().slice(0,30)):'null';})(%s,%s)"
                          % (r["x"], r["y"])))
ea.real_click(c, r["x"], r["y"], 3.0)
print("panel:", c.eval("(function(){var w=document.getElementById('jsDoWorkCompContainer');"
                       "return w?('display='+getComputedStyle(w).display+' | '+(w.innerText||'').replace(/\\n/g,' / ').slice(0,150)):'none';})()"))
print("body:", (c.eval("document.body.innerText") or "")[:300].replace("\n", " | "))
c.shot(os.path.join(r"E:\Code\ekwing-auto\.dsh-test", "shot.png"))
print("shot saved")
c.close()
