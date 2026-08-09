# SKILLS DESIGN: Asistente Personal OpenClaw

Este documento define la arquitectura y el diseño técnico de las dos habilidades personalizadas implementadas para el agente de OpenClaw, asegurando que utilicen el contexto de los archivos de configuración y las herramientas integradas.

---

## Skill 1: Diario de Aprendizaje Diario (`daily-learning-journal`)

1. **¿Qué hace esta skill?**
   Recopila los puntos clave de aprendizaje técnico del día proporcionados en lenguaje natural por el usuario, los formatea con una estructura profesional y añade una nueva entrada formal a un documento en Google Docs utilizado como diario personal de conocimiento.

2. **¿Qué input necesita el agente?**
   * **Input del usuario:** Un resumen en bruto de los conceptos o retos técnicos aprendidos durante la jornada.
   * **Contexto del agente (Archivos de configuración):** Utiliza los datos del archivo `USER.md` para contextualizar el rol de ingeniería de IA y el perfil profesional, y `TOOLS.md` para identificar el documento y la convención de formato.

3. **¿Cómo es un buen output?**
   * **Formato:** Un bloque de texto estructurado en Markdown con título fechado, resumen técnico, retos superados y siguientes pasos.
   * **Destino:** Inserción automática al final del documento de Google Docs especificado en el entorno.
   * **Verificación:** Se confirma el éxito cuando el documento muestra la nueva entrada añadida correctamente con el tono y estilo definidos en `SOUL.md`.

---

## Skill 2: Resumen Diario de GitHub (`github-daily-briefing`)

1. **¿Qué hace esta skill?**
   Lee los issues abiertos y commits recientes de los repositorios de trabajo del usuario (conforme a su stack en `USER.md`) y redacta un briefing técnico resumido.

2. **¿Qué input necesita el agente?**
   * **Input del usuario:** Comando de activación en lenguaje natural para solicitar el estado de los repositorios de código.
   * **Contexto del agente (Archivos de configuración):** Utiliza los datos del archivo `USER.md` para enfocarlo al stack de desarrollo (React, Next.js, Python) y `TOOLS.md` para conocer los canales de salida configurados[cite: 1].

3. **¿Cómo es un buen output?**
   * **Formato:** Un mensaje en formato Markdown estructurado con viñetas técnicas destacando la actividad de código más relevante.
   * **Destino:** Canal de Telegram configurado o salida directa en la sesión de trabajo[cite: 1].
   * **Verificación:** Se verifica que el briefing recopila correctamente los últimos commits y estados del repositorio de forma clara, concisa y alineada con la personalidad técnica del agente.