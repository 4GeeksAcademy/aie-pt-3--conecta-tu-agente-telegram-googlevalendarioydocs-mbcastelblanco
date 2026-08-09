---
name: student-project-status
description: Recupera proyectos asignados del estudiante desde la API de 4Geeks y normaliza su estado.
---
# Instrucciones

Esta skill consulta la API de BreatheCode/4Geeks para listar proyectos o assets del estudiante autenticado.

## Objetivo
- Devolver una tabla con: proyecto, estado, detalle.
- Estados permitidos: pendiente, entregado, calificado.

## Reglas de seguridad (obligatorias)
- Nunca pedir que el usuario pegue el token en el chat.
- Nunca guardar el token en archivos (`.env`, markdown, scripts, logs).
- Leer token solo en memoria de sesion con prompt silencioso.
- Limpiar variables sensibles al terminar (`unset STUDENT_TOKEN`).

## Flujo operativo recomendado
1. Definir base URL en la sesion:
   - `export API4G="https://breathecode.herokuapp.com"`
2. Solicitar token en terminal sin eco:
   - `read -s -p "Student Token 4Geeks: " STUDENT_TOKEN; echo`
3. Validar autenticacion:
   - `curl -sS -o /tmp/4g_me.json -w "%{http_code}" -H "Authorization: Token $STUDENT_TOKEN" "$API4G/v1/auth/user/me"`
4. Obtener proyectos/assets:
   - `curl -sS -o /tmp/4g_assets.json -w "%{http_code}" -H "Authorization: Token $STUDENT_TOKEN" "$API4G/v1/registry/asset"`
5. Parsear y normalizar estados a `pendiente | entregado | calificado`.
6. Limpiar token:
   - `unset STUDENT_TOKEN`

## Normalizacion de estado
Aplicar estas reglas en orden:
1. `calificado` si existe evidencia de calificacion o revision final.
   - Campos posibles: `grade`, `score`, `revision_status` en valores aprobados/rechazados, `reviewed_at`.
2. `entregado` si existe evidencia de entrega pero no calificacion final.
   - Campos posibles: `delivered_at`, `delivery_url`, `submission` no vacio, `task_status=DELIVERED`.
3. `pendiente` en cualquier otro caso.

## Salida esperada
- Tabla Markdown con columnas:
  - `proyecto`: nombre legible (`title`, `name`, `slug` o equivalente).
  - `estado`: pendiente, entregado o calificado.
  - `detalle`: texto corto con pista del campo usado para clasificar.

## Manejo de errores
- Si `/v1/auth/user/me` responde 401: devolver "Token invalido o inactivo".
- Si `/v1/registry/asset` responde 404 o estructura inesperada: devolver "Endpoint no disponible o esquema no reconocido" y sugerir inspeccion controlada de JSON.
- Si no hay resultados: devolver "No se encontraron proyectos asignados".
