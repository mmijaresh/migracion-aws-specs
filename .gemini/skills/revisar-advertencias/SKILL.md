---
name: revisar-advertencias
description: Activar cuando el usuario solicite revisar, auditar, extraer o listar las definiciones pendientes, catálogos faltantes, inconsistencias o campos por definir (⚠️ [FALTA AGREGAR / POR DEFINIR]) en los borradores de historias de usuario.
---

# Habilidad: Auditoría Automatizada de Definiciones Pendientes (Docs-as-Code)

Esta habilidad automatiza la detección, clasificación y registro correlativo de todas las **definiciones pendientes, catálogos faltantes, contradicciones y requerimientos por precisar** en los insumos y borradores de `04_borradores/`, generando o actualizando el inventario oficial en `06_docs/ELEMENTOS_PENDIENTES_POR_DEFINICION.md`.

---

## 🧭 Cuándo Ejecutar Esta Habilidad

1. **Invocación Explícita:** Cuando el usuario ejecute `/revisar-advertencias` o pida *"revisar las definiciones pendientes"*, *"auditar qué falta definir"*, *"extraer campos pendientes"*.
2. **Creación / Ingesta de Borrador:** Automáticamente después de que se ingesta, actualiza o migra un nuevo archivo en `04_borradores/<codigo>/<codigo>-input.md`.
3. **Control de Calidad previo a Generación:** Antes de generar una Historia de Usuario oficial en `05_historias/` para identificar bloqueantes que requieran confirmación del Product Owner o analistas funcionales.

---

## ⚙️ Procedimiento de Ejecución

### 1. Ejecución del Motor de Auditoría
El agente ejecuta el script de parsing y categorización:
```bash
python scripts/auditar_advertencias.py
```

### 2. Clasificación y Correlativos de Definiciones
El script analiza cada archivo de borrador y asigna un identificador correlativo único segmentado por Bounded Context:
* `DEF-SIT-XXX`: Dominio Sites Inventory / Plan de Obras
* `DEF-FIJ-XXX`: Dominio Red Fija (Plan Obra 2.0)
* `DEF-USR-XXX`: Dominio Administración de Usuarios / RBAC
* `DEF-MAS-XXX`: Dominio Más Despliegue (Plan Obra 2.1)
* `DEF-PAN-XXX`: Dominio PangeaCo
* `DEF-TCK-XXX`: Dominio Ticketera y Averías

### 3. Persistencia en `06_docs/ELEMENTOS_PENDIENTES_POR_DEFINICION.md`
El resultado se persiste estructurado con enlaces relativos portables (`../04_borradores/...`), conteniendo:
1. **Resumen Ejecutivo:** Métricas de definiciones pendientes totales, distribución por Bounded Context y por tipología de gap.
2. **Tablas de Gestión por Dominio:** Con código correlativo (`DEF-[DOM]-XXX`), historia, elemento/campo, tipo de faltante, detalle de lo que falta definir, enlace relativo y estado (`🔴 Por Definir`).
3. **Flujo de Mantenimiento:** Protocolo para solventar y retirar advertencias conforme el analista funcional complete los insumos.

### 4. Notificación al Usuario
Presentar al usuario un resumen conciso con:
- Total de definiciones pendientes por dominio.
- Enlace al reporte oficial [`06_docs/ELEMENTOS_PENDIENTES_POR_DEFINICION.md`](06_docs/ELEMENTOS_PENDIENTES_POR_DEFINICION.md).
