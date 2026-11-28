# -*- coding: utf-8 -*-
"""验证同名任务定位：idx=0 / idx=1 打开的是不是两篇不同的短文。"""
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

name = "词汇-短文选词填空"
for idx in (0, 1):
    before = ea.vm_ids(c)
    ok = ea.open_tile(c, name, idx)
    time.sleep(1.2)
    ids = ea.vm_ids(c)
    vid = ([i for i in ids if i not in before] or ids)[-1]
    qids = c.eval("JSON.stringify((avalon.vmodels[%s].qus_items||[]).map(function(q){return q.id;}))"
                  % json.dumps(vid))
    panel = (c.eval(ea.JS_PANEL_TEXT) or "").replace("\n", " ")
    print("idx=%d ok=%s vid=%s" % (idx, ok, vid))
    print("  qids :", qids)
    print("  正文 :", panel[panel.find("补全短文") if "补全短文" in panel else 0:][:90])
    c.eval("(function(){var w=document.getElementById('jsDoWorkCompContainer');"
           "if(w){w.style.display='none';w.innerHTML='';}})()")
    ea.clear_overlays(c)
    time.sleep(0.4)
c.close()
