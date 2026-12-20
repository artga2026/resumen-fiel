import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from resumenfiel.core import summarize, render_markdown

DOC = """El taller reparó cuarenta camiones durante el mes de enero.
La lluvia complicó las rutas de reparto durante toda la semana.
El taller contrató dos mecánicos nuevos para reparar camiones.
Los clientes del taller valoran la rapidez de las reparaciones.
El precio del combustible subió por tercera semana consecutiva.
"""

class TestResumenFiel(unittest.TestCase):
    def test_cantidad(self):
        self.assertEqual(len(summarize(DOC, 3)["frases"]), 3)
    def test_cita_linea(self):
        for f in summarize(DOC, 3)["frases"]:
            self.assertIn(f["texto"], DOC.splitlines()[f["linea"] - 1])
    def test_orden_documento(self):
        lineas = [f["linea"] for f in summarize(DOC, 4)["frases"]]
        self.assertEqual(lineas, sorted(lineas))
    def test_tema_principal(self):
        textos = " ".join(f["texto"] for f in summarize(DOC, 2)["frases"])
        self.assertIn("taller", textos)
    def test_vacio(self): self.assertEqual(summarize("", 3)["frases"], [])
    def test_render_citas(self): self.assertIn("[L", render_markdown(summarize(DOC, 2)))
    def test_total(self): self.assertEqual(summarize(DOC, 2)["total_frases"], 5)
    def test_no_inventa(self):
        for f in summarize(DOC, 5)["frases"]:
            self.assertIn(f["texto"], DOC)

if __name__ == "__main__": unittest.main()
