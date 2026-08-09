# Planificación del Proyecto: Conecta tu Agente (Telegram, Google Docs y Calendario)

**Fecha:** Sábado 25 de julio de 2026  
**Estado:** Borrador inicial

---

## 1. Objetivos

### Objetivo general
Integrar el agente OpenClaw con Google Docs y Google Calendar a través de Telegram, permitiendo la creación y gestión de documentos y eventos mediante comandos conversacionales.

### Objetivos específicos
1. **Autenticación OAuth**: Obtener y gestionar un token de acceso para las APIs de Google (Docs, Calendar, Sheets) mediante OAuth 2.0.
2. **Creación de documentos**: Que el agente pueda crear y redactar documentos en Google Docs desde un comando en Telegram.
3. **Gestión de calendario**: Que el agente pueda crear eventos en Google Calendar y consultar la agenda.
4. **Experiencia unificada en Telegram**: Que todo fluya desde una conversación en Telegram sin cambiar de herramienta.

---

## 2. Recursos

### Humanos
- **Mari** — Product Owner / tester principal
- Agente OpenClaw — ejecutor técnico

### Técnicos
- **Servidor**: VPS con OpenClaw 2026.7.1 (Linux, Node.js v24.18.0)
- **Credenciales**: Google OAuth 2.0 Client ID ya registrado (`client_id` en `/root/.openclaw/credentials/google.json`) — requiere autorizar scopes de Docs y Calendar
- **Librerías necesarias**:
  - `google-api-python-client`
  - `google-auth-oauthlib`
  - `google-auth-httplib2`
- **Canal de entrada**: Telegram (ya operativo)

### Herramientas
- OpenClaw Gateway
- Google Cloud Console
- Python 3 (en el servidor)

---

## 3. Alcance

### Incluye
- Autenticación OAuth con scopes para Docs (`https://www.googleapis.com/auth/documents`) y Calendar (`https://www.googleapis.com/auth/calendar.events`)
- Skills de OpenClaw personalizados para crear documentos y eventos
- Comandos naturales desde Telegram

### No incluye (fase inicial)
- Edición / borrado de documentos existentes
- Sincronización bidireccional
- Google Sheets
- Múltiples cuentas de Google

---

## 4. Hitos / Cronograma

| # | Hito | Fecha estimada |
|---|------|----------------|
| 1 | Autorizar OAuth y obtener token de acceso | Sábado 25 jul |
| 2 | Instalar librerías Python en el servidor | Sábado 25 jul |
| 3 | Probar creación de documento Google Docs | Sábado 25 jul |
| 4 | Probar creación de evento en Calendar | Sábado 25 jul |
| 5 | Integrar todo en un skill de OpenClaw | Sábado 25 jul |
| 6 | Pruebas finales desde Telegram | Sábado 25 jul |

---

## 5. Riesgos y mitigaciones

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| Token OAuth expire y requiera re-autorización | Alto | Implementar refresh automático |
| Rate limits de APIs de Google | Medio | Cachear respuestas, espaciar peticiones |
| Scopes insuficientes en el Client ID actual | Alto | Verificar y actualizar en Google Cloud Console |

---

## 6. Próximos pasos

1. ✅ Tener esta planificación lista para revisión
2. Autorizar OAuth desde el navegador (abrir URL de autorización y pegar el código)
3. Instalar dependencias Python
4. Probar creación de documento de prueba