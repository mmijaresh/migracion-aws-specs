---
id: HU-FIJ-038
title: "Módulo de Carga Masiva y Procesamiento de Archivos por Robot RPA V2"
epic: "HL-133 / Red Fija - Despliegue Fija"
domain: fija
bounded_context: fija
parent_flow: FL-FIJ-RT-GETCARGAARCHIVOROBOT
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
applicable_business_rules:
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-GLO-001
  - RN-GLO-002
status: Draft
priority: Critical
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `fija` (Red Fija / Despliegue Fija)  
> **Fecha de Traspaso:** 2026-09-28  
> **Flujo Padre Vinculado:** `FL-FIJ-RT-GETCARGAARCHIVOROBOT` (`cotizacion-carga_archivo_robot.md`)  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información especificada en el flujo oficial y respaldada por código legacy.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Parámetros operacionales o condiciones sujetas a confirmación del analista.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-038`  
- **Título de la Historia:** Módulo de Carga Masiva y Procesamiento de Archivos por Robot RPA V2  
- **Sistema Origen (Legacy):** Plan Obra 2.0 (CodeIgniter / AS-IS)  
- **Módulo Funcional:** Cotizaciones y OC / Carga Archivo Robot RPA V2  
- **Rol de Usuario (Como):** Operador RPA / Administrador / Robot RPA  
- **Acción / Necesidad (Quiero):** Gestionar el proceso de carga masiva de excel/csv de cotizaciones, ingesta asíncrona, validación de estructura y quiebres robot a través de la ruta `/getCargaArchivoRobot`.  
- **Valor / Beneficio (Para):** Garantizar la precisión técnico-económica de la cotización, la trazabilidad de estados en el ciclo de vida del Itemplan y el control presupuestal de Red Fija.

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Permite operar la función de `Módulo de Carga Masiva y Procesamiento de Archivos por Robot RPA V2` vinculada a la ruta `/getCargaArchivoRobot` con control RBAC por permiso `ID: 291`.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario accede a la consola previa (Bandeja principal o consulta de obras) y selecciona la opción de cotización correspondiente.
- **Paso posterior en la operación (✅ Entregado):**  
  Al registrar o validar el dictamen, la orden evoluciona de estado en la máquina de estados de Red Fija y notifica al orquestador backend.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Buscador Itemplan** | Input Text | **Sí** | Permite filtrar y localizar la obra / cotización por código único. | ✅ Dato entregado. |
| **Filtro Estado** | Select Dropdown | No | Muestra los estados vigentes del circuito de cotización. | ✅ Dato entregado. |
| **Tabla DataTable** | Grilla de Resultados | **Sí** | Muestra registros ordenados con paginación, sorting y acciones por fila. | ✅ Dato entregado. |
| **Sustento Adjunto** | Uploader Archivos | **Sí** | Carga de evidencias en PDF/ZIP/XLS para respaldar el dictamen de cotización. | ⚠️ Límite máximo estándar: 40 MB. |
| **Botón Procesar/Guardar** | Botón Primario | **Sí** | Ejecuta la acción backend en `cf_cotizacion/C_carga_archivo_robot.php`, validando permisos DB `291`. | ✅ Dato entregado. |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-001`** | **Autenticación y Sesión JWT** | Requiere token activo y validez de sesión de usuario. | ✅ Validado. |
| **`RN-GLO-002`** | **Permisos RBAC por Permiso DB** | Acceso restringido al permiso DB `291` en `constants.php`. | ✅ Validado. |
| **`RN-FIJ-001`** | **Estructura Itemplan Fija** | Código de obra debe cumplir formato estándar de 13 dígitos. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-SUC-001`  
  *Texto oficial:* *"La operación de cotización se ha procesado correctamente para la obra {itemplan}."*
- **Mensaje de Confirmación (Modal):** `MSG-CNF-001`  
  *Texto oficial:* *"¿Está seguro de enviar/validar esta cotización? Esta acción actualizará el estado operacional."*

---

## Apéndice Técnico: Detalle Empírico del Sistema Legacy (AS-IS)

> **Propósito de Conservación:** Preservar la lógica transaccional extraída del controlador `cf_cotizacion/C_carga_archivo_robot.php`, vista `vf_cotizacion/v_carga_archivo_robot.php` y modelo `mf_cotizacion/m_carga_archivo_robot.php`.

- **Ruta Backend:** `/getCargaArchivoRobot`  
- **Controlador Legacy:** `cf_cotizacion/C_carga_archivo_robot.php`  
- **Vista Frontend:** `vf_cotizacion/v_carga_archivo_robot.php`  
- **Modelo SQL:** `mf_cotizacion/m_carga_archivo_robot.php`  
- **ID Permiso DB:** `291`  

```gherkin
@STORY-HU-FIJ-038 @DOMAIN-fija
Característica: Módulo de Carga Masiva y Procesamiento de Archivos por Robot RPA V2
  Como Operador RPA / Administrador / Robot RPA
  Quiero acceder a la ruta /getCargaArchivoRobot
  Para ejecutar Carga Masiva de Excel/CSV de Cotizaciones, Ingesta Asíncrona, Validación de Estructura y Quiebres Robot

  @Escenario-01-Exitoso
  Escenario: Operación exitosa en /getCargaArchivoRobot con permiso DB 291
    Dado que el usuario tiene sesión activa con permiso DB 291
    Cuando navega a la ruta "/getCargaArchivoRobot"
    Y completa los campos requeridos para la cotización
    Entonces el sistema procesa la transacción en "cf_cotizacion/C_carga_archivo_robot.php"
    Y retorna respuesta exitosa con mensaje "MSG-SUC-001"
```
