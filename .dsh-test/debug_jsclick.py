# -*- coding: utf-8 -*-
"""对比 JS click 与鼠标事件，看第二个 335 卡片为什么点不开。"""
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

# 直接拿到第 2 张卡片的按钮并用 JS click
print("JS click ->", c.eval(r"""(function(name, idx){
  var els=document.querySelectorAll('*'), links=[];
  for(var i=0;i<els.length;i++){
    var e=els[i];
    if(e.children.length) continue;
    if((e.textContent||'').replace(/\s+/g,'')!==name) continue;
    var box=e, hit=null;
    for(var k=0;k<5&&box;k++){
      var as=box.querySelectorAll('a');
      for(var j=0;j<as.length;j++){
        var lt=(as[j].textContent||'').replace(/\s+/g,'');
        if(lt==='马上做'||lt==='再做一次'){ hit=as[j]; break; }
      }
      if(hit) break;
      box=box.parentElement;
    }
    if(hit && links.indexOf(hit)<0) links.push(hit);
  }
  var l=links[idx||0];
  if(!l) return 'no link';
  l.click();
  return 'clicked '+(l.className||'');
})(%s, 1)""" % json.dumps("词汇-短文选词填空")))
time.sleep(3)
print("panel:", c.eval("(function(){var w=document.getElementById('jsDoWorkCompContainer');"
                       "return w?('display='+getComputedStyle(w).display+' | '+(w.innerText||'').replace(/\\n/g,' / ').slice(0,120)):'none';})()"))
print("modal?", c.eval("document.querySelectorAll('.new_pop_wrap,.popup-mask,.mask_wrap').length"))
c.close()
