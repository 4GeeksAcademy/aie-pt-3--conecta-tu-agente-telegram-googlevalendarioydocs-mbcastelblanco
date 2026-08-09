---
name: student-progress-summary
description: Calcula un resumen del progreso del curso usando proyectos/assets del estudiante en 4Geeks.
---
# Instrucciones

Esta skill estima el avance del curso en base al inventario de trabajo del estudiante (assets/proyectos) y devuelve metricas claras de progreso.

## Objetivo
- Mostrar progreso global con porcentaje.
- Mostrar conteos por estado: pendiente, entregado, calificado.
- Mantener autenticacion segura sin persistir token.

## Reglas de seguridad (obligatorias)
- Nunca pedir token por chat.
- Nunca guardar token en archivos (`.env`, markdown, scripts, logs).
- Leer token en memoria de sesion con prompt silencioso (`read -s`).
- Limpiar variable sensible al terminar (`unset STUDENT_TOKEN`).

## Fuente de datos
- Base URL: `https://breathecode.herokuapp.com`
- Identidad: `GET /v1/auth/user/me`
- Trabajo del estudiante: `GET /v1/registry/asset`
- Header: `Authorization: Token <STUDENT_TOKEN>`

## Flujo de ejecucion
1. Validar sesion (`/v1/auth/user/me`).
2. Obtener assets/proyectos (`/v1/registry/asset`).
3. Clasificar cada item en `pendiente`, `entregado`, `calificado`.
4. Calcular metricas.
5. Responder resumen en formato Markdown.
6. Limpiar token de memoria (`unset STUDENT_TOKEN`).

## Reglas de clasificacion
Aplicar en este orden:
1. `calificado`
   - Si hay `grade`, `score`, `reviewed_at` o estado final de revision.
2. `entregado`
   - Si hay `delivered_at`, `delivery_url`, `submission` no vacio o estado equivalente a entregado.
3. `pendiente`
   - Si no cumple los criterios anteriores.

## Metricas a calcular
- `total = pendientes + entregados + calificados`
- `completados = entregados + calificados`
- `porcentaje_completado = (completados / total) * 100`
- `porcentaje_calificado = (calificados / total) * 100`

Si `total = 0`, devolver porcentajes en `0.0` y mensaje: `No hay items de curso disponibles para calcular progreso.`

## Formato de salida
- Bloque de resumen:
  - `Progreso completado: XX.X%`
  - `Pendientes: N / total`
  - `Entregados: N / total`
  - `Calificados: N / total`
- Tabla de soporte:
  - `metrica | valor`

## Manejo de errores
- `401` en identidad: `Token invalido o inactivo`.
- `404` o esquema inesperado en assets: `No se pudo obtener el inventario de progreso`.
- Error de parseo JSON: `Respuesta de API no interpretable para esta skill`.
