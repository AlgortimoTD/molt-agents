# salidas/

<!-- DOCUMENTO FICTICIO: productora inventada para la demo del plugin directorio-freelancers. -->

Lo que el directorio produce solo. Cada archivo con fecha se crea una vez y no se vuelve a
escribir; correr dos veces el mismo día no cambia nada.

- `vencimientos-AAAA-MM-DD.md`: el reporte de cada revisión semanal, por tramo y por persona.
  Empieza con lo que le toca a cada rol.
- `lista-AAAA-MM-DD.md`: la lista de la mañana de cada día hábil: qué pasa hoy y mañana en
  cada producción activa y qué propuestas de Notion no coinciden con la hoja.
- `auditorias/AAAA-MM-DD-auditoria.md`: el reporte de cada auditoría.
- `como-operar-el-directorio.md`: la guía de operación.
- `tablero.json`: la configuración del tablero publicado, cuando existe.

El índice del pool ya no es un archivo: se lee en la pestaña `freelancers` de la hoja (en la
demo, `datos/freelancers.csv`) y en el tablero.

Nada de esta carpeta se edita a mano.
