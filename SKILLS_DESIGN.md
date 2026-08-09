# SKILLS DESIGN: Asistente Personal OpenClaw

Este documento define la arquitectura y el diseno tecnico de las habilidades personalizadas implementadas para el agente de OpenClaw, asegurando que utilicen el contexto de los archivos de configuracion y las herramientas integradas.

---

## Skill 1: Diario de Aprendizaje Diario (`daily-learning-journal`)

1. **Que hace esta skill?**
   Recopila los puntos clave de aprendizaje tecnico del dia proporcionados en lenguaje natural por el usuario, los formatea con una estructura profesional y anade una nueva entrada formal a un documento en Google Docs utilizado como diario personal de conocimiento.

2. **Que input necesita el agente?**
   * **Input del usuario:** Un resumen en bruto de los conceptos o retos tecnicos aprendidos durante la jornada.
   * **Contexto del agente (Archivos de configuracion):** Utiliza los datos del archivo `USER.md` para contextualizar el rol de ingenieria de IA y el perfil profesional, y `TOOLS.md` para identificar el documento y la convencion de formato.

3. **Como es un buen output?**
   * **Formato:** Un bloque de texto estructurado en Markdown con titulo fechado, resumen tecnico, retos superados y siguientes pasos.
   * **Destino:** Insercion automatica al final del documento de Google Docs especificado en el entorno.
   * **Verificacion:** Se confirma el exito cuando el documento muestra la nueva entrada anadida correctamente con el tono y estilo definidos en `SOUL.md`.

---

## Skill 2: Proyectos Asignados 4Geeks (`student-project-status`)

1. **Que hace esta skill?**
   Consulta la API de BreatheCode/4Geeks para recuperar los proyectos o asignaciones del estudiante autenticado y devuelve una lista resumida con su estado normalizado: `pendiente`, `entregado` o `calificado`.

2. **Que input necesita el agente?**
   * **Input del usuario:** Comando como "muestrame mis proyectos".
   * **Contexto del agente (Archivos de configuracion):**
     * `TOOLS.md` para respetar que todas las acciones externas pasan por las integraciones definidas.
     * Token de estudiante en memoria de sesion (no en archivos), inyectado en runtime.

3. **Como es un buen output?**
   * **Formato:** Tabla Markdown con columnas: `proyecto`, `estado`, `detalle`.
   * **Destino:** Respuesta directa en la sesion (o canal conectado).
   * **Verificacion:** Se confirma exito si:
     * Endpoint de autenticacion responde `200`.
     * Endpoint de activos o proyectos responde JSON.
     * Cada item queda mapeado a uno de los estados: `pendiente`, `entregado`, `calificado`.

4. **Reglas de seguridad para esta skill**
   * Nunca imprimir ni persistir el token en texto plano.
   * No guardar token en `.env`, `SKILL_LOG.md`, ni cualquier archivo del repo.
   * Leer token con prompt silencioso (`read -s`) y limpiar variable al finalizar (`unset`).

---

## Skill 3: Obtener Trabajo Pendiente (`student-pending-work`)

1. **Que hace esta skill?**
   Detecta especificamente que trabajo le falta completar al estudiante en 4Geeks, tomando los assets/proyectos autenticados y filtrando solo los que siguen pendientes.

2. **Que input necesita el agente?**
   * **Input del usuario:** Comando como "que me falta completar" o "dime mi trabajo pendiente".
   * **Contexto del agente (Archivos de configuracion):**
     * `TOOLS.md` para respetar integraciones externas activas.
     * Token de estudiante en memoria de sesion (no persistido en archivos).

3. **Como es un buen output?**
   * **Formato:** Lista priorizada o tabla Markdown con columnas: `proyecto`, `estado`, `siguiente accion`.
   * **Destino:** Respuesta directa en la sesion.
   * **Verificacion:**
     * El endpoint de identidad responde `200`.
     * El endpoint de assets/proyectos devuelve datos.
     * El filtro excluye `entregado` y `calificado`.
     * El resultado final solo contiene `pendiente`.

4. **Reglas de decision para "pendiente"**
   * Marcar como `pendiente` cuando no exista evidencia de entrega ni calificacion final.
   * Excluir items `entregado` (entrega detectada sin nota final).
   * Excluir items `calificado` (nota/revision final detectada).
   * Si no hay ningun item pendiente, responder explicitamente: "No tienes trabajo pendiente".

---

## Skill 4: Obtener Resumen de Progreso (`student-progress-summary`)

1. **Que hace esta skill?**
   Calcula una vision general del avance del estudiante en su curso usando datos de la API de 4Geeks: porcentaje completado, proyectos entregados vs totales y proyectos calificados vs totales.

2. **Que input necesita el agente?**
   * **Input del usuario:** Comando como "dame mi resumen de progreso" o "cuanto llevo del curso".
   * **Contexto del agente (Archivos de configuracion):**
     * `TOOLS.md` para respetar el uso de integraciones externas definidas.
     * Token de estudiante solo en memoria de sesion (sin persistencia).

3. **Como calcula el progreso?**
   * **Total de trabajo:** cantidad total de items devueltos por la fuente de proyectos/assets.
   * **Completados:** items en estado `entregado` o `calificado`.
   * **Calificados:** items en estado `calificado`.
   * **Formula principal:**
     * `porcentaje_completado = (completados / total) * 100`

4. **Como es un buen output?**
   * **Formato:** Resumen Markdown con metricas clave y tabla corta de conteos.
   * **Metricas minimas:**
     * `porcentaje completado`
     * `entregados / total`
     * `calificados / total`
     * `pendientes / total`
   * **Destino:** Respuesta directa en la sesion.
   * **Verificacion:**
     * Endpoint de identidad responde `200`.
     * Endpoint de assets/proyectos responde `200`.
     * Los conteos cuadran con el total.

5. **Reglas de seguridad para esta skill**
   * Nunca imprimir ni persistir el token en texto plano.
   * No guardar token en `.env`, markdown o scripts del repo.
   * Cargar token con prompt silencioso (`read -s`) y limpiar con `unset` al finalizar.

---

## Skill 5: Resumen Diario de GitHub (`github-daily-briefing`)

1. **Que hace esta skill?**
   Lee los issues abiertos y commits recientes de los repositorios de trabajo del usuario (conforme a su stack en `USER.md`) y redacta un briefing tecnico resumido.

2. **Que input necesita el agente?**
   * **Input del usuario:** Comando de activacion en lenguaje natural para solicitar el estado de los repositorios de codigo.
   * **Contexto del agente (Archivos de configuracion):** Utiliza los datos del archivo `USER.md` para enfocarlo al stack de desarrollo (React, Next.js, Python) y `TOOLS.md` para conocer los canales de salida configurados.

3. **Como es un buen output?**
   * **Formato:** Un mensaje en formato Markdown estructurado con vietas tecnicas destacando la actividad de codigo mas relevante.
   * **Destino:** Canal de Telegram configurado o salida directa en la sesion de trabajo.
   * **Verificacion:** Se verifica que el briefing recopila correctamente los ultimos commits y estados del repositorio de forma clara, concisa y alineada con la personalidad tecnica del agente.
