"""Exercise the offline resident, journalist, planner, finance, workshop and researcher views."""
import json
import subprocess
import tempfile
import time
import urllib.request
from pathlib import Path
import websocket
ROOT=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp:
    proc=subprocess.Popen(["google-chrome","--headless","--disable-gpu","--no-first-run","--remote-debugging-port=0",
        "--remote-allow-origins=http://localhost","--user-data-dir="+tmp,(ROOT/"results/index.html").as_uri()],
        stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    try:
        portfile=Path(tmp)/"DevToolsActivePort"
        for _ in range(120):
            if portfile.exists():break
            time.sleep(.1)
        port=portfile.read_text().splitlines()[0]
        tabs=json.load(urllib.request.urlopen("http://localhost:"+port+"/json/list"))
        ws=websocket.create_connection(next(t["webSocketDebuggerUrl"] for t in tabs if t["type"]=="page"),origin="http://localhost",timeout=10)
        def js(expression):
            ws.send(json.dumps(dict(id=1,method="Runtime.evaluate",params=dict(expression=expression,returnByValue=True))))
            while True:
                r=json.loads(ws.recv())
                if r.get("id")==1:
                    assert "exceptionDetails" not in r["result"],r["result"]
                    return r["result"]["result"].get("value")
        for _ in range(60):
            if js("document.readyState==='complete' && !!document.querySelector('#comparison table')"):break
            time.sleep(.1)
        assert js("document.documentElement.lang")== "ar"
        js("el('lang').click();el('option').value='rehabilitate';el('stress').value='disrupted';el('day').value=192;render()")
        assert "200 / 217" in js("el('invoice').textContent")
        js("el('valuation').value=100000;render()")
        assert "Expand" in js("el('choice').textContent")
        js("el('phase').value='full';el('metro').value='metro_8y';el('fyear').value=2035;render()")
        assert '256' in js("el('railout').textContent")
        assert '978.3' in js("el('combined').textContent")
        first=js("el('shopout').textContent")
        js("el('priority').value='environment-digital-rail';render()")
        assert first!=js("el('shopout').textContent")
        js("el('city').value='kisumu';render()")
        assert 'KES' in js("el('comparison').textContent") and js("el('railbox').hidden")
        js("el('lang').click()")
        assert js("document.documentElement.dir")=="rtl"
        for city in ("baghdad","kisumu"):
            js("el('city').value="+json.dumps(city)+";render()")
            links=js("[...document.querySelectorAll('#files a')].map(e=>e.getAttribute('href'))")
            for link in links:assert (ROOT/"results"/link).is_file(),link
        ws.close();print("Passed Arabic/English browser tasks, invoice trace, price switch, network phase, integrated accounts, priority and two-city exports.")
    finally:proc.terminate();proc.wait(timeout=10)

