---
id: HU-FIJ-025
title: Mantenimiento y Gobernanza de Porcentaje de Tolerancia de OC / Mano de Obra
epic: PO-001
domain: fija
parent_flow: "FL-FIJ-RT-MANTENIMIENTO_MOTIVOS_QUIEBRE_ROBOT"
bounded_context: Mantenimiento Presupuestal y Control de Variación de OC
shared_dependencies:
  - HU-USR-001
  - HU-FIJ-001
prerequisites:
  - HU-USR-001
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-048
status: Draft
priority: Alta
---

# Borrador de Historia de Usuario: Mantenimiento y Gobernanza de Porcentaje de Tolerancia de OC / Mano de Obra

---

## Sección 1: Identificación y Propósito de Negocio

* **Como:** Analista de Finanzas / Gestor Presupuestal de Red Fija / Administrador del Sistema.
* **Quiero:** Disponer de la consola de configuración para la parametrización del porcentaje de tolerancia y variación de costos de Mano de Obra (MO) en Órdenes de Compra.
* **Para:** Definir el umbral porcentual máximo permitido de variación de costo respecto al valor adjudicado, garantizando que cualquier solicitud que supere el límite parametrizado se desvíe automáticamente al circuito de quiebre presupuestal para aprobación expresa de Finanzas / GETEC.
* **Sistema Origen / Contexto Target:** HubLean Red Fija / Mantenimiento Presupuestal Porcentaje MO (Migración AWS Cloud Target: Angular 18+ / Spring Boot 3).
* **Módulo Funcional:** Mantenimiento y Gobernanza Presupuestal.

---

## Sección 2: Contexto Operativo y Flujo del Proceso

* **Pasos Previos:**
  1. Autenticación exitosa en la plataforma con perfil autorizado y verificación del permiso RBAC correspondiente.
  2. Navegación a la consola de Mantenimiento Porcentaje MO.
* **Flujo Operativo Asociado:** `FLUJO-FIJ-PORCENTAJE-OC` en `02_contexto/flujos/fija/mantenimiento_porcentaje_oc.md`.
* **Pasos Posteriores:**
  1. Aplicación automática del umbral de tolerancia durante el procesamiento de solicitudes de OC/MO.
  2. Desvío inmediato a quiebre presupuestal para solicitudes con exceso de variación.

---

## Sección 3: Comportamiento de Pantalla y Matriz de Controles UI

### 3.1 Formulario de Configuración de Porcentaje de Tolerancia MO

#### Matriz de Controles:
| Nombre del Control | Tipo de Control UI | Obligatoriedad | Comportamiento y Opciones | Estado Auditoría |
| :--- | :--- | :--- | :--- | :--- |
| `Porcentaje de Tolerancia MO` | Campo Numérico Decimal | Obligatorio | Valor numérico positivo con hasta dos decimales (rango `0.00%` a `100.00%`). Define el margen de variación porcentual permitido. | ✅ [Dato Entregado] |
| `Estado del Parámetro` | Selector Desplegable / Radio | Obligatorio | Opciones seleccionables: `ACTIVO` (1) / `INACTIVO` (0). | ✅ [Dato Entregado] |
| `Botón Guardar Configuración` | Botón Acción | N/A | Valida el rango numérico y persiste la parametrización con registro de usuario y fecha de modificación. | ✅ [Dato Entregado] |

---

## Sección 4: Reglas de Negocio Aplicables

* **`RN-GLO-001`**: Control de Acceso basado en Roles (RBAC) y Seguridad JWT.
* **`RN-GLO-002`**: Auditoría Integrada y Trazabilidad Transaccional de Modificaciones.
* **`RN-FIJ-001`**: Definición Inmutable del Dominio Red Fija (Obra $\equiv$ Itemplan).
* **`RN-FIJ-048`**: Parametrización del Porcentaje de Tolerancia y Umbral de Variación de OC / Mano de Obra.

---

## Sección 5: Mensajería del Sistema

| Código Mensaje | Tipo | Texto del Mensaje | Trigger / Condición de Disparo |
| :--- | :--- | :--- | :--- |
| `MSG-SUC-001` | Éxito | "El porcentaje de tolerancia de mano de obra se actualizó correctamente." | Guardado exitoso de la configuración. |
| `MSG-ERR-001` | Error | "Debe ingresar un porcentaje numérico válido entre 0.00 y 100.00." | Intento de guardar un valor fuera de rango. |
| `MSG-ERR-002` | Error | "No cuenta con los permisos suficientes para modificar el parámetro presupuestal." | Error de autorización por perfil. |

---

## Sección 6: Referencias de Dominio y Auditoría de Brechas

* **Referencias de Dominio:**
  - Matriz de Dominio SSOT: `02_contexto/matrices/matriz_fija.csv` (Fila `HU-FIJ-025`).
  - Diagrama de Proceso: `02_contexto/flujos/fija/mantenimiento_porcentaje_oc.md`.
  - Documento RAG: `knowledge_base` / ID `mantenimiento_porcentaje_oc`.
* **Auditoría de Brechas e Insumos:**
  - `✅ [Dato Entregado]`: Campo numérico de Porcentaje de Tolerancia MO.
  - `✅ [Dato Entregado]`: Control de permisos RBAC para modificación de parámetros.
  - `⚠️ [FALTA AGREGAR / POR DEFINIR]`: Definición de si se requiere aprobación de doble factor (2FA) para modificar el umbral presupuestal.

---

## Sección 7: Criterios de Aceptación Funcionales BDD (Gherkin)

```gherkin
# language: es
Característica: Mantenimiento y Gobernanza de Porcentaje de Tolerancia de OC / Mano de Obra

  @smoke @happy_path
  Escenario: Actualización exitosa del porcentaje de tolerancia MO a 5.00%
    Dado que el analista de finanzas ha iniciado sesión con permisos autorizados
    Y se encuentra en la consola de Mantenimiento Porcentaje MO
    Cuando modifica el campo "Porcentaje de Tolerancia MO" ingresando "5.00"
    Y presiona "Guardar Configuración"
    Entonces el sistema valida y actualiza el parámetro en la base de datos
    Y muestra el mensaje de confirmación "MSG-SUC-001"
    Y el nuevo porcentaje se aplica a las solicitudes de OC en tiempo real

  @negative @validation
  Escenario: Intentar ingresar un porcentaje de tolerancia fuera del rango permitido
    Dado que el analista se encuentra en la consola de Mantenimiento Porcentaje MO
    Cuando ingresa un valor de "150.00" en el campo de porcentaje
    Y presiona "Guardar Configuración"
    Entonces el sistema bloquea el guardado
    Y muestra el mensaje de error "MSG-ERR-001"
```
