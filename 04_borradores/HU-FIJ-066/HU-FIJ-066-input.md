---
id: HU-FIJ-066
title: "Consola Central y Orquestación Operativa de Crecimiento Vertical"
epic: "HL-133 / Red Fija - Despliegue Fija"
domain: fija
bounded_context: crecimiento_vertical
parent_flow: FL-FIJ-RT-CRECIMIENTO_VERTICAL
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
applicable_business_rules:
  - RN-FIJ-001
  - RN-FIJ-010
  - RN-FIJ-016
  - RN-FIJ-020
  - RN-GLO-001
  - RN-GLO-002
status: Draft
priority: Critical
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `fija` (Red Fija / Crecimiento Vertical)  
> **Fecha de Traspaso:** 2026-09-28  
> **Flujo Padre Vinculado:** `FL-FIJ-RT-CRECIMIENTO_VERTICAL` (`crecimiento_vertical.md`)  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información especificada en el flujo oficial y respaldada por código legacy.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Parámetros operacionales o condiciones sujetas a confirmación del analista.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-066`  
- **Título de la Historia:** Consola Central y Orquestación Operativa de Crecimiento Vertical  
- **Sistema Origen (Legacy):** Plan Obra 2.0 (CodeIgniter / AS-IS)  
- **Módulo Funcional:** Crecimiento Vertical / Gestión Obras Crecimiento Vertical  
- **Rol de Usuario (Como):** Administrador Crecimiento Vertical / Gestor Obra  
- **Acción / Necesidad (Quiero):** Gestionar la función de bandeja central, navegación principal y orquestador general de edificios en la ruta `/crecimientovertical`.  
- **Valor / Beneficio (Para):** Garantizar la continuidad operacional del despliegue de fibra óptica en edificios y la correcta gestión de catastro vertical.

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Permite operar la función de `Consola Central y Orquestación Operativa de Crecimiento Vertical` vinculada a la ruta `/crecimientovertical` con permiso RBAC `ID: 100`.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario ingresa desde la bandeja principal de Crecimiento Vertical o consulta de obras.
- **Paso posterior en la operación (✅ Entregado):**  
  Al guardar o procesar, se actualiza el estado de la obra/edificio en la base de datos y se notifica al orquestador backend.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Buscador Edificio / Itemplan** | Input Text | **Sí** | Permite filtrar por código único de edificio o Itemplan. | ✅ Dato entregado. |
| **Filtro Zonal / EECC** | Select Dropdown | No | Muestra divisiones territoriales y contratistas autorizados. | ✅ Dato entregado. |
| **Tabla DataTable** | Grilla de Resultados | **Sí** | Muestra registros ordenados con paginación, sorting y acciones. | ✅ Dato entregado. |
| **Formulario / Archivo Sustento** | Uploader / Form | **Sí** | Captura datos de expediente o carga masiva de coordenadas/sustentos. | ✅ Dato entregado. |
| **Botón Procesar/Guardar** | Botón Primario | **Sí** | Invoca el controlador backend en `cf_fija/C_orquestador.php`, validando permiso `100`. | ✅ Dato entregado. |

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
  *Texto oficial:* *"La operación se ha procesado correctamente para el edificio / obra {itemplan}."*
- **Mensaje de Confirmación (Modal):** `MSG-CNF-001`  
  *Texto oficial:* *"¿Está seguro de guardar los cambios para esta obra de Crecimiento Vertical?"*

---

## Apéndice Técnico: Detalle Empírico del Sistema Legacy (AS-IS)

> **Propósito de Conservación:** Preservar la lógica transaccional extraída del controlador `cf_fija/C_orquestador.php`, vista `vf_fija/v_vista.php` y modelo `mf_fija/m_modelo.php`.

- **Ruta Backend:** `/crecimientovertical`  
- **Controlador Legacy:** `cf_fija/C_orquestador.php`  
- **Vista Frontend:** `vf_fija/v_vista.php`  
- **Modelo SQL:** `mf_fija/m_modelo.php`  
- **ID Permiso DB:** `100`  

```gherkin
@STORY-HU-FIJ-066 @DOMAIN-fija
Característica: Consola Central y Orquestación Operativa de Crecimiento Vertical
  Como Administrador Crecimiento Vertical / Gestor Obra
  Quiero acceder a la ruta /crecimientovertical
  Para ejecutar Bandeja Central, Navegación Principal y Orquestador General de Edificios

  @Escenario-01-Exitoso
  Escenario: Operación exitosa en /crecimientovertical con permiso DB 100
    Dado que el usuario tiene sesión activa con permiso DB 100
    Cuando navega a la ruta "/crecimientovertical"
    Y completa la información requerida
    Entonces el sistema procesa la transacción en "cf_fija/C_orquestador.php"
    Y retorna respuesta exitosa con mensaje "MSG-SUC-001"
```
