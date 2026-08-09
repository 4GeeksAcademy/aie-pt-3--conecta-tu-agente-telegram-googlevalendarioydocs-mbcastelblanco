# SKILLS DESIGN: Asistente Personal OpenClaw

Este documento define la arquitectura y el diseño técnico de las dos habilidades personalizadas implementadas para el agente de OpenClaw, asegurando que utilicen el contexto de los archivos de configuración y las herramientas integradas.

---

## Skill 1: Diario de Aprendizaje Diario (`daily-learning-journal`)

1. **¿Qué hace esta skill?**
   Recopila los puntos clave de aprendizaje técnico del día proporcionados en lenguaje natural por el usuario, los formatea con una estructura profesional y añade una nueva entrada formal a un documento en Google Docs utilizado como diario personal de conocimiento.

2. **¿Qué input necesita el agente?**
   * **Input del usuario:** Un resumen en bruto de los conceptos o retos técnicos aprendidos durante la jornada.
   * **Contexto del agente (Archivos de configuración):** Utiliza los datos del archivo `USER.md` para contextualizar el rol de ingeniería de IA y el perfil profesional, y `TOOLS.md` para identificar el ID y la convención de la carpeta y documento por defecto en Google Docs.

3. **¿Cómo es un buen output?**
   * **Formato:** Un bloque de texto estructurado en Markdown con título fechado, resumen técnico, retos superados y siguientes pasos.
   * **Destino:** Inserción automática al final del documento de Google Docs especificado en el entorno de Composio.
   * **Verificación:** Se confirma el éxito cuando el documento de Google Docs muestra la nueva entrada añadida correctamente con el tono y estilo definidos en `SOUL.md`.

---

## Skill 2: Planificación de Sesión de Estudio y Tareas (`study-session-planner`)

1. **¿Qué hace esta skill?**
   Toma una descripción en lenguaje natural de una sesión de estudio o desarrollo (por ejemplo: *"necesito dos horas el jueves por la tarde para avanzar con Python y automatizaciones"*), calcula los huecos óptimos y programa de forma autónoma el evento correspondiente en Google Calendar junto con una tarea asociada en Google Tasks si procede.

2. **¿Qué input necesita el agente?**
   * **Input del usuario:** Una frase descriptiva con la intención, duración aproximada y preferencia de horario.
   * **Contexto del agente (Archivos de configuración):** Se basa en `TOOLS.md` para conocer el calendario predeterminado por defecto, las etiquetas de color o formato, y en `AGENTS.md` para respetar los límites de privacidad y validación antes de crear eventos definitivos.

3. **¿Cómo es un buen output?**
   * **Formato:** Un evento formal creado en Google Calendar con título descriptivo, hora de inicio/fin exacta y una notificación de confirmación enviada al usuario.
   * **Destino:** Google Calendar (y opcionalmente un aviso de confirmación por Telegram).
   * **Verificación:** Se verifica visualmente en la interfaz de Google Calendar que el evento se ha agendado en el día y franja horaria correcta, respetando las directrices de estilo del agente.