# Fuentes y rutinas

<!-- DOCUMENTO FICTICIO: productora inventada para la demo del plugin directorio-freelancers. -->

<!-- Vigente desde 2026-10-01 (origen: migración a la versión 2.0.0, pedida por Lucía Arredondo) -->

## Idioma

Idioma de la carpeta: **español** (fijado al instalar; no cambia). Los mensajes a cada
freelancer salen en el idioma de su ficha.

## Dónde está todo

| Qué | Valor |
|---|---|
| Carpeta del directorio en Drive | Unidades compartidas/Faro Norte Producción/Directorio de producción |
| Hoja de datos | `directorio-datos`, en la raíz de la carpeta. En la demo, los archivos CSV de `datos/` |
| Método de las rutinas | `_metodo/`, copiado por la instalación (versión 2.0.0). La demo no lo tiene: no corre rutinas |
| Zona horaria | America/Chicago |

## La revisión semanal

| Qué | Valor |
|---|---|
| Cuenta en la que corre | cuenta de Claude de Lucía Arredondo (coordinación de producción) |
| Día y hora | martes 8:00, zona America/Chicago |
| Dónde corre | en la nube, sin computador encendido |
| Qué toca | lee las siete pestañas de `directorio-datos`; crea `salidas/vencimientos-AAAA-MM-DD.md` y `salidas/auditorias/AAAA-MM-DD-auditoria.md`; agrega filas en `estado` y `uso` |
| Qué no toca | ninguna ficha, ninguna solicitud, ninguna fila existente; no envía nada |

Prompt literal de la rutina (no se parafrasea; nombra cada paso porque una rutina se salta lo
que el prompt no nombra):

> Corre la revisión semanal del directorio de freelancers. La carpeta está en Google Drive en
> Unidades compartidas/Faro Norte Producción/Directorio de producción. Sigue estos pasos en
> orden y no te saltes ninguno:
> 1. Lee el bloque de vocabulario al final de Unidades compartidas/Faro Norte Producción/Directorio de producción/CLAUDE.md
>    y luego Unidades compartidas/Faro Norte Producción/Directorio de producción/_metodo/almacenamiento.md.
> 2. Sigue Unidades compartidas/Faro Norte Producción/Directorio de producción/_metodo/certification-expiry-tracker.md.
>    Si ya existe salidas/vencimientos-<fecha de hoy>.md, no lo vuelvas a crear: agrega solo una
>    fila en la pestaña uso con resultado "sin cambios" y sigue con el paso 3. Si no existe, lee
>    las pestañas freelancers, certificaciones, estado y propuestas de directorio-datos, crea el
>    reporte con la sección "Lo que le toca a cada rol" al principio, y agrega una fila en la
>    pestaña estado y otra en la pestaña uso.
> 3. Sigue Unidades compartidas/Faro Norte Producción/Directorio de producción/_metodo/directorio-freelancers-audit.md:
>    lee las siete pestañas de directorio-datos, crea el reporte de auditoría del día en
>    salidas/auditorias/ y agrega su fila en la pestaña uso. Si el reporte de auditoría de hoy ya
>    existe, agrega solo una fila en la pestaña uso con resultado "sin cambios".
> 4. Cada reporte y cada fila nombran la skill y la versión del método que usaste.
> 5. Si un paso falla, agrega en la pestaña uso una fila con resultado "falla" que diga qué paso
>    falló y por qué, antes de terminar.
> No envíes nada a nadie y no cambies ninguna ficha ni ninguna fila existente.

## La lista de la mañana

| Qué | Valor |
|---|---|
| Cuenta en la que corre | cuenta de Claude de Lucía Arredondo (coordinación de producción) |
| Días y hora | lunes a viernes 7:00, zona America/Chicago |
| Qué toca | lee las pestañas `producciones`, `candidatos`, `certificaciones`, `propuestas` y `freelancers`, y la base de propuestas de Notion de abajo; crea `salidas/lista-AAAA-MM-DD.md`; agrega su fila en `uso` |
| Qué no toca | Notion (solo lo lee), ninguna ficha; no envía nada |

Prompt literal de la rutina:

