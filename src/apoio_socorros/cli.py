
import json,sys
from .core import DEMO,analyze
from .grafico import grafico_svg
def main(argv=None):
    args=list(sys.argv[1:] if argv is None else argv)
    if args and args[0]=="--version":print("ara1198 1.0.0");return 0
    if args and args[0]=="serve":
        from .server import serve;serve();return 0
    if args and args[0]=="grafico":
        out=args[1] if len(args)>1 else "assets/grafico.svg"
        open(out,"w",encoding="utf-8").write(grafico_svg());print("wrote",out);return 0
    if args and args[0]=="plan":
        data=json.load(open(args[1],encoding="utf-8"))
        print(json.dumps(analyze(data.get("entries",[])),indent=2,ensure_ascii=False));return 0
    s=analyze(DEMO);print("ARA 1198 — First Aid Support (demo, 2026-12-17)")
    for i in s["items"]:print(f"- {i['name']:<36} {i['value']:>3}%  {i['status']}")
    print(f"readiness {s['score']}% · {s['total']} entries · {s['alerts']} alerts")
    print("STRONG DISCLAIMER: This tool does NOT replace emergency services or medical care. In an emergency, call your local emergency number immediately and follow professional guidance.");return 0
if __name__=="__main__":raise SystemExit(main())
