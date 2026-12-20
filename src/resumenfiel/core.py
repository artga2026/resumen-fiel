"""ResumenFiel: resumen extractivo determinista, cada frase cita su línea."""
import re
from collections import Counter

STOP = set("el la los las un una unos unas de del en y o a con por para que es se su al lo como más pero sus le ya este esta esto entre cuando muy sin sobre también me hasta hay donde quien desde todo nos durante uno ni contra otros ese eso ante ellos esto mí antes algunos qué unos yo otro otras otra él tanto esa estos mucho quienes nada muchos cual poco ella estar estas algunas algo nosotros mi mis tú te ti tu tus ellas nosotras vosotros vosotras os mío mía tuyo tuya suyo suya nuestro vuestro the of and a an in is it you that he was for on are as with his they i at be this have from or one had by word but not what all were we when your can said there use each which she do how their if will up other about out many then them these so some her would make like him into time has look two more write go see number no way could people my than first water been call who oil its now find long down day did get come made may part il lo gli le di che e è non un una uno in con del della dei delle a da per su come più anche ma se ne ci si".split())

def _frases_con_linea(texto):
    frases = []
    for n, linea in enumerate(texto.splitlines(), 1):
        for f in re.split(r"(?<=[.!?])\s+", linea.strip()):
            f = f.strip()
            if len(f) >= 25:
                frases.append({"texto": f, "linea": n})
    return frases

def summarize(texto, max_frases=5):
    frases = _frases_con_linea(texto)
    if not frases:
        return {"frases": [], "total_frases": 0}
    freq = Counter()
    for f in frases:
        for w in re.findall(r"[a-záéíóúñüàèéìòù]+", f["texto"].lower()):
            if w not in STOP and len(w) > 2:
                freq[w] += 1
    def puntaje(f):
        palabras = [w for w in re.findall(r"[a-záéíóúñüàèéìòù]+", f["texto"].lower())
                    if w not in STOP and len(w) > 2]
        return sum(freq[w] for w in set(palabras)) / (len(palabras) ** 0.5 or 1)
    elegidas = sorted(frases, key=puntaje, reverse=True)[:max_frases]
    elegidas.sort(key=lambda f: f["linea"])
    return {"frases": elegidas, "total_frases": len(frases)}

def render_markdown(r):
    out = [f"# Resumen fiel ({len(r['frases'])} de {r['total_frases']} frases)", ""]
    for f in r["frases"]:
        out.append(f"- {f['texto']} [L{f['linea']}]")
    return "\n".join(out)
