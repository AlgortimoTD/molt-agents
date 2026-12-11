# Cómo operar el directorio

<!-- DOCUMENTO FICTICIO: productora inventada para la demo del plugin directorio-freelancers. -->

Esta guía es para las personas que usan el directorio: quien **coordina producción**, quien
**aprueba altas y bajas** y quien solo **consulta**. Quién tiene cada rol está en la tabla de
roles de `_config/empresa.md` de esta carpeta. No hace falta saber nada técnico: todo se pide
en el chat, con frases como las de esta guía, y al final hay una tabla con todas.

## Dónde se usa

- **Claude Code**, en la aplicación de escritorio de Claude (pestaña Code), con la carpeta del
  directorio abierta. Ahí se trabaja: solicitudes, fichas, renovaciones, el tablero, la
  revisión cuando la pides.
- **El proyecto del directorio en claude.ai**, en la web o en la aplicación del teléfono. Ahí
  se consulta: "¿quién tiene curso de alturas vigente el viernes?", "¿qué hay para hoy?".
  Desde ahí no se cambia nada. Lo único que escribe es la fila que deja constancia de la
  consulta, y solo si ese proyecto puede escribir en la hoja de datos; si no puede, la
  consulta se responde igual pero no queda registrada.
- **Dos rutinas en la nube**, que corren solas con todos los computadores apagados: la
  revisión semanal (sección 8) y la lista de la mañana (sección 6).

## La regla que atraviesa todo

**Nada se borra.** Cuando el directorio cambia el texto de una ficha o de una solicitud, el
texto anterior pasa a su sección `## Historial` con la fecha y quién lo pidió. Ninguna fila de
la hoja de datos se borra: una corrección es una fila nueva o un cambio en las pocas celdas
que pueden cambiar, y el valor anterior queda en el Historial de la ficha.

**Las fichas son tuyas.** Puedes corregirlas en el chat o abrirlas en Drive y escribir. El
directorio vuelve a leer la ficha justo antes de escribir, así que no pisa lo que cambiaste a
mano. La revisión semanal nota una sección que cambió sin rastro y te pide confirmarla en una
línea; no la revierte. Si al editar se pierde un encabezado, pide **"repara la ficha de
<persona>"** (sección 4).

**La hoja de datos no se edita a mano.** Lo que cambia se pide en el chat o se marca en el
tablero, para que cada cambio quede con quién lo hizo y cuándo.

---

## 1. Dónde vive cada cosa

| Qué | Dónde | Qué guarda |
|---|---|---|
| La hoja de datos | `directorio-datos`, una hoja de cálculo de Google en la raíz de la carpeta | todo lo que cambia, en siete pestañas (abajo) |
| Las fichas | `freelancers/`, un documento de Google por persona, con su nombre | lo que necesita frases: especialidades con su nivel, límites de asignación, hechos con fecha, producciones, notas e Historial |
| Los soportes | `freelancers/soportes/` | las fotos o los PDF de los certificados |
| Las solicitudes | `solicitudes/`, un documento de Google por producción, con la fecha de la producción en el nombre | requisitos, lista corta, excluidos y por qué, mensajes, respuestas, quién quedó, texto de la invitación y cierre |
| Los reportes | `salidas/` | `vencimientos-AAAA-MM-DD.md` (revisión semanal), `auditorias/AAAA-MM-DD-auditoria.md` (auditoría), `lista-AAAA-MM-DD.md` (lista de la mañana) y esta guía |
| La configuración | `_config/` | quiénes son y sus roles, las reglas de asignación, las certificaciones, el tono de los mensajes y, en `fuentes.md`, las rutinas, Notion, el calendario, los permisos y el link del tablero |
| El método | `_metodo/` | la copia de las instrucciones que siguen las rutinas; solo la cambia quien aprueba, con "actualiza el método" |
| La memoria | `memoria.md` | acuerdos sueltos y huecos, una línea con fecha cada uno |

Las siete pestañas de la hoja:

| Pestaña | Una fila por | Para qué sirve |
|---|---|---|
| `freelancers` | persona | estado, especialidades, canal, contacto, idioma y link a la ficha |
| `certificaciones` | persona y certificación | quién la emite, cuándo vence, el soporte, y si está `vigente` o `reemplazada` |
| `producciones` | producción | fecha, proyecto, rol, requisitos, modo, etapa, responsable, propuesta en Notion y link a la solicitud |
| `candidatos` | persona en la lista corta de una producción | el orden, el porqué, la alerta, la decisión de coordinación y la respuesta |
| `propuestas` | cosa que espera a quien aprueba | altas, "no volver a llamar" y cambios de rol, con su estado: `por aprobar`, `aprobada` o `descartada` |
| `uso` | cada vez que se usa el directorio | qué se hizo, quién, desde dónde, cómo terminó y con qué versión del método; también las fallas |
| `estado` | cada revisión semanal que terminó bien | la fecha y el reporte de vencimientos; la última fila buena dice hasta dónde llegó la revisión |

**Los reportes se crean una vez.** Cada reporte lleva su fecha en el nombre y no se vuelve a
escribir. Si una rutina corre dos veces el mismo día, la segunda no escribe nada más que una
fila en `uso` con resultado `sin cambios`.

Una línea de `memoria.md` que empieza con `Hueco:` es algo que el directorio sabe que le falta
(una fecha de vencimiento, un idioma, un documento). Un hueco no se borra: se cierra con una
línea nueva cuando llega el dato, y la revisión semanal lo persigue hasta entonces.

---

## 2. Lo que hace cada rol

**Coordinación de producción**

- Abre las solicitudes, decide a quién se le pregunta (en el tablero o en el chat), pega los
  mensajes desde su teléfono, cuenta quién respondió y cierra cada producción con cómo entregó
  cada persona.
- Crea y corrige fichas, pone a alguien en pausa, registra renovaciones y documentos, y pide
  reparar una ficha.
- Recibe cada día hábil la lista de la mañana, que corre en su cuenta, y cada semana su parte
  del reporte de vencimientos y de la auditoría ("Lo que le toca a cada rol").

**Aprueba altas y bajas** (siempre una sola persona)

- Decide las filas de `propuestas`: las fichas nuevas, los "no volver a llamar" y los cambios
  de rol, en el tablero o en el chat.
- Publica el tablero y lo comparte con el equipo.
- Es la única persona que cambia `_metodo/`, y la que pide "actualiza el método" cuando la
  auditoría lo indica. `_config/` también lo edita coordinación, que corrige las reglas y las
  plantillas de mensaje.
- Cambia quién tiene qué rol.

**Consulta**

- Pregunta, desde Claude Code o desde el proyecto de claude.ai.
- Si pide cambiar una ficha, el directorio no lo escribe y le dice que es decisión de
  coordinación. Si pide un "no volver a llamar" o un cambio de rol, queda como propuesta para
  quien aprueba. Si pide reparar una ficha, ve la lista de lo que hay que arreglar y la
  confirma coordinación o quien aprueba.
- Ve el tablero si quien aprueba se lo comparte; con acceso de solo lectura a la hoja no puede
  decidir nada en él.

Antes de escribir algo, el directorio te pregunta tu nombre si no lo sabe y lo busca en la
tabla de roles. Eso deja el rastro de quién pidió cada cosa, pero no es seguridad: quién puede
cambiar la carpeta lo deciden los permisos de Drive.

---

## 3. Armar una producción

Desde que llega el pedido hasta que la producción se cierra.

### Abrir la solicitud

Dile al directorio, en Claude Code, lo que le dirías a un colega:

> "Necesito un fotógrafo mañana a las 7:00 para las vigas del puente nuevo en la vía norte,
> exige curso de seguridad en obra."

Si falta algo (la hora de fin, el lugar, cuántas personas), te lo pregunta en una sola
pregunta antes de armar nada. Con eso crea:

