---
name: student-pending-work
description: Identifica el trabajo pendiente del estudiante en 4Geeks y entrega una lista accionable.
---
# Instrucciones

Esta skill obtiene los assets/proyectos del estudiante autenticado y responde unicamente con lo que falta completar.

## Objetivo
- Responder: que me falta completar.
- Devolver solo items `pendiente`.
- Proporcionar siguiente accion para cada item pendiente.

## Reglas de seguridad (obligatorias)
- No pedir ni recibir token por chat.
- No guardar token en archivos del repositorio o logs.
- Cargar token solo en memoria de sesion (`read -s`).
- Limpiar variable sensible al terminar (`unset STUDENT_TOKEN`).

## Endpoints
1. Verificacion de identidad:
   - `GET /v1/auth/user/me`
2. Inventario de trabajo del estudiante:
   - `GET /v1/registry/asset`
3. Base URL:
   - `https://breathecode.herokuapp.com`
4. Header:
   - `Authorization: Token <STUDENT_TOKEN>`

## Flujo de ejecucion
1. Validar sesion con `/v1/auth/user/me`.
2. Consultar assets/proyectos con `/v1/registry/asset`.
3. Clasificar cada item en `calificado`, `entregado` o `pendiente`.
4. Filtrar solamente `pendiente`.
5. Ordenar prioridad:
   - Primero items con fecha limite vencida (si existe `due_date`/`deadline`).
   - Luego items con fecha limite mas cercana.
   - Finalmente items sin fecha, ordenados por fecha de creacion ascendente.
6. Entregar salida accionable.

## Reglas de clasificacion
Aplicar en este orden:
1. `calificado`:
   - Si hay `grade`, `score`, `reviewed_at` o estado final de revision.
2. `entregado`:
   - Si hay `delivered_at`, `delivery_url`, `submission` no vacio o estado equivalente a entregado.
3. `pendiente`:
   - Si no cumple las condiciones anteriores.

## Reglas de salida
- Si hay pendientes:
  - Tabla Markdown con columnas:
    - `proyecto`
    - `estado` (siempre `pendiente`)
    - `siguiente accion`
    - `fecha limite` (si existe)
- Si no hay pendientes:
  - Responder: `No tienes trabajo pendiente en este momento.`

## Heuristica para "siguiente accion"
- Si existe URL de instrucciones: `Abrir instrucciones y completar entregable`.
- Si hay checkpoint parcial: `Completar checkpoints restantes y entregar`.
- Si no hay pistas: `Abrir proyecto y avanzar al siguiente requerimiento`.

## Manejo de errores
- `401` en `/v1/auth/user/me`: `Token invalido o inactivo`.
- `404` o esquema inesperado en `/v1/registry/asset`: `No se pudo leer el inventario de proyectos`.
- Respuesta vacia: `No hay datos de proyectos para esta cuenta/cohorte`.
