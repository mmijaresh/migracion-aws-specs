---
title: "📑 Lineamiento de Logging para Observabilidad"
module: "CoE Observabilidad"
source_html: "05.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Observabilidad'?](02_Observabilidad.md)
- [Visión y Mision](03_Visi%C3%B3n%20y%20Mision.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/coe-observability/overview/roadmap/)

---

# 📑 Lineamiento de Logging para Observabilidad[](05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md)

## 🎯 Objetivo[](05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md)

Definir una estructura estandarizada de logs para garantizar **trazabilidad, seguimiento y análisis efectivo** en todos los servicios y aplicaciones de la organización.  

---

## 🔹 1. Principios generales[](05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md)

- Los logs deben estar en **formato estructurado JSON**.  
- Todo evento debe registrar al menos los campos **obligatorios**.  
- Debe garantizarse la **trazabilidad end-to-end** usando `traceId` y `spanId`.  
- Nunca registrar información sensible (contraseñas, tarjetas, documentos, PII en claro).  
- Logs de error deben incluir siempre un **código de error estandarizado**.  
- La retención, rotación y almacenamiento deben cumplir con las normas de seguridad y compliance de la organización.  

---

## 🔹 2. Estructura de campos[](05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md)

### 🟢 Campos obligatorios (mínimo requerido en todos los logs)[](05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md)

| Campo | Descripción |
| --- | --- |
| `timestamp` | Momento exacto en UTC (ISO8601 con milisegundos). |
| `level` | Severidad del log (`DEBUG`, `INFO`, `WARN`, `ERROR`), considerar que el mode DEBUG solo se debe usarse en el entorno DEV |
| `service` | Nombre del servicio o microservicio que genera el log. |
| `version` | Versión del servicio (semver recomendado). |
| `environment` | Entorno (`dev`, `qa`, `cert`, `prod`). |
| `traceId` | ID único para trazar la transacción completa. |
| `spanId` | ID del span actual dentro de la transacción. |
| `message` | Descripción clara y humana del evento. |
| `category` | Clasificación: `security`, `business`, `system`, `performance`, `audit`. |
| `statusCode` | Código de respuesta HTTP (cuando aplica). |

---

### 🟡 Campos recomendados[](05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md)

| Campo | Descripción |
| --- | --- |
| `correlationId` | ID para agrupar eventos lógicamente relacionados. |
| `requestId` | ID único de cada request HTTP/API. |
| `userId` | Identificador ofuscado/hasheado del usuario. |
| `userRole` | Rol del usuario (ej: `admin`, `customer`). |
| `clientId` | Cliente o aplicación origen (`web`, `mobile`, `api`). |
| `source` | Tipo de origen: `api`, `scheduler`, `queue`, `event`, `manual`. |
| `hostname` | Hostname del servidor. |
| `instanceId` | ID de pod/contenedor/instancia. |
| `region`, `zone` | Región y zona de despliegue en cloud. |
| `duration` | Tiempo de ejecución en milisegundos. |
| `responseSize` | Tamaño de la respuesta en bytes. |

---

### 🔵 Campos opcionales[](05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md)

| Campo | Descripción |
| --- | --- |
| `sessionId` | ID de sesión de usuario. |
| `caller` | Información del servicio/método origen. |
| `memoryUsage` | Memoria usada (MB). |
| `cpuUsage` | Uso de CPU (0.0 – 1.0). |
| `dbConnections` | Conexiones activas a DB. |
| `entityId` | ID de entidad de negocio afectada. |
| `entityType` | Tipo de entidad (`user`, `order`, `product`). |
| `tenant` | Tenant en entornos multi-tenant. |
| `workflow` | Flujo de negocio (ej: `checkout-flow`). |
| `tags` | Etiquetas personalizadas para filtrado. |

---

### 🔴 Sección de errores[](05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md)

```
```

```
```

