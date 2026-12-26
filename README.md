# mx-dias-habiles

Calcula dias habiles en Mexico con los dias festivos de la Ley Federal del Trabajo (art. 74). Sin dependencias.

Util para plazos, nomina y entregas.

```bash
python -m diashabiles sumar 2026-12-18 5
python -m diashabiles entre 2026-12-18 2026-12-28
python -m diashabiles feriados 2026
```

## Limites

Solo festivos de ley. No incluye dias inhabiles de dependencias (SAT, tribunales) ni puentes escolares.

## Pruebas

```bash
python -m unittest discover -s tests
```

MIT.
