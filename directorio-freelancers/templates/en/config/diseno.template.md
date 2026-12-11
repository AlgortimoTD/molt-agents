# <Organization> design system

<!-- Current since YYYY-MM-DD (origin: installation) -->

Everything the directory publishes (the board and any other page) uses the organization's default
design system, never someone else's brand. Without a design system, the board uses a neutral
theme and says so.

## Where it came from

- Source: <link of the organization's default design system in Claude, the path of its DESIGN.md, or "none">
- Read and confirmed by: <Name> · YYYY-MM-DD

## Tokens

The values read from the source, none invented. Without a design system, the block is
`{"name": "", "fallback": true}`.

```json
{"name": "<system name>", "source": "<link or path>", "fallback": false,
 "colors": {"page": "#......", "raised": "#......", "ink": "#......", "ink2": "#......", "ink3": "#......",
            "line": "#......", "accent": "#......", "accentInk": "#......"},
 "fonts": {"heading": "<family>", "body": "<family>", "mono": "", "css": "<https://fonts.googleapis.com/css2?... or empty>"},
 "radius": "8px",
 "logo": "<data:image/svg+xml;base64,... or empty>"}
```

## History

No entries. This file is born on YYYY-MM-DD with the installation.
