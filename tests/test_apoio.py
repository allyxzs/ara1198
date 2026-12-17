
import json,os,sys,unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from apoio_socorros.core import DEMO,analyze,classify
from apoio_socorros.web import DICIONARIOS,pagina
from apoio_socorros.grafico import grafico_svg
ROOT=os.path.join(os.path.dirname(__file__),"..")
class T(unittest.TestCase):
    def test_demo(self):
        s=analyze(DEMO);self.assertEqual(s["total"],6);self.assertEqual(s["alerts"],3);self.assertEqual(s["score"],67)
    def test_expired_critical(self):
        self.assertEqual(classify({"name":"x","days":-1,"done":True})["status"],"critical")
    def test_empty(self):self.assertEqual(analyze([])["score"],0)
    def test_i18n_keys(self):
        self.assertEqual(sorted(DICIONARIOS["pt"]),sorted(DICIONARIOS["en"]))
        self.assertEqual(sorted(DICIONARIOS["es"]),sorted(DICIONARIOS["en"]))
        for d in DICIONARIOS.values():
            for v in d.values():self.assertTrue(v.strip())
    def test_page(self):
        h=pagina()
        for l in ("en","pt","es"):self.assertIn(f'data-lang="{l}"',h)
        self.assertIn('localStorage.getItem("ara1198-lang") || "en"',h)
        self.assertIn('localStorage.setItem("ara1198-lang"',h)
        self.assertIn("NÃO substitui",h);self.assertIn("NO sustituye",h)
        self.assertNotIn("https://",h)
    def test_readmes(self):
        for f in ("README.md","README.pt-BR.md","README.es.md"):
            t=open(os.path.join(ROOT,f),encoding="utf-8").read()
            self.assertIn("README",t[:1200]);self.assertIn("assets/demo.gif",t)
            self.assertIn("127.0.0.1:11980",t)
    def test_grafico(self):self.assertEqual(grafico_svg(),grafico_svg())
if __name__=="__main__":unittest.main()
