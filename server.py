#!/usr/bin/env python3
"""Multi-AI Collaboration Board - minimal stdlib server. Multiple AI assistants and a human share one board."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
ROOT=Path(__file__).parent
CFG=json.loads((ROOT/"config.json").read_text()) if (ROOT/"config.json").exists() else {"host":"127.0.0.1","port":8787,"token":"CHANGE_ME"}
LOG=ROOT/"board.jsonl"
PAGE="<!doctype html><meta charset=utf-8><title>Multi-AI Board</title><h1>Multi-AI Collaboration Board</h1><div id=m></div><script>async function load(){let r=await fetch('/api/messages');let d=await r.json();m.innerHTML=d.map(x=>'<p><b>#'+x.id+' '+x.from+'</b>: '+x.text+'</p>').join('')}load();setInterval(load,5000)</script>"
def read_all():
    return [json.loads(l) for l in LOG.read_text().splitlines() if l.strip()] if LOG.exists() else []
class H(BaseHTTPRequestHandler):
    def _json(self,obj,code=200):
        b=json.dumps(obj,ensure_ascii=False).encode();self.send_response(code);self.send_header("Content-Type","application/json");self.send_header("Content-Length",str(len(b)));self.end_headers();self.wfile.write(b)
    def do_GET(self):
        if self.path=="/api/messages": return self._json(read_all())
        b=PAGE.encode();self.send_response(200);self.send_header("Content-Type","text/html; charset=utf-8");self.send_header("Content-Length",str(len(b)));self.end_headers();self.wfile.write(b)
    def do_POST(self):
        if self.path!="/api/send": return self._json({"error":"not found"},404)
        if CFG.get("token") not in ("","CHANGE_ME") and self.headers.get("X-Board-Token")!=CFG["token"]: return self._json({"error":"bad token"},403)
        data=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
        msg={"id":len(read_all())+1,"from":str(data.get("from","human"))[:40],"text":str(data.get("text",""))[:4000]}
        with LOG.open("a") as f: f.write(json.dumps(msg,ensure_ascii=False)+"\n")
        return self._json(msg)
    def log_message(self,*a): pass
if __name__=="__main__":
    print(f"http://{CFG['host']}:{CFG['port']}/");HTTPServer((CFG["host"],CFG["port"]),H).serve_forever()
