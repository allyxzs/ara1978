import json, os, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from tropical_atlas.core import plan, DEMO
from tropical_atlas.grafico import grafico_svg
from tropical_atlas.web import PAGE
from tropical_atlas.server import make_server

ROOT = os.path.join(os.path.dirname(__file__), "..")


class CoreTest(unittest.TestCase):
    def test_demo_mango(self):
        r = plan(DEMO)
        self.assertEqual(r["ripeness_status"], "almost_ready")
        self.assertEqual(r["days_to_ready"], 2)
        self.assertEqual(r["keep_days"], 3)
        self.assertEqual(r["edible_g"], 780)
        self.assertIn("mango_sap", r["warnings"])

    def test_chill_injury_doubles_wait(self):
        r = plan({"fruit": "banana", "ripeness": 2, "count": 6, "storage": "fridge"})
        self.assertIn("chill_injury", r["warnings"])
        self.assertEqual(r["days_to_ready"], 4)
        self.assertIn("ethylene", r["warnings"])

    def test_ready_fridge_keeps_longer(self):
        r = plan({"fruit": "papaya", "ripeness": 4, "count": 1, "storage": "fridge"})
        self.assertEqual(r["days_to_ready"], 0)
        self.assertEqual(r["keep_days"], 6)
        self.assertNotIn("chill_injury", r["warnings"])

    def test_cautions(self):
        r = plan({"fruit": "starfruit", "ripeness": 4, "count": 3, "storage": "counter"})
        self.assertIn("starfruit_kidney", r["warnings"])
        self.assertEqual(r["edible_g"], 297)
        r = plan({"fruit": "pineapple", "ripeness": 5, "count": 1, "storage": "counter"})
        self.assertEqual(r["keep_days"], 0)
        self.assertIn("overripe", r["warnings"])
        self.assertIn("pineapple_mouth", r["warnings"])

    def test_validation(self):
        for bad in ({"fruit": "apple", "ripeness": 3, "count": 1, "storage": "counter"},
                    {"fruit": "mango", "ripeness": 6, "count": 1, "storage": "counter"},
                    {"fruit": "mango", "ripeness": 3, "count": 0, "storage": "counter"},
                    {"fruit": "mango", "ripeness": 3, "count": 1, "storage": "freezer"}):
            with self.assertRaises(ValueError):
                plan(bad)

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("<svg", grafico_svg())


class PageTest(unittest.TestCase):
    def test_i18n_parity(self):
        raw = PAGE.split("var I18N=")[1].split(";\nvar FIELDS")[0]
        i18n = json.loads(raw)
        self.assertEqual(sorted(i18n), ["en", "es", "pt"])
        keys = sorted(i18n["en"])
        self.assertEqual(sorted(i18n["pt"]), keys)
        self.assertEqual(sorted(i18n["es"]), keys)
        self.assertIn("localStorage", PAGE)
        for lab in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"'):
            self.assertIn(lab, PAGE)

    def test_readmes_link_each_other(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                text = f.read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, text)


class ServerTest(unittest.TestCase):
    def test_health_demo_post(self):
        srv = make_server(0)
        port = srv.server_address[1]
        t = threading.Thread(target=srv.serve_forever, daemon=True)
        t.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                health = json.load(r)
            self.assertEqual(health["agente"], "ara1978")
            self.assertTrue(health["ok"])
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as r:
                self.assertEqual(json.load(r)["edible_g"], 780)
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/atlas",
                data=json.dumps({"fruit": "guava", "ripeness": 4, "count": 5,
                                 "storage": "counter"}).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r)["edible_g"], 510)
        finally:
            srv.shutdown()


if __name__ == "__main__":
    unittest.main()