- **La solicitud**, en `solicitudes/`, con:
  - **Requisitos**: el tipo de trabajo de tus reglas que aplica, la certificación exigida y la
    fecha en que debe estar vigente, el modo (secuencial o simultáneo) con su ventana de
    espera y, si el directorio puede leer el calendario de producciones, si ese horario está
    libre o choca con algo.
  - **Lista corta**: las personas que sí pueden, en el orden de tus reglas, cada una con la
    razón de su posición ("preferido del tipo", "segunda principal", "su ficha dice que hace
    este trabajo; no es principal") y hasta tres hechos con fecha de su ficha. El orden es el
    de tus reglas, no un ranking: los hechos están para que decidas con ellos a la vista.
  - **Excluidos y por qué**: quién hace ese trabajo pero queda fuera, con la razón escrita
    (curso vencido el tal día, curso sin fecha, en pausa, un límite de asignación). Nadie sale
    de la lista sin razón.
  - **Mensajes**: un borrador por persona de la lista, en el canal y el idioma de su ficha.
  - **Respuestas**, vacía.
- **Una fila en `producciones`** en la etapa `candidatos propuestos`, y **una fila en
  `candidatos`** por persona de la lista corta, con su porqué y su alerta.
- **Una línea en la ficha** de cada persona de la lista corta.

La certificación se mira **contra la fecha de la producción, no contra hoy**: alguien con un
curso que vence el 10 entra a una producción del 7 y no entra a una del 15. Un curso **sin
fecha nunca cuenta como vigente**. Un curso con fecha pero sin documento sí cuenta, con una
alerta. La alerta también avisa cuando el curso vence en los siete días siguientes a la
producción: no excluye, te dice qué revisar antes de aprobar.

Si ningún tipo de trabajo de tus reglas coincide, te lo dice y te pregunta cuál aplica; no
inventa a quién llamar. Si solo quieres dejar anotada una producción sin lista todavía, dile
**"anota que el 20 hay una producción"**: queda en la etapa `por cubrir`.

### Decidir a quién se le pregunta

Solo se les escribe a los candidatos aprobados. Decides en el tablero (sección 7) o en el chat:

> "Aprueba a <persona 1> y a <persona 2>; descarta a <persona 3>."

Cuando todos los cupos de la producción tienen un candidato aprobado, la producción pasa a
`aprobado` y el directorio te dice qué mensaje sale primero. Debajo del mensaje de una persona
descartada queda una línea que dice que no sale, quién la descartó y cuándo; el borrador no se
borra. Si todos están decididos y los aprobados no alcanzan, te propone a las siguientes
personas según tus reglas.

Lo que decides en el tablero se aplica después: la próxima lista de la mañana pasa la
producción a `aprobado`, y el directorio también lo aplica la próxima vez que le hables de esa
producción. Una decisión sobre candidatos cuenta cuando la toma alguien de coordinación de
producción; si la marca otra persona, queda esperando a coordinación.

### Mandar los mensajes

El directorio no envía nada. Cada mensaje empieza con la línea "BORRADOR: para pegar y enviar
desde tu teléfono. Este agente no envía nada." Lo copias y lo pegas en WhatsApp o Messenger, a
la persona o al grupo que dice su ficha.

- **Secuencial**: mandas primero el del primer aprobado y esperas la ventana. Dile cuándo lo
  mandaste, **"ya le escribí a <persona> a las 9:00"**, y la ventana cuenta desde esa hora. Si
  apruebas en el chat y no le dices la hora, cuenta desde la aprobación y el directorio te lo
  avisa para que la corrijas.
- **Simultáneo**: mandas todos los aprobados a la vez; el primero que dice que sí queda.

### Registrar quién respondió

Cuéntaselo como venga:

> "<persona 1> no puede. <persona 2> dijo que sí a las 3:40."

El directorio anota hora, persona y respuesta en **Respuestas** y en la fila de cada candidato,
y agrega un hecho con fecha en la ficha de cada uno (respondió, no respondió, en cuánto
tiempo). Con un sí de alguien aprobado escribe su nombre en **Quién quedó** y deja listo el
**Texto de la invitación**; cuando todos los cupos están cubiertos, la producción pasa a
`confirmado`. La invitación de calendario la envías tú desde tu cuenta.

- Un sí de alguien que todavía no aprobaste queda anotado, y el directorio te pregunta si lo
  apruebas antes de darle el trabajo.
- Un no, o **"nadie contestó en la ventana"**, en modo secuencial: te dice qué mensaje aprobado
  sale ahora y hasta cuándo es su ventana. Cuando se acaban los aprobados, aplica lo que tus
  reglas dicen para cuando nadie responde. La producción pasa a `sin cubrir` solo cuando tú
  confirmas que nadie pudo.
- Un segundo sí cuando ya no quedan cupos se anota, y el directorio te recuerda con quién
  quedó la producción; la asignación solo cambia si tú lo dices.

Para saber en qué va: **"¿en qué va la solicitud del puente?"** o **"¿quién quedó el
viernes?"**.

### Cerrar la producción

El día de la producción, la lista de la mañana la pasa de `confirmado` a `en producción`.
Cuando el trabajo ya pasó:

> "Cierra la del puente; <persona> entregó las fotos el 2026-10-07 por la tarde, a tiempo."

El directorio escribe el **Cierre** con cómo entregó cada persona, pasa la producción a
`cerrada` y lleva ese hecho, con fecha y con tu nombre, a la sección **Confiabilidad (hechos)**
de la ficha. Eso es lo que verás en la próxima lista corta.

Si no se hizo, dile **"esa producción no se hizo"** (o **"nadie pudo"**): queda `sin cubrir`
con la razón, y no se escribe ningún hecho en contra de nadie que no tuvo la culpa.

---

## 4. Las fichas

### Una persona nueva

> "Agrega a <nombre y apellido>, camarógrafa de eventos, WhatsApp en el grupo de producción, escribe
> en español, curso de seguridad en obra vence el 2027-03-15."

El directorio crea su ficha en `freelancers/`, su fila en `freelancers`, una fila por
certificación en `certificaciones` y una fila `alta` en `propuestas` para quien aprueba. La
ficha queda **activa de inmediato**. Lo que no dijiste (canal, contacto, idioma, la fecha de un
curso) queda en blanco y como `Hueco:` en `memoria.md`, nunca inventado. Si dices "vence en
marzo" sin el día, el curso queda `sin fecha` hasta que lo digas, y lo que dijiste queda como
nota.

Si tienes una lista (una hoja, una nota, un chat fijado), pégala entera: el directorio crea una
ficha por persona y te dice qué le faltó a cada una. Si un nombre ya existe, actualiza esa
ficha; si dos nombres se parecen, te pregunta en vez de juntarlos. Una certificación que no
está en tu catálogo se escribe como la dijiste y te avisa, para que decidas si entra.

Quien aprueba revisa cada alta en el tablero o en el chat (**"apruebo el alta de <persona>"**). Si
la descarta, dice por qué (**"descarta el alta de <persona>, ya está en el pool con otro nombre"**)
y el directorio le pregunta si la ficha pasa a `en pausa` o a `no volver a llamar`. Cuando es
quien aprueba quien agrega a alguien, esa alta ya nace aprobada.

### Corregir algo

> "<persona> ahora escribe por WhatsApp." "A <persona> no le asignes jornadas de más de ocho horas."

El texto o el valor anterior queda en el `## Historial` de la ficha con la fecha y quién lo
pidió. Las renovaciones y los documentos de certificados van por la sección 5.

### Los límites se escriben como restricciones

Un límite de asignación dice qué no se le pide a una persona: "no asignarle gráficas con
texto", "no asignarle jornadas de más de ocho horas seguidas". Si lo dictas como una condición
personal o de salud, el directorio escribe solo la restricción que implica, la marca
"Reformulado como restricción de asignación" con la fecha y te lo dice. La condición no se
guarda en ninguna parte. No es desconfianza: las fichas describen a personas que no están en la
conversación, y lo que la producción necesita saber es qué trabajo no asignarle, no por qué.

### Hechos, no notas

El directorio no califica a nadie. Si le dices "<persona> es poco confiable", te pide el hecho:
**"<persona> entregó el video dos días tarde el 2026-10-03, lo dijo <quién>"**. Eso es lo que escribe,
con la fecha y con quién lo dijo. Si no hay un hecho detrás, no escribe nada y te lo dice.

### Los tres estados

- **activo**: entra a las listas cortas.
- **en pausa**: no entra por ahora. Lo pone coordinación con la razón y, si se sabe, hasta
  cuándo: **"<persona> está en pausa hasta el 15 de noviembre, está fuera del país"**. Cuando
  termina la pausa se lo dices y vuelve a `activo` de la misma forma.
- **no volver a llamar**: no entra más. Lo decide solo quien aprueba.

### Cuando alguien no vuelve

> "<persona> no vuelve, que no se le llame más."

Dicho por coordinación o por consulta, queda una fila `no volver a llamar` en `propuestas`,
`por aprobar`, con la razón escrita como un hecho o una restricción, y **nada más cambia**: la
ficha y la fila de esa persona siguen igual hasta que quien aprueba decide.

Quien aprueba decide en el tablero o en el chat: **"apruebo lo de <persona>"** o **"descarta lo de
<persona>: <razón>"**. Si lo aprueba en el tablero, el cambio se aplica la próxima vez que alguien
de coordinación trabaje con las fichas en Claude Code: el directorio aplica primero lo aprobado
y lo dice. Si es quien aprueba quien dice "<persona> no vuelve", se aplica en el momento.

Marcar a alguien "no volver a llamar" lo saca de todas las listas cortas con una razón y una
fecha. Es un rastro, no un control de acceso: no impide que alguien lo llame.

### Reparar una ficha

Pasa cuando una ficha se edita a mano y se borra un encabezado o una línea, o cuando la ficha y
su fila en la hoja dicen cosas distintas. Dile:

> "Repara la ficha de <persona>."

El directorio relee la ficha y sus filas y te propone el arreglo como **una lista numerada**:
qué está mal, dónde y qué escribiría (una sección que falta o está fuera de orden, la ficha y
la fila en desacuerdo, un hecho sin fecha o sin autor, un adjetivo en lugar de un hecho, un
límite escrito como condición, texto que no sabe dónde va). Si dos fuentes no coinciden, no
elige: te pregunta. Si falta un dato, no lo inventa: queda como hueco salvo que se lo des.

Aplica solo lo que confirmes ("sí a todo", o por número). El texto reemplazado pasa al
Historial y lo que no supo ubicar queda en **Notas del equipo** tal como estaba: no se pierde
nada. La reparación la confirma coordinación o quien aprueba.

### Preguntar quién sabe hacer algo

> "¿Quién edita con detalle?"

Responde con las personas que coinciden, cada una con la línea de su ficha y la fecha; después,
quién hace ese trabajo pero no está disponible y por qué (en pausa, un límite), sin más detalle
que la restricción. Si no hay nadie, dice "no hay nadie documentado para eso" y te ofrece crear
la ficha. Esta pregunta funciona también desde el proyecto de claude.ai.

---

## 5. Las certificaciones

Cada certificación es una fila de la pestaña `certificaciones`. En cada revisión semanal cae en
exactamente uno de seis tramos, contados desde el día de la revisión:

| Tramo | Qué significa | Qué haces |
|---|---|---|
| vencida | la fecha ya pasó | esa persona no entra a producciones que exijan ese curso hasta que renueve |
| vence en 7 días | vence esta semana | pide la renovación; todavía entra a producciones anteriores a la fecha |
| vence en 30 días | vence en el mes | buen momento para pedir la renovación |
| vence en 60 días | vence en dos meses | solo para tenerlo en el radar |
| sin fecha | se sabe que existe pero no cuándo vence | nunca cuenta como vigente; pide el carné y dile al directorio la fecha |
| sin soporte | vence en más de 60 días y no hay documento en `freelancers/soportes/` | pide el documento; mientras tanto la fecha sí vale para las listas |

Una certificación que vence pronto y además no tiene documento aparece en su tramo de fecha con
el documento marcado como faltante. Lo que vence después de 60 días y tiene documento no
aparece en ningún tramo: queda en "sin novedad".

### Una renovación

> "<persona> renovó su curso de seguridad en obra, vence el 2027-09-28."

El directorio agrega una fila nueva `vigente` con la nueva fecha y `sin soporte` hasta que
llegue el documento, marca la fila anterior como `reemplazada` (nunca la borra), deja una línea
con fecha en el Historial de la ficha, te pide el documento y anota el hueco. Desde ese momento
esa persona vuelve a entrar a las listas cortas. Si alguien dice que renovó pero no da la fecha, no
cambia nada en la hoja: queda un hueco hasta que llegue la fecha.

Lo mismo cuando llega la fecha de un curso que estaba sin fecha: **"<persona> trajo el carné de
seguridad, vence el 2027-02-15"**.

### Guardar un certificado

Deja la foto o el PDF en `freelancers/soportes/` y dile de quién es:

> "Dejé en soportes el certificado de alturas de <persona>."

El directorio comprueba que el archivo está, escribe su nombre en la fila de esa certificación
y cierra el hueco con una línea nueva. Si el archivo no está, no cambia nada y te lo pide.

Las renovaciones y los documentos se registran desde Claude Code. Desde el proyecto de
claude.ai, el directorio te dice qué habría que registrar y te pide hacerlo desde Claude Code.

### Preguntar sin esperar a la revisión

> "¿Quién tiene curso de alturas vigente el 15 de noviembre?"

Responde con quién cumple (nombre, certificación, vencimiento y si falta el documento), quién
queda fuera y por qué (venció tal día, sin fecha, en pausa) y quién no tiene esa certificación,
para que sepas que la búsqueda fue completa. **"¿Qué certificaciones vencen?"** se responde con
el reporte de hoy si ya existe.

Si quieres el barrido completo ya, dile **"corre el barrido"** en Claude Code: crea el reporte
de vencimientos de hoy y su fila en `estado`, y cuenta como el barrido de esa semana. Correrlo
dos veces el mismo día no cambia nada. La auditoría no corre con esta frase: para ella, dile
**"organiza la carpeta"** (sección 8).

---

## 6. La lista de la mañana

Cada día hábil, a la hora que dice `_config/fuentes.md`, una rutina en la cuenta de
coordinación crea `salidas/lista-AAAA-MM-DD.md`. Nadie tiene que pedirla.

**Qué trae.** Abre con **"Lo que le toca a cada rol"**:

- para coordinación, **tres líneas como máximo**, cada una con su link, lo más urgente primero:
  una producción de hoy o de mañana sin nadie confirmado, una ventana secuencial vencida,
  candidatos esperando en el tablero, una certificación que vence antes de la producción, una
  producción pasada de fecha sin cierre, una diferencia con Notion. Si hay más, la tercera línea
  dice cuántas más hay abajo;
- para quien aprueba, cuántas propuestas esperan, todas, con la fecha de la más vieja.

Después, una sección por proyecto activo: las producciones de hoy y de mañana en detalle (etapa,
responsable, quién confirmó, quién no ha respondido y si su ventana venció, certificaciones que
no cubren la fecha de la producción, candidatos que esperan tu decisión, alguien en pausa en la
lista) y las demás en una línea cada una. El último día hábil antes de un día no hábil, "mañana"
llega hasta el siguiente día hábil: el viernes ves las producciones del lunes.

**Lo único que mueve.** Pasa una producción de `candidatos propuestos` a `aprobado` cuando el
tablero aprobó todos sus cupos, y de `confirmado` a `en producción` el día de la producción.
Cada movimiento queda en la sección "Cambios aplicados". Una producción que llega a su fecha sin
nadie confirmado no se mueve: aparece primera en tu lista.

**En el chat.** **"¿Qué hay para hoy?"**: si la lista de hoy ya existe, te la resume y agrega
en el chat lo que cambió desde entonces (una respuesta nueva, una decisión en el tablero); si no
existe, la crea. **"¿Qué hay mañana?"** te lee la parte de mañana. Desde el proyecto de
claude.ai te responde en el chat con lo que dice la hoja, sin crear la lista ni mover nada.

### Notion (opcional, solo lectura)

Si las propuestas a clientes viven en una base de Notion y la sección Notion de
`_config/fuentes.md` la nombra, la lista de la mañana lee el estado de cada propuesta y lo cruza
con la columna `Propuesta (Notion)` de `producciones`. Te avisa de tres cosas:

- una propuesta aprobada o en curso en Notion que no tiene producción en la hoja;
- una producción abierta cuya propuesta fue rechazada o cerrada en Notion;
- un link de `Propuesta (Notion)` que la base no tiene.

Un estado de Notion que no entiende lo copia tal cual en vez de adivinar qué significa. De cada
propuesta muestra solo el título y el link. **Nunca escribe en Notion.** Para unir una
producción con su propuesta, dile **"la propuesta en Notion es <link>"**. Si la sección Notion
dice "ninguna", la lista no busca nada en Notion y no dice nada al respecto.

**Cuando Notion no responde**, la primera línea de la lista dice **"Notion no se leyó hoy"** y
por qué, el resto de la lista se escribe igual y queda una fila `falla` en `uso`. Lo que te
falta ese día es solo el cruce con las propuestas (sección 11).

---

## 7. El tablero

El tablero es una página de Claude, como un tablero de Trello, que lee la hoja de datos en vivo:
al abrirla y cada cinco minutos mientras está abierta.

**Las columnas** son las siete etapas de una producción: `por cubrir`, `candidatos
propuestos`, `aprobado`, `confirmado`, `en producción`, `cerrada`, `sin cubrir`. Cada tarjeta
muestra la fecha, el proyecto, el rol, el link a la propuesta en Notion y los candidatos en su
orden, cada uno con su porqué, su alerta de certificado y su respuesta. Una persona en pausa o
"no volver a llamar" aparece marcada.

**Aprobar o descartar candidatos.** Cada candidato tiene sus botones de aprobar y descartar. Los
usa coordinación; para decidir hace falta poder editar la hoja de datos, y a quien solo puede
leerla la página le muestra el aviso de permiso.

**Las propuestas para quien aprueba.** Las propuestas `por aprobar` van primero, después las ya
decididas. Solo quien aprueba ve los botones: aprobar, o descartar con la razón (obligatoria
para descartar). Los demás las ven sin botones.

**Arriba**, el link a las listas de la mañana (con si la de hoy ya corrió y a qué hora) y el
**panel de uso**, contado fila por fila de `uso` y `estado`, nunca estimado:

- corridas por semana de las últimas ocho semanas (revisión, auditoría, lista de la mañana),
  según cómo terminaron;
- quién usa el directorio y desde dónde, en los últimos 30 días (Claude Code, rutina,
  claude.ai);
- las fallas, la más reciente primero, con el paso y la razón;
- producciones abiertas y cerradas por semana, y cuántas hay en cada etapa;
- lo que espera a una persona: candidatos por decidir, propuestas por aprobar, producciones de
  hoy o mañana sin confirmar y producciones pasadas de fecha sin cerrar;
- **días desde la última corrida buena** de la revisión semanal y de la lista de la mañana,
  marcados cuando la revisión tiene más de siete días o la lista no corrió el último día hábil.

**El tablero solo marca.** Escribe únicamente la decisión y quién la tomó (en candidatos) y el
estado, quién decidió y la decisión (en propuestas). Lo demás lo aplica la siguiente corrida:
la lista de la mañana mueve la etapa, y las propuestas aprobadas se aplican en la siguiente
sesión de Claude Code. El tablero nunca cambia una etapa, una ficha ni una certificación, nunca
lee Notion y nunca envía nada.

**Quién lo publica y cómo se comparte.** Lo publica quien aprueba, desde su cuenta, en Claude
Code: **"publica el tablero"** o **"muéstrame el tablero"**. Tiene que ser esa persona porque la
página le da los botones de las propuestas a quien la publicó. Si lo pide otra persona, el
directorio le da el link que ya está en `_config/fuentes.md`; si todavía no hay, le explica por
qué lo publica quien aprueba y le ofrece la demo. El link queda en `_config/fuentes.md`,
sección Tablero, y volver a publicar mantiene el mismo link; los datos se actualizan solos, sin
volver a publicar. Quien aprueba lo comparte desde el menú Compartir de la página con
coordinación y con quien consulta. Cada persona necesita la conexión de Google Sheets en Claude
y acceso a la hoja de datos: quien la lee, ve; quien la edita, decide.

---

## 8. La revisión semanal: corre sola

Una vez por semana, el día y a la hora que dice `_config/fuentes.md`, una rutina corre en la
nube, en la cuenta que dice ese mismo archivo, con todos los computadores apagados. Sigue el
método copiado en `_metodo/` y hace dos cosas seguidas:

1. **El barrido de certificaciones.** Crea `salidas/vencimientos-AAAA-MM-DD.md`. Abre con **"Lo
   que le toca a cada rol"**: para coordinación, las renovaciones que hay que pedir (vencidas,
   en 7 días, en 30 días) y las fechas o documentos que faltan (sin fecha, sin soporte), cada
   una con el link a la ficha y a la fila; para quien aprueba, cuántas propuestas esperan y
   desde cuándo, con el link al tablero. Después recuerda la regla de vigencia, resume los
   tramos y lista cada certificación de cada tramo. Agrega su fila en `estado` y en `uso`.
