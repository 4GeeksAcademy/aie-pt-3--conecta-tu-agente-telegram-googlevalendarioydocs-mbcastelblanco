# LOG DE SKILLS (Bitácora de Capacidades)

---
## PROYECTO 1: Mi Agente, A Mi Manera: Enseñando Nuevas Skills a Tu Asistente Personal
---
## Fase 1: Conversación de Descubrimiento y Onboarding de Credenciales

* **Prompt inicial en lenguaje natural:** 
  > "Quiero darte la habilidad de conectarte a mi cuenta de 4Geeks usando mi token de estudiante, sin que tenga que desarrollar código de mi parte. ¿Qué debemos hacer?"[cite: 1]

* **Sugerencia literal de OpenClaw:**
  "Lo que debemos hacer es un onboarding de credencial, no desarrollo:
  1. Crear o localizar tu Student Token en 4Geeks.
  2. Guardarlo como secreto en Composio/OpenClaw (no en archivos, no en chat, no en git).
  3. Configurar la conexión de 4Geeks en Composio usando ese secreto en el header de autenticación.
  4. Probar una llamada de solo lectura (por ejemplo “mi perfil” o “mis cohortes”) para validar que el token funciona.
  5. Activar esa conexión para las skills/comandos del agente.

  Configuración recomendada:
  * Auth header: Authorization: Bearer TU_TOKEN (si 4Geeks usa otro formato, lo ajustamos).
  * Permisos mínimos: solo scopes necesarios.
  * Rotación: definir fecha de renovación del token.
  * Seguridad: nunca pegar el token en conversaciones, logs o repositorio."

* **Información solicitada por el agente:**
  * Localización y creación del Student Token de 4Geeks[cite: 1].
  * Configuración segura del mismo dentro de Composio/OpenClaw[cite: 1].

## Fase 2: Diseno de Skill 2 - Proyectos Asignados

* **Objetivo funcional:**
  Recuperar la lista de proyectos o assets asignados al estudiante y reportar su estado actual en tres categorias de negocio:
  * `pendiente`
  * `entregado`
  * `calificado`

* **Endpoint validado para consulta autenticada:**
  * `GET https://breathecode.herokuapp.com/v1/registry/asset`
  * Header de autenticacion confirmado para esta API:
    * `Authorization: Token <STUDENT_TOKEN>`

* **Verificacion de sesion previa recomendada:**
  * `GET https://breathecode.herokuapp.com/v1/auth/user/me`
  * Exito esperado: `HTTP 200`

* **Controles de seguridad aplicados al diseno:**
  * No persistir token en ningun archivo del repositorio.
  * No imprimir token en consola ni en logs.
  * Cargar token solo en memoria de sesion con `read -s`.
  * Ejecutar `unset STUDENT_TOKEN` al finalizar la consulta.

* **Artefactos creados:**
  * Skill implementada en `student-project-status/SKILL.md`.

---
## PROYECTO 2: Enseñándole a OpenClaw a seguir tu progreso
---

### Skill 1 — Autenticar

* **Solicitud en lenguaje natural:**
  > "Empecemos por la Skill 1: Autenticar. Dime qué debo hacer paso a paso para verificar que mi token es válido y que la sesión está activa usando la API."

* **Skill creada con ayuda de OpenClaw:**
  * Un flujo de validación basado en comandos seguros (`curl`) que emplea los endpoints de autenticación y verificación de sesión (`/v1/auth/user/me` y `/v1/auth/token/verify`), garantizando que la credencial no se quede almacenada de forma persistente en archivos de código (limpieza mediante `unset`).

* **Prueba que demuestra que funciona:**
  * Ejecución exitosa del script de verificación con respuesta de estado `HTTP 200` validando la sesión activa del usuario.

### Skill 2 — Obtener mis proyectos

* **Solicitud en lenguaje natural:**
  > "Ahora vamos con la Skill 2: Obtener mis proyectos. Ayúdame a diseñar una skill para recuperar mi lista de proyectos asignados y su estado actual desde la API de 4Geeks..."