| 1 2 3 4 5 6 7 8 | "error": {   "code": "AUTH_FAILED",             // Código estándar   "type": "AuthenticationException", // Clase/tipo de error   "message": "Invalid credentials",  // Mensaje específico   "stack": "Trace truncada a 2KB",   // Stacktrace (máx. 2KB)   "cause": "Expired JWT token",      // Causa raíz   "recovery": "Token refresh required" // Acción sugerida } |
| --- | --- |

### 👉 Ejemplo completo de log[](05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md)

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 | {   "timestamp": "2025-09-09T15:32:45.123Z",   "level": "ERROR",   "service": "user-service",   "version": "1.2.3",   "environment": "prod",   "traceId": "550e8400-e29b-41d4-a716-446655440000",   "spanId": "6e0c63257de34c92",   "message": "Fallo en autenticación de usuario",   "category": "security",   "statusCode": 401,   "requestId": "req-456789",   "userId": "masked-user-123",   "clientId": "mobile-app-v2",   "source": "api",   "hostname": "web-server-01",   "instanceId": "pod-abc123",   "duration": 120,   "error": {     "code": "AUTH_FAILED",     "type": "AuthenticationException",     "message": "Invalid credentials",     "stack": "Trace truncada a 2KB",     "cause": "Expired JWT token",     "recovery": "Token refresh required"   },   "business": {     "operation": "user-login",     "entityType": "user",     "workflow": "login-flow"   },   "metadata": {     "httpMethod": "POST",     "endpoint": "/api/v1/auth/login",     "userAgent": "Mozilla/5.0...",     "tags": ["security", "authentication"]   } } |
| --- | --- |

---

## 🔹 3. Buenas Prácticas en la Generación de Logs:[](05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md)

- Estandarización: Utilizar formatos como JSON para facilitar la indexación y análisis en herramientas de monitoreo.
- Trazabilidad Completa: Incluir `traceId` y `spanId` para correlacionar logs con trazas distribuidas.
- Clasificación de Niveles: Definir niveles claros (INFO, WARN, ERROR) para priorizar el análisis.
- Encriptación: Asegurar que los datos sensibles (e.g., `userId`) estén encriptados o anonimizados.
- Localización: Incluir la región y entorno (prod/dev) para facilitar el filtrado y diagnóstico.

---

## 🔹 4. New Relic como Herramienta Recomendada:[](05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md)

- Integración de logs con métricas y trazas para una observabilidad unificada.
- Capacidad de filtrar logs en tiempo real basándose en traceId y spanId para trazabilidad completa.
- Soporte para formatos estandarizados como JSON.
- Monitoreo de logs críticos, operativos y de debug en un único dashboard.
- Agregación de logs con capacidad de correlacionar con trazas y métricas.
- Alertas configurables basadas en patrones de logs anómalos.
- Paneles predefinidos para observación de logs críticos, operativos y debug.
- Soporte de estándares como JSON para facilitar la búsqueda e indexación.

---

## 🔹 5. Dashboards Recomendados:[](05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md)

- Logs Críticos: Transacciones financieras y configuraciones críticas.
- Logs Operativos: Métricas de rendimiento y eventos del sistema.
- Logs de Debug: Resolución de problemas y errores menores.

---

## 🔹 6. Recomendaciones Adicionales:[](05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md)

- Implementar políticas de **retención por niveles**, separando logs críticos, operativos y de debug.
- Configurar alertas basadas en patrones de logs para detectar anomalías como accesos no autorizados.
- Realizar auditorías periódicas de los logs para asegurar el cumplimiento de normas y estándares.
- Establecer una estrategia de rotación de logs para evitar saturación de almacenamiento.
- Habilitar un sistema de respaldo para logs críticos, con encriptación de extremo a extremo.

---

## 🔹 7. Políticas de Retención:[](05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md)

### 🔴 7.1 Logs Críticos[](05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md)

Retención: 1 año
Incluye: Transacciones financieras, cambios en configuraciones críticas, accesos privilegiados.

### 🟢 7.2 Logs Operativos:[](05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md)

Retención: 90 días
Incluye: Métricas de rendimiento, eventos de sistema, monitoreo de servicios.

### 🟡 7.3 Logs de Debug:[](05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md)

Retención: 15 días
Incluye: Información detallada para resolución de problemas, errores menores.

---