2. **La auditoría.** Crea `salidas/auditorias/AAAA-MM-DD-auditoria.md`. También abre con lo que
   le toca a cada rol:
   - coordinación: las corridas que faltaron y las fallas de la semana, las producciones
     pasadas de fecha sin cierre, los candidatos aprobados cuya producción no avanzó, las fichas
     y filas que hay que reparar o confirmar (incluidas las ediciones a mano) y los huecos con la
     pregunta que los cierra;
   - quien aprueba: **cada propuesta que espera, con cuántos días lleva**, hasta que se decida;
     las aprobadas que todavía no se aplicaron; la tabla de roles; un método desactualizado;
     archivos de la versión anterior del directorio que hay que pasar al formato actual.

   Agrega su fila en `uso`.

Ninguna de las dos cambia una ficha, una fila, una etapa ni una propuesta, ni envía nada: dicen
lo que encontraron y a quién le toca. Si un hueco ya se puede cerrar porque llegó el dato, la
auditoría de la rutina deja la línea escrita en su reporte para que se agregue en la siguiente
sesión.

### Cómo saber que corrió

- En `salidas/` están los dos reportes con la fecha de esta semana.
- En `estado` hay una fila nueva con resultado `bien`; en `uso`, una fila `barrido` y una
  `auditoría` desde `rutina`, cada una con la versión del método.
