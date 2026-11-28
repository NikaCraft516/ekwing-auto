# -*- coding: utf-8 -*-
"""点完「再做一次」之后页面到底发生了什么。"""
import json
import os
import sys
import time

sys.path.insert(0, r"E:\Code\ekwing-auto")
os.environ["CDP_PORT"] = "9224"
import cdp  # noqa: E402
import ekwing_auto as ea  # noqa: E402

c = cdp.CDP()
c.goto("https://www.ekwing.com/hw/do?hid=44234&param_term=", wait=6)
ea.clear_overlays(c)
for idx in (0, 1):
    r = c.eval(ea.JS_TILE_RECT % (json.dumps("词汇-短文选词填空"), idx))
    print("idx", idx, "->", r)
print("--- 页面上的任务卡片文字 ---")
print(c.eval(r"""(function(){
  var out=[];
  document.querySelectorAll('a').forEach(function(a){
    var t=(a.textContent||'').replace(/\s+/g,'');
    if(t==='马上做'||t==='再做一次') out.push(t);
  });
  return out.join(',');
})()"""))
r = c.eval(ea.JS_TILE_RECT % (json.dumps("词汇-短文选词填空"), 0))
ea.real_click(c, r["x"], r["y"], 2.0)
print("--- 点击后 body 文字 ---")
print((c.eval("document.body.innerText") or "")[:400].replace("\n", " | "))
print("--- 面板 ---")
print(c.eval("(function(){var w=document.getElementById('jsDoWorkCompContainer');"
             "return w?('display='+getComputedStyle(w).display+' text='+(w.innerText||'').slice(0,120)):'no panel';})()"))
c.close()