> Corre la lista de la mañana del directorio de freelancers. La carpeta está en Google Drive en
> Unidades compartidas/Faro Norte Producción/Directorio de producción. Sigue estos pasos en
> orden y no te saltes ninguno:
> 1. Lee el bloque de vocabulario al final de Unidades compartidas/Faro Norte Producción/Directorio de producción/CLAUDE.md
>    y luego Unidades compartidas/Faro Norte Producción/Directorio de producción/_metodo/almacenamiento.md.
> 2. Sigue Unidades compartidas/Faro Norte Producción/Directorio de producción/_metodo/production-daily-brief.md.
>    Si ya existe salidas/lista-<fecha de hoy>.md, no escribas nada más que una fila en la
>    pestaña uso con resultado "sin cambios" y termina.
> 3. Lee las pestañas producciones, candidatos, certificaciones, propuestas y freelancers de
>    directorio-datos.
> 4. Si la sección Notion de Unidades compartidas/Faro Norte Producción/Directorio de producción/_config/fuentes.md
>    nombra una base, léela solo para ver el estado de cada propuesta. Si Notion no responde,
>    escríbelo en la primera línea de la lista y sigue.
> 5. Crea la lista con la sección "Lo que le toca a cada rol" al principio y agrega su fila en la
>    pestaña uso con la versión del método.
> 6. Si un paso falla, agrega en la pestaña uso una fila con resultado "falla" que diga qué paso
>    falló y por qué, antes de terminar.
> No envíes nada a nadie y no escribas en Notion.

## Notion (opcional, solo lectura)

| Qué | Valor |
|---|---|
| Base de propuestas | Propuestas Faro Norte (demo). En la demo la reemplaza `datos/notion-propuestas.csv` |
| Propiedad de estado | `Estado`: en curso, aprobada, rechazada o terminada |
| Cómo se cruza | la columna `Propuesta (Notion)` de la pestaña `producciones` guarda el link de la propuesta (se cruza por el id de la página) o su nombre (se cruza por el título exacto) |
| Escritura | ninguna |

## El calendario

| Qué | Valor |
|---|---|
| Calendario que se lee | "Producciones Faro Norte" (calendario compartido de la cuenta de Lucía) |
| Para qué | fecha, hora y duración de la producción; choques con lo ya agendado |
| Escritura | ninguna. La invitación la envía una persona con el texto que deja la solicitud |

## Permisos por rol

La carpeta vive en una unidad compartida. La instalación muestra este plan, lo aplica con un sí
de quien aprueba altas y bajas y relee la lista de acceso al terminar.

| Rol | Carpeta del directorio | `_config/` | `_metodo/` |
|---|---|---|---|
| aprueba altas y bajas | administrador de contenido | editor | editor |
| coordinación de producción | editor | editor | lector |
| consulta | lector | lector | lector |
| cuenta de las rutinas | editor | lector | lector |

Quién puede cambiar esta carpeta lo deciden estos permisos, no el agente. Marcar a alguien "no
volver a llamar" es un rastro con fecha y razón, no un control de acceso.

## Tablero

| Página | Link |
|---|---|
| Tablero de producciones | sin publicar todavía; lo escribe directorio-freelancers-board al publicar |

## Historial

### 2026-10-01 · El barrido semanal y Permisos de Drive por rol

Migración a la versión 2.0.0 (lo pidió Lucía Arredondo): el barrido pasó a ser la revisión
semanal con auditoría, se sumaron la lista de la mañana, Notion y el tablero, y los permisos
pasaron a una unidad compartida. Texto anterior de las dos secciones:

> ## El barrido semanal
>
> | Qué | Valor |
> |---|---|
> | Cuenta en la que corre | cuenta de Claude de Lucía Arredondo (coordinación de producción) |
> | Día y hora | martes 8:00, zona America/Chicago |
> | Dónde corre | en la nube, sin computador encendido |
> | Qué toca | lee las fichas y `_config/certificaciones.md`; escribe `salidas/vencimientos-AAAA-MM-DD.md`, regenera `salidas/directorio.md` y avanza `_estado/ultimo-barrido.json` |
> | Qué no toca | ninguna ficha, ninguna solicitud; no envía nada |
>
> Prompt literal de la tarea programada (no se parafrasea):
>
> > Corre el barrido del directorio: revisa las certificaciones de todas las fichas, escribe
> > el reporte de vencimientos en salidas/, regenera el índice y avanza la marca de agua.
>
> ## Permisos de Drive por rol
>
> | Rol | Permiso en la carpeta |
> |---|---|
> | coordinación de producción | editor |
> | aprueba altas y bajas | editor |
> | consulta | lector |
> | cuenta de la rutina | editor |
>
> Quién puede cambiar esta carpeta lo deciden estos permisos, no el agente.

Este archivo nace el 2026-09-15 con la instalación.