- En el tablero, los **días desde la última corrida buena** de la revisión son siete o menos.
  Si son más, aparecen marcados.
- Si una semana no corrió, el reporte siguiente lo dice en la parte de coordinación: "la rutina
  no corrió entre <fecha> y hoy".

### La auditoría cuando la pides

En Claude Code, **"organiza la carpeta"** corre la misma auditoría en el momento. Además puede
hacer tres arreglos mecánicos, y los cita en el reporte: cerrar con una línea nueva un hueco
cuyo dato ya llegó, mover a `freelancers/soportes/` un certificado que quedó suelto en la raíz
cuando su nombre dice de quién es, y renombrar una copia duplicada "(1)" idéntica a la
original. Lo demás lo deja como propuesta. Si ya hubo auditoría hoy, te responde con ese
reporte. Desde el proyecto de claude.ai no corre: necesita leer toda la carpeta.

---

## 9. Cambiar quién tiene qué rol

> "A partir de hoy <persona> coordina producción."

También vale "<persona> ya no aprueba altas" o "agrega a <persona> como consulta". **Solo quien aprueba
altas y bajas aplica un cambio de rol.**

- **Si lo pide quien aprueba**, en Claude Code, el directorio le muestra la tabla de roles antes
  y después y el plan de permisos que implica (quién gana o pierde acceso a la carpeta, a
  `_config/` y a `_metodo/`). Un sí cubre las dos cosas. Entonces actualiza la tabla de roles de
  `_config/empresa.md` (la anterior queda en su Historial con la fecha) y la de `CLAUDE.md`,
  aplica los permisos en Drive desde el navegador, con la sesión de Drive de quien aprueba
  abierta, vuelve a leer la lista de acceso y te dice cualquier diferencia. Si el cambio
  dejaría el directorio sin quien apruebe o sin nadie en coordinación, te lo dice y no hace
  nada.