* **Skill creada con ayuda de OpenClaw:**
  * Recuperación de proyectos asignados aplicando un criterio de mapeo de estado específico:
    * `calificado`: si hay evidencia de calificación o revisión final.
    * `entregado`: si hay evidencia de entrega sin calificación final.
    * `pendiente`: si no hay entrega ni calificación.

* **Prueba que demuestra que funciona:**
  * (Apunta aquí brevemente el resultado de la ejecución en vivo o la tabla de proyectos que te devuelva el agente).

### Skill 3 — Obtener trabajo pendiente

* **Solicitud en lenguaje natural:**
  > "Continuemos con la Skill 3: Obtener trabajo pendiente."

* **Skill creada con ayuda de OpenClaw:**
  * Definicion de una skill dedicada a responder solo lo que falta completar, reutilizando la fuente autenticada de assets/proyectos.
  * Criterio de filtrado:
    * Excluir `calificado`.
    * Excluir `entregado`.
    * Incluir solo `pendiente`.
  * Priorizacion de salida para accion inmediata:
    * Vencidos primero.
    * Luego proximos a vencer.
    * Luego sin fecha limite.

* **Controles de seguridad incluidos:**
  * Token solo en memoria de sesion con `read -s`.
  * Sin persistencia del token en `.env` ni archivos markdown.
  * Limpieza final con `unset STUDENT_TOKEN`.

* **Artefacto creado:**
  * `student-pending-work/SKILL.md`

### Skill 4 — Obtener resumen de progreso

* **Solicitud en lenguaje natural:**
  > "Vamos con la Skill 4: Obtener resumen de progreso."

* **Skill creada con ayuda de OpenClaw:**
  * Definicion de una skill para calcular avance general del curso con base en proyectos/assets del estudiante.
  * Metricas principales definidas:
    * `porcentaje completado`
    * `pendientes / total`
    * `entregados / total`
    * `calificados / total`
  * Formula central:
    * `completados = entregados + calificados`
    * `porcentaje_completado = (completados / total) * 100`

* **Controles de seguridad incluidos:**
  * Token solo en memoria de sesion con `read -s`.
  * Sin almacenamiento del token en archivos o logs.
  * Limpieza final de credencial con `unset STUDENT_TOKEN`.

* **Artefacto creado:**
  * `student-progress-summary/SKILL.md`

### Skill 5 — Obtener mentorias o eventos proximos

* **Solicitud en lenguaje natural:**
  > "Creemos la Skill 5: Obtener mentorias o eventos proximos."

* **Skill creada con ayuda de OpenClaw:**
  * Definicion de una skill para consultar agenda futura del estudiante (clases en vivo, workshops, mentorias).
  * Endpoint principal identificado para agenda autenticada:
    * `GET /v1/events`
  * Endpoint alterno definido para compatibilidad:
    * `GET /v1/events/me`
  * Criterio de salida:
    * Mostrar solo eventos con fecha de inicio futura.
    * Excluir eventos cancelados.
    * Ordenar por fecha de inicio ascendente.

* **Controles de seguridad incluidos:**
  * Token unicamente en memoria de sesion con `read -s`.
  * Prohibido persistir token en archivos del repositorio.
  * Limpieza final con `unset STUDENT_TOKEN`.

* **Artefacto creado:**
  * `student-upcoming-events/SKILL.md`

### Skill 6 — Consultar perfil del estudiante o resumen de asistencia

* **Solicitud en lenguaje natural:**
  > "Creemos la Skill 6: consultar el perfil del estudiante o el resumen de asistencia"

* **Skill creada con ayuda de OpenClaw:**
  * Modo `perfil`:
    * Consulta identidad del estudiante con `GET /v1/auth/user/me`.
    * Devuelve campos clave de cuenta.
  * Modo `asistencia`:
    * Usa endpoint dedicado si existe en el tenant.
    * Si no existe, calcula un resumen de asistencia por fallback desde `GET /v1/events/me` usando estados de evento.

* **Controles de seguridad incluidos:**
  * Token solo en memoria de sesion (`read -s`).
  * Sin persistencia del token en archivos o logs.
  * Limpieza final de credencial con `unset STUDENT_TOKEN`.

* **Artefacto creado:**
  * `student-profile-attendance/SKILL.md`