# -*- coding: utf-8 -*-
"""列出待完成作业及其 hid。"""
import os
import sys

sys.path.insert(0, r"E:\Code\ekwing-auto")
os.environ["CDP_PORT"] = "9224"
import cdp  # noqa: E402

c = cdp.CDP()
c.goto("https://www.ekwing.com/hw/stuList?method=unfinish", wait=6)
print("url:", c.eval("location.href"))
print(c.eval(r"""(function(){
  var out=[];
  document.querySelectorAll('.busywork_item').forEach(function(it){
    var name=(it.querySelector('.title, h3, .name')||{}).textContent||'';
    var btn=it.querySelector('[data-href]');
    out.push((name||'?').replace(/\s+/g,' ').trim().slice(0,24)+'  =>  '+(btn?btn.getAttribute('data-href'):'?'));
  });
  return out.join('\n');
})()"""))
c.close()