- **Si lo pide otra persona**, no cambia nada: queda una fila `cambio de rol` `por aprobar` en
  `propuestas`, y quien aprueba la decide en el tablero o en el chat. Si la aprueba en el
  tablero, el cambio se aplica cuando quien aprueba repite la frase en Claude Code: ahí se
  muestran el antes y el después y se ajustan los permisos.

**La lista de la mañana corre en la cuenta de coordinación.** Si cambia quién coordina, la
persona nueva crea su propia lista de la mañana en su cuenta (el directorio la guía en una
sesión suya) y la anterior pausa la suya. Nadie puede crear ni pausar la rutina de la cuenta de
otra persona.

---

## 10. Lo que el directorio nunca hace, y por qué

- **No manda mensajes a los freelancers.** Los deja escritos y tú los envías. El que firma el
  mensaje eres tú, y los freelancers responden en el canal donde ya te conocen.
- **No reserva, no contrata, no paga, no invita al calendario.** Deja el texto de la invitación
  y la envías tú. Un sí anotado es información para el equipo, no un contrato.
- **No califica a nadie.** Escribe los hechos con fecha y autor que ustedes le cuentan; el orden
  de la lista corta es el de tus reglas.
- **No escribe en Notion ni fuera de esta carpeta.** Notion solo se lee.
- **No inventa.** Si una persona, una regla, una fecha o un contacto no está escrito, te lo dice
  y te ofrece registrarlo.
