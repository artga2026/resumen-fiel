import argparse, json, sys
from pathlib import Path
from .core import summarize, render_markdown

def main(argv=None):
    p = argparse.ArgumentParser(prog="resumen-fiel",
        description="Resumen extractivo: cada frase cita la línea de la fuente.")
    p.add_argument("documento", help="texto a resumir (TXT/MD)")
    p.add_argument("--frases", type=int, default=5, help="máximo de frases (def. 5)")
    p.add_argument("--json", action="store_true", help="salida JSON")
    a = p.parse_args(argv)
    r = summarize(Path(a.documento).read_text(encoding="utf-8"), a.frases)
    print(json.dumps(r, ensure_ascii=False, indent=2) if a.json else render_markdown(r))
    return 0

if __name__ == "__main__":
    sys.exit(main())
