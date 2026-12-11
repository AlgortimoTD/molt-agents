# Sistema de diseño de <Organización>

<!-- Vigente desde AAAA-MM-DD (origen: instalación) -->

Todo lo que el directorio publica (el tablero y cualquier otra página) se ve con el sistema de
diseño predeterminado de la organización, nunca con una marca ajena. Sin sistema de diseño, el
tablero usa un tema neutro y lo dice.

## De dónde salió

- Fuente: <link del sistema de diseño predeterminado de la organización en Claude, la ruta de su DESIGN.md, o "ninguno">
- Leído y confirmado por: <Nombre> · AAAA-MM-DD

## Tokens

Los valores leídos de la fuente, sin inventar ninguno. Sin sistema de diseño, el bloque queda
`{"name": "", "fallback": true}`.

```json
{"name": "<nombre del sistema>", "source": "<link o ruta>", "fallback": false,
 "colors": {"page": "#......", "raised": "#......", "ink": "#......", "ink2": "#......", "ink3": "#......",
            "line": "#......", "accent": "#......", "accentInk": "#......"},
 "fonts": {"heading": "<familia>", "body": "<familia>", "mono": "", "css": "<https://fonts.googleapis.com/css2?... o vacío>"},
 "radius": "8px",
 "logo": "<data:image/svg+xml;base64,... o vacío>"}
```

## Historial

Sin entradas. Este archivo nace el AAAA-MM-DD con la instalación.