- **No borra.** Ni filas, ni fichas, ni reportes, ni huecos.

---

## 11. Cuando algo se ve raro

### Una rutina no corrió

**Cómo te das cuenta.** De la revisión semanal: no hay `vencimientos-AAAA-MM-DD.md` con la
fecha de esta semana, el tablero marca los días desde la última corrida buena, o el reporte
siguiente dice que la rutina no corrió. De la lista de la mañana: no hay `lista-AAAA-MM-DD.md`
de hoy, o el tablero marca que no corrió el último día hábil.

1. **Pídelo en Claude Code.** Para la revisión semanal, **"corre el barrido"** y después
   **"organiza la carpeta"**. Para la lista, **"¿qué hay para hoy?"**. Hacen lo mismo que la
   rutina, y correrlos dos veces no cambia nada. Con eso ya tienes lo de hoy.
2. **Revisa la rutina en la cuenta donde corre** (`_config/fuentes.md` dice cuál y a qué hora).
   Una rutina es de la cuenta que la creó: solo esa persona la ve. En claude.ai/code/routines,
   comprueba que siga activa, con el día y la hora acordados.
3. **Revisa sus conexiones.** La revisión semanal necesita Google Drive, Google Sheets y Google
   Docs; la lista de la mañana, las mismas y Notion si usan Notion. Si alguna pide volver a
   autorizar, lo hace la persona dueña de la cuenta con su propia sesión; el directorio nunca
   te pide una contraseña.
4. **Córrela una vez a mano** desde esa cuenta, con el botón de correrla ahora, y mira que
   aparezcan el reporte en `salidas/` y sus filas en la hoja.

Si a la rutina le falta la conexión con Google Sheets, no puede dejar ni siquiera su fila de
falla: lo vas a ver como una semana o un día sin corrida.

### Una fila de falla en `uso`

Una fila con resultado `falla` dice en la columna `Conteos` qué paso falló y por qué, por
ejemplo `paso=conectores error=sin-drive` o `paso=notion error=sin-conector`. La auditoría
semanal lista todas las fallas de los últimos siete días en la parte de coordinación, y el
tablero las muestra en el panel de uso.

| Lo que dice | Qué pasó | Qué haces |
|---|---|---|
| `conectores` | a la rutina o a la sesión le falta una conexión | volver a conectarla en la cuenta donde corre (paso 3 de arriba) |
| el nombre de una pestaña | la pestaña no está, o su nombre o su primera fila cambiaron | devolverle exactamente el nombre y la primera fila que tenía, la única corrección a mano que se le hace a la hoja; mientras tanto la rutina se detiene en vez de leerla como vacía |
| `notion` | Notion no respondió | ver la sección siguiente |
| otro paso | una ruta, una copia del método o un archivo que no coincide | mostrarle la fila a quien aprueba, que es quien cambia `_metodo/` |

Arreglada la causa, vuelve a correrla. La fila de falla no se edita ni se borra: es el
registro de lo que pasó.

### Notion no se leyó

La primera línea de la lista de la mañana dice "Notion no se leyó hoy" y por qué, y hay una fila
`falla` en `uso` con `paso=notion`. El resto de la lista vale igual; lo que falta ese día es el
cruce con las propuestas. Causas frecuentes: la conexión con Notion no está en la rutina de la
mañana o venció, o la base que nombra `_config/fuentes.md` cambió de nombre o de lugar.
Coordinación vuelve a conectar Notion en su cuenta y en su rutina; si cambió la base, quien
aprueba corrige la sección Notion de `_config/fuentes.md`. La siguiente lista vuelve a leerla.

