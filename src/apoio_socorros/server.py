
import json
from http.server import BaseHTTPRequestHandler,HTTPServer
from .core import DEMO,analyze
from .web import pagina
class H(BaseHTTPRequestHandler):
    def _send(self,body,ct="application/json"):
        b=body.encode() if isinstance(body,str) else body
        self.send_response(200);self.send_header("Content-Type",ct)
        self.send_header("Content-Length",str(len(b)));self.end_headers();self.wfile.write(b)
    def do_GET(self):
        if self.path=="/api/health":self._send(json.dumps({"ok":True,"agente":"ara1198","porta":11980}))
        elif self.path=="/api/demo":self._send(json.dumps(analyze(DEMO)))
        else:self._send(pagina(),"text/html; charset=utf-8")
    def do_POST(self):
        ln=int(self.headers.get("Content-Length",0))
        try:data=json.loads(self.rfile.read(ln) or b"{}")
        except Exception:data={}
        self._send(json.dumps(analyze(data.get("entries",[]))))
    def log_message(self,*args):pass
def serve():
    print("http://127.0.0.1:11980")
    HTTPServer(("127.0.0.1",11980),H).serve_forever()
