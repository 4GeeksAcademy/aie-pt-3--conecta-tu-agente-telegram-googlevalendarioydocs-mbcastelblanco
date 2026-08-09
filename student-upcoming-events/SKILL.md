---
name: student-upcoming-events
description: Lista mentorias, clases o eventos proximos del estudiante desde la API de 4Geeks.
---
# Instrucciones

Esta skill consulta la agenda del estudiante y devuelve solo eventos futuros (clases en vivo, mentorias, workshops).

## Objetivo
- Mostrar proximas sesiones relevantes del estudiante.
- Entregar una vista ordenada por fecha de inicio.
- Mantener seguridad de autenticacion con token solo en memoria de sesion.

## Reglas de seguridad (obligatorias)
- Nunca pedir que el usuario pegue el token en chat.
- Nunca guardar token en archivos (`.env`, markdown, scripts, logs).
- Leer token con prompt silencioso (`read -s`).
- Limpiar variable sensible al terminar (`unset STUDENT_TOKEN`).

## Endpoints
- Base URL: `https://breathecode.herokuapp.com`
- Identidad: `GET /v1/auth/user/me`
- Eventos: `GET /v1/events`
- Fallback: `GET /v1/events/me`
- Header: `Authorization: Token <STUDENT_TOKEN>`

## Flujo de ejecucion
1. Validar sesion con `/v1/auth/user/me`.
2. Consultar eventos con `/v1/events`.
3. Si falla por esquema o permisos, reintentar con `/v1/events/me`.
4. Detectar campos de fecha (`start`, `starting_at`, `start_at`, `start_time`).
5. Filtrar solo eventos con inicio >= ahora.
6. Excluir eventos cancelados.
7. Ordenar por inicio ascendente.
8. Entregar salida final en tabla.
9. Limpiar token de memoria.

## Reglas de normalizacion
- `evento`: usar `title`, luego `name`, luego `slug`, luego `event-<id>`.
- `tipo`: usar `event_type`, `type`, `category` o `session_type`; si falta, `evento`.
- `inicio`: fecha/hora normalizada en ISO o zona horaria del usuario si esta disponible.
- `fin`: usar `end`, `ending_at`, `end_at`, `end_time`; si falta, `-`.
- `estado`: usar `status`; si no existe, `programado`.
- `enlace`: usar `url`, `join_url`, `meeting_url`; si no existe, `-`.

## Formato de salida
- Si hay eventos:
  - Tabla Markdown con columnas:
    - `evento`
    - `tipo`
    - `inicio`
    - `fin`
    - `estado`
    - `enlace`
- Si no hay eventos:
  - `No tienes mentorias o clases proximas.`

## Manejo de errores
- `401` en identidad: `Token invalido o inactivo`.
- `404` en eventos: `No hay endpoint de eventos disponible para esta cuenta`.
- JSON vacio o no interpretable: `No se pudo interpretar la agenda de eventos`.
