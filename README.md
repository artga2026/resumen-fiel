# ResumenFiel

**ES** — Resumen extractivo que cita la fuente: cada frase sale textual del documento con su referencia de línea [L#]. Nada inventado, todo comprobable.
Sin nube, sin claves, sin dependencias: Python 3 stdlib, todo local.

**EN** — Extractive summary that cites its source: every sentence is verbatim from the document with its line reference [L#]. Nothing invented, everything checkable.
No cloud, no API keys, no dependencies: Python 3 stdlib, fully local.

**IT** — Riassunto estrattivo che cita la fonte: ogni frase è testuale dal documento con riferimento di linea [L#]. Niente inventato, tutto verificabile.
Nessun cloud, nessuna chiave, nessuna dipendenza: Python 3 stdlib, tutto in locale.

## Uso / Usage / Uso

```bash
pip install .
resumen-fiel examples/documento.txt --frases 3
resumen-fiel documento.txt --json
# sin instalar:
PYTHONPATH=src python3 -m resumenfiel examples/documento.txt --frases 3
```

## Ejemplo / Example / Esempio

```text
# Resumen fiel (3 de 5 frases)
- El taller reparó cuarenta camiones durante el mes de enero. [L1]
```

Tests: `python3 -m unittest discover -s tests`.

## Límites honestos / Honest limits / Limiti onesti

Extractivo, no generativo: elige las frases más representativas, no reescribe. En documentos muy cortos o sin estructura rinde menos.

Creado con ARTGA, el sistema multiagente de Gaston, dirigido por Muse.
Licencia MIT.