### El método está desactualizado

Las rutinas siguen la copia del método que está en `_metodo/`, y cada reporte y cada fila dicen
qué versión usaron. Cuando el directorio se actualiza, esa copia no cambia sola. La auditoría lo
nota y se lo dice a quien aprueba: "método desactualizado" (una copia más vieja que la
instalada, una copia que falta o una copia sin su línea de versión).

Quien aprueba lo arregla en Claude Code con **"actualiza el método"**: el directorio compara cada
copia, guarda la anterior con su versión en el nombre (no la borra), pone la nueva, deja la
línea en el Historial de `_config/fuentes.md` y te dice qué rutina sigue qué versión. Hazlo
también después de cada actualización del directorio. La auditoría nunca cambia el método por
su cuenta.

### Una producción quedó abierta

Si la fecha de una producción ya pasó y no tiene cierre, la lista de la mañana y la auditoría te
lo dicen. Ciérrala con una frase (sección 3) o dile **"esa producción no se hizo"**.

### Algo aprobado en el tablero no se aplicó

Las decisiones del tablero se aplican en la siguiente corrida o sesión: la etapa, con la próxima
lista de la mañana; una propuesta aprobada, en la siguiente sesión de Claude Code (un cambio de
rol, cuando quien aprueba repite la frase). Mientras tanto, la auditoría la lista como aprobada
sin aplicar, con cuántos días lleva. Si la decisión la marcó alguien sin ese rol, no se aplica y
queda esperando a quien corresponde.

---

## 12. Todas las frases

| Frase | Quién | Qué pasa | Dónde |
|---|---|---|---|
| "Necesito un <rol> <día> a las <hora> en <lugar>, exige <certificación>" | coordinación | abre la solicitud con lista corta, excluidos y mensajes | Claude Code |
| "Anota que el <día> hay una producción" | coordinación | la deja `por cubrir`, sin lista | Claude Code |
| "Aprueba a <persona>", "descarta a <persona>" | coordinación | decide los candidatos | Claude Code o tablero |
| "Ya le escribí a <persona> a las <hora>" | coordinación | empieza la ventana de espera | Claude Code |
| "<persona> dijo que sí a las <hora>", "<persona> no puede" | coordinación | anota la respuesta, quién quedó y la invitación | Claude Code |
| "Nadie contestó en la ventana" | coordinación | propone el siguiente mensaje o las siguientes personas | Claude Code |
| "La propuesta en Notion es <link>" | coordinación | une la producción con su propuesta | Claude Code |
| "Cierra la del <producción>; <persona> entregó <hecho>" | coordinación | cierra y lleva el hecho a la ficha | Claude Code |
| "Esa producción no se hizo", "nadie pudo" | coordinación | la deja `sin cubrir` con la razón | Claude Code |
| "¿En qué va la solicitud del <producción>?" | todos | responde con la etapa, los candidatos y las respuestas | Claude Code o claude.ai |
| "Agrega a <persona>, <especialidad>, <canal>, <idioma>, <certificación> vence el <fecha>" | coordinación | crea la ficha, sus filas y el alta para quien aprueba | Claude Code |
| "<persona> ahora escribe por <canal>" | coordinación | corrige la ficha o la fila, con Historial | Claude Code |
| "<persona> entregó <hecho> el <fecha>, lo dijo <quién>" | coordinación | agrega el hecho con fecha | Claude Code |
| "<persona> está en pausa hasta el <fecha>, <razón>" | coordinación | la pone `en pausa` | Claude Code |
| "<persona> no vuelve" | cualquiera | propuesta `no volver a llamar`; si lo dice quien aprueba, se aplica | Claude Code |
| "Apruebo lo de <persona>", "apruebo el alta de <persona>", "descarta lo de <persona>: <razón>" | quien aprueba | decide una propuesta | Claude Code o tablero |
| "Repara la ficha de <persona>" | coordinación o quien aprueba | propone el arreglo y lo aplica con tu sí | Claude Code |
| "¿Quién sabe hacer <trabajo>?", "¿quién edita con detalle?" | todos | responde con fichas y fechas | Claude Code o claude.ai |
| "<persona> renovó su curso de <certificación>, vence el <fecha>" | coordinación | fila nueva, la anterior `reemplazada` | Claude Code |
| "Dejé en soportes el certificado de <certificación> de <persona>" | coordinación | registra el documento | Claude Code |
| "¿Quién tiene <certificación> vigente el <fecha>?" | todos | quién cumple, quién no y por qué | Claude Code o claude.ai |
| "¿Qué certificaciones vencen?" | todos | responde con el reporte de la semana o con la hoja | Claude Code o claude.ai |
| "Corre el barrido" | cualquiera | crea el reporte de vencimientos de hoy | Claude Code |
| "Organiza la carpeta" | coordinación o quien aprueba | corre la auditoría ahora | Claude Code |
| "¿Qué hay para hoy?", "¿qué hay mañana?" | todos | la lista de la mañana | Claude Code o claude.ai (solo responde) |
| "Muéstrame el tablero", "publica el tablero" | quien aprueba | publica o actualiza el tablero | Claude Code |
| "A partir de hoy <persona> coordina producción" | quien aprueba (los demás, como propuesta) | cambia la tabla de roles y los permisos | Claude Code |
| "Actualiza el método" | quien aprueba | pone al día la copia que siguen las rutinas | Claude Code |
