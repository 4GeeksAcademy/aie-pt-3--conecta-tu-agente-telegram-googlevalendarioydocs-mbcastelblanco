---
name: student-profile-attendance
description: Consulta perfil del estudiante y resumen de asistencia de forma segura en 4Geeks.
---
# Instrucciones

Esta skill permite dos modos: `perfil` y `asistencia`.

## Objetivo
- Entregar perfil del estudiante autenticado.
- Entregar resumen de asistencia cuando existan datos.
- Mantener autenticacion segura sin persistir el token.

## Reglas de seguridad (obligatorias)
- No recibir token por chat.
- No guardar token en archivos (`.env`, markdown, scripts, logs).
- Solicitar token en terminal con prompt silencioso (`read -s`).
- Limpiar variable sensible al terminar (`unset STUDENT_TOKEN`).

## Endpoints
- Base URL: `https://breathecode.herokuapp.com`
- Perfil: `GET /v1/auth/user/me`
- Asistencia fallback: `GET /v1/events/me`
- Header: `Authorization: Token <STUDENT_TOKEN>`

## Flujo de ejecucion
1. Solicitar modo al usuario: `perfil` o `asistencia`.
2. Validar sesion con `GET /v1/auth/user/me`.
3. Si modo `perfil`:
   - Mostrar campos clave disponibles: `id`, `first_name`, `last_name`, `email`, `timezone`, `academy`.
4. Si modo `asistencia`:
   - Intentar endpoint dedicado si el tenant lo tiene configurado.
   - Si no existe, usar `GET /v1/events/me` para estimar asistencia por estado.
5. Entregar respuesta en Markdown.
6. Limpiar token de memoria.

## Reglas de calculo de asistencia (fallback)
- Incluir eventos no cancelados.
- Estados positivos: `attended`, `done`, `completed`.
- Estados negativos: `absent`, `missed`, `no_show`.
- `total_considerado = positivos + negativos`
- `porcentaje_asistencia = (positivos / total_considerado) * 100`
- Si `total_considerado = 0`, devolver: `No hay datos suficientes para calcular asistencia.`

## Formato de salida
- Modo `perfil`:
  - Lista de campos clave con valores.
- Modo `asistencia`:
  - Resumen corto + tabla:
    - `metrica | valor`
    - `eventos_considerados`
    - `asistidos`
    - `ausentes`
    - `porcentaje_asistencia`

## Manejo de errores
- `401` en perfil: `Token invalido o inactivo`.
- `404` en endpoint de asistencia dedicado: usar fallback de eventos y reportarlo.
- Respuesta vacia/no parseable: `No se pudo interpretar la respuesta de perfil/asistencia`.
