---
id: HU-FIJ-067
title: "Extractor Consolidado de Reportes Operativos, Exportación Masiva y Métricas de Obra"
epic: "HL-133 / Red Fija - Despliegue Fija"
domain: fija
bounded_context: extractor_reportes
parent_flow: FL-FIJ-RT-EXTRACTOR_CONSOLA_GENERAL_REPORTES
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `fija` (Red Fija / Extractor de Reportes)  
> **Fecha de Traspaso:** 2026-09-28  
> **Flujo Padre Vinculado:** `FL-FIJ-RT-EXTRACTOR_CONSOLA_GENERAL_REPORTES` (`extractor-consola_general_reportes.md`)  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información especificada en el flujo oficial y respaldada por código legacy.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Parámetros operacionales o condiciones sujetas a confirmación del analista.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-067`  
- **Título de la Historia:** Extractor Consolidado de Reportes Operativos, Exportación Masiva y Métricas de Obra  
- **Sistema Origen (Legacy):** Plan Obra 2.0 (CodeIgniter / AS-IS)  
- **Módulo Funcional:** Extractor de Reportes / Consola General Reportes  
- **Rol de Usuario (Como):** Gestor de Obra / Jefe de Obra EECC / Validador PQT / Auditor  
- **Acción / Necesidad (Quiero):** Generar, filtrar y exportar reportes consolidados operacionales en la ruta `/extractorconsolageneralreportes`.  
- **Valor / Beneficio (Para):** Proporcionar visibilidad ejecutiva y operativa de las obras de Red Fija, facilitando la auditoría de avances, quiebres y tiempos de atención.

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Permite extraer y consultar métricas generales de obras vinculadas a la ruta `/extractorconsolageneralreportes` con permiso RBAC `ID: 100`.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario ingresa desde la consola principal de reportes o menú de navegación de Red Fija.
- **Paso posterior en la operación (✅ Entregado):**  
  Se generan archivos descargables (.xlsx / .csv) o visualización consolidada para toma de decisiones.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Rango de Fechas** | Date Range Picker | **Sí** | Filtro por periodo de creación/modificación de obra. | ✅ Dato entregado. |
| **Filtro Zonal / EECC** | Select Dropdown | No | Permite filtrar por zona geográfica y contratista responsable. | ✅ Dato entregado. |
| **Tabla DataTable** | Grilla de Resultados | **Sí** | Muestra datos consolidados con ordenamiento y paginación. | ✅ Dato entregado. |
| **Botón Exportar Excel** | Botón Secundario | No | Descarga masiva del reporte en formato estructurado Excel. | ✅ Dato entregado. |
| **Botón Consultar** | Botón Primario | **Sí** | Invoca el controlador backend en `cf_fija/C_orquestador.php`, validando permiso `100`. | ✅ Dato entregado. |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-001`** | **Autenticación y Sesión JWT** | Requiere token activo y validez de sesión de usuario. | ✅ Validado. |
| **`RN-GLO-002`** | **Permisos RBAC por Permiso DB** | Acceso restringido al permiso DB `100` en `constants.php`. | ✅ Validado. |
| **`RN-FIJ-001`** | **Estructura Itemplan Fija** | Código de obra debe cumplir formato estándar de 13 dígitos. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-SUC-001`  
  *Texto oficial:* *"El reporte ha sido generado correctamente."*
- **Mensaje de Confirmación (Modal):** `MSG-CNF-001`  
  *Texto oficial:* *"¿Desea iniciar la descarga masiva de datos para el periodo seleccionado?"*

---

## Apéndice Técnico: Detalle Empírico del Sistema Legacy (AS-IS)

> **Propósito de Conservación:** Preservar la lógica transaccional extraída del controlador `cf_fija/C_orquestador.php`, vista `vf_fija/v_vista.php` y modelo `mf_fija/m_modelo.php`.

- **Ruta Backend:** `/extractorconsolageneralreportes`  
- **Controlador Legacy:** `cf_fija/C_orquestador.php`  
- **Vista Frontend:** `vf_fija/v_vista.php`  
- **Modelo SQL:** `mf_fija/m_modelo.php`  
- **ID Permiso DB:** `100`  

```gherkin
@STORY-HU-FIJ-067 @DOMAIN-fija
Característica: Extractor Consolidado de Reportes Operativos, Exportación Masiva y Métricas de Obra
  Como Gestor de Obra / Auditor
  Quiero acceder a la ruta /extractorconsolageneralreportes
  Para consultar y exportar reportes consolidados de Red Fija

  @Escenario-01-Exitoso
  Escenario: Generación exitosa de reporte en /extractorconsolageneralreportes con permiso DB 100
    Dado que el usuario tiene sesión activa con permiso DB 100
    Cuando navega a la ruta "/extractorconsolageneralreportes"
    Y aplica los filtros de periodo deseados
    Entonces el sistema procesa la consulta en "cf_fija/C_orquestador.php"
    Y presenta la grilla de resultados con opción de exportación Excel
```
