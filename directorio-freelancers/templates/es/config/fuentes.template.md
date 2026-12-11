# Fuentes y rutinas

<!-- Vigente desde AAAA-MM-DD (origen: entrevista de instalación) -->

## Idioma

Idioma de la carpeta: **español** (fijado al instalar; no cambia). Los mensajes a cada
freelancer salen en el idioma de su fila en la pestaña `freelancers`.

## Dónde está todo

| Qué | Valor |
|---|---|
| Carpeta del directorio en Drive | <ruta completa en Drive, por ejemplo Unidades compartidas/Producción/Directorio de producción> |
| Hoja de datos | `directorio-datos`, en la raíz de la carpeta: <link> |
| Método de las rutinas | `_metodo/`, copiado por la instalación (versión <versión>) |
| Zona horaria | <zona IANA> |

## La revisión semanal

| Qué | Valor |
|---|---|
| Cuenta en la que corre | <cuenta de Claude de la persona en coordinación de producción o una cuenta del equipo> |
| Día y hora | <día y hora>, zona <zona IANA> |
| Dónde corre | en la nube, sin computador encendido |
| Qué toca | lee las siete pestañas de `directorio-datos`; crea `salidas/vencimientos-AAAA-MM-DD.md` y `salidas/auditorias/AAAA-MM-DD-auditoria.md`; agrega filas en `estado` y `uso` |
| Qué no toca | ninguna ficha, ninguna solicitud, ninguna fila existente; no envía nada |

Prompt literal de la rutina (no se parafrasea; nombra cada paso porque una rutina se salta lo
que el prompt no nombra):

> Corre la revisión semanal del directorio de freelancers. La carpeta está en Google Drive en
> <ruta completa>. Sigue estos pasos en orden y no te saltes ninguno:
> 1. Lee el bloque de vocabulario al final de <ruta completa>/CLAUDE.md y luego
>    <ruta completa>/_metodo/almacenamiento.md.
> 2. Sigue <ruta completa>/_metodo/certification-expiry-tracker.md. Si ya existe
>    salidas/vencimientos-<fecha de hoy>.md, no lo vuelvas a crear: agrega solo una fila en la
>    pestaña uso con resultado "sin cambios" y sigue con el paso 3. Si no existe, lee las pestañas freelancers, certificaciones,
>    estado y propuestas de directorio-datos, crea el reporte con la sección "Lo que le toca a cada
>    rol" al principio, y agrega una fila en la pestaña estado y otra en la pestaña uso.
> 3. Sigue <ruta completa>/_metodo/directorio-freelancers-audit.md: lee las siete pestañas de
>    directorio-datos, crea el reporte de auditoría del día en salidas/auditorias/ y agrega su fila
>    en la pestaña uso. Si el reporte de auditoría de hoy ya existe, agrega solo una fila en la
>    pestaña uso con resultado "sin cambios".
> 4. Cada reporte y cada fila nombran la skill y la versión del método que usaste.
> 5. Si un paso falla, agrega en la pestaña uso una fila con resultado "falla" que diga qué paso
>    falló y por qué, antes de terminar.
> No envíes nada a nadie y no cambies ninguna ficha ni ninguna fila existente.

## La lista de la mañana

| Qué | Valor |
|---|---|
| Cuenta en la que corre | <cuenta de Claude de la persona en coordinación de producción> |
| Días y hora | <días hábiles y hora>, zona <zona IANA> |
| Qué toca | lee las pestañas `producciones`, `candidatos`, `certificaciones`, `propuestas` y `freelancers`, y la base de propuestas de Notion si está abajo; crea `salidas/lista-AAAA-MM-DD.md`; agrega su fila en `uso` |
| Qué no toca | Notion (solo lo lee), ninguna ficha; no envía nada |

Prompt literal de la rutina:

> Corre la lista de la mañana del directorio de freelancers. La carpeta está en Google Drive en
> <ruta completa>. Sigue estos pasos en orden y no te saltes ninguno:
> 1. Lee el bloque de vocabulario al final de <ruta completa>/CLAUDE.md y luego
>    <ruta completa>/_metodo/almacenamiento.md.
> 2. Sigue <ruta completa>/_metodo/production-daily-brief.md. Si ya existe
>    salidas/lista-<fecha de hoy>.md, no escribas nada más que una fila en la pestaña uso con
>    resultado "sin cambios" y termina.
> 3. Lee las pestañas producciones, candidatos, certificaciones, propuestas y freelancers de
>    directorio-datos.
> 4. Si la sección Notion de <ruta completa>/_config/fuentes.md nombra una base, léela solo para
>    ver el estado de cada propuesta. Si Notion no responde, escríbelo en la primera línea de la
>    lista y sigue.
> 5. Crea la lista con la sección "Lo que le toca a cada rol" al principio y agrega su fila en la
>    pestaña uso con la versión del método.
> 6. Si un paso falla, agrega en la pestaña uso una fila con resultado "falla" que diga qué paso
>    falló y por qué, antes de terminar.
> No envíes nada a nadie y no escribas en Notion.

## Notion (opcional, solo lectura)

| Qué | Valor |
|---|---|
| Base de propuestas | <nombre o link de la base de Notion donde están las propuestas, o "ninguna"> |
| Propiedad de estado | <nombre de la propiedad que dice si la propuesta está en curso, aprobada, rechazada o terminada> |
| Cómo se cruza | la columna `Propuesta (Notion)` de la pestaña `producciones` guarda el link de la propuesta (se cruza por el id de la página) o su nombre (se cruza por el título exacto) |
| Escritura | ninguna |

## El calendario

| Qué | Valor |
|---|---|
| Calendario que se lee | <nombre del calendario donde ya se ponen las producciones, o "ninguno"> |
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
| Tablero de producciones | <link; lo escribe directorio-freelancers-board al publicar> |

## Historial

Sin entradas. Este archivo nace el AAAA-MM-DD con la instalación.
