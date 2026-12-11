# salidas/

Lo que el directorio deja escrito. Cada archivo se crea una vez, con su fecha en el nombre, y no
se reescribe: si una corrida encuentra el de hoy ya creado, no escribe nada más que su fila
`sin cambios` en la pestaña `uso`. Una corrección es un archivo nuevo, no un cambio en el viejo.

- `vencimientos-AAAA-MM-DD.md`: el reporte de cada revisión semanal, por tramo y por persona.
  Empieza con "Lo que le toca a cada rol".
- `auditorias/AAAA-MM-DD-auditoria.md`: el reporte de cada auditoría, que corre en la misma
  revisión semanal.
- `lista-AAAA-MM-DD.md`: la lista de la mañana de cada día hábil: por proyecto, qué pasa hoy y
  mañana, quién está confirmado, quién no ha respondido, qué certificación vence antes de la
  producción y qué propuestas de Notion no cuadran con la hoja. Empieza con "Lo que le toca a
  cada rol".
- `tablero.json`: la configuración del tablero publicado (sus ids y los nombres del
  vocabulario, ningún dato de una persona). Lo escribe la publicación del tablero.
- `como-operar-el-directorio.md`: la guía de operación.

El pool completo no está en esta carpeta: se mira en la hoja `directorio-datos` o en el
tablero, también desde el teléfono.
