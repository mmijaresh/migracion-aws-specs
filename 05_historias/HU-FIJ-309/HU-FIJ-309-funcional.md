---
id: "HU-FIJ-309"
title: "Especificación Funcional: Inspección de Ficha Técnica Ampliada en Modal DETALLE COTIZACIÓN (4 Secciones / 33 Campos con Datos Extra) en CONSULTA SISEGO"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETCONSULTACOTIZACIONIND"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-044"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-FIJ-017"
status: "Validado_Funcional"
priority: "Medium"
last_updated: "2026-12-22"
---

# HU-FIJ-309 — Especificación Funcional: Inspección de Ficha Técnica Ampliada en Modal DETALLE COTIZACIÓN (4 Secciones / 33 Campos con Datos Extra) en CONSULTA SISEGO

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Despliegue Fija → Cotización → `CONSULTA SISEGO` (`/getConsultaCotizacionInd`)  
> **Flujo Origen:** [`FL-FIJ-RT-GETCONSULTACOTIZACIONIND`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md)  
> **Épica Relacionada:** `HL-133` (Despliegue Fija — Cotización)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-309.md](HU-FIJ-309.md) | [HU-FIJ-309-tecnica.md](HU-FIJ-309-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP — 8 perfiles SSOT del módulo) o Empresa Colaboradora (EECC — `TERRITORIO_INGENIERIA_CONTRATAS`),
* **Quiero:** Abrir desde la columna `ACCIÓN` de `CONSULTA SISEGO` el modal de solo lectura titulado **`DETALLE COTIZACIÓN`** estructurado en **4 secciones exactas (33 campos)**: `CENTRAL OTRO OPERADOR` (2 campos), `DATOS SISEGO` (10 campos), `DATOS FORMULARIO COTIZACIÓN` (17 campos) y la sección diferencial **`Datos Extra`** (`Distancia Marcada`, `Usa vías metropolitanas`, `Enviado a la bandeja de la contrata`, `Detalles Tipo red de diseño`), con botón **`"Cerrar"`**,
* **Para:** Auditar de manera consolidada e inmutable todos los parámetros técnicos, de diseño y de trazabilidad adicional de cualquier cotización histórica de Sisego sin perder los filtros ni la paginación vigente de la bandeja.

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo y Alcance

A diferencia del modal `DETALLE COTIZACIÓN` de la *Bandeja Validación Cotización Sisegos* (`HU-FIJ-297`, organizado en 3 secciones / 29 campos), la consola histórica `CONSULTA SISEGO` incorpora una **4ª sección denominada `Datos Extra`** con 4 indicadores complementarios de pre-diseño y enrutamiento a contrata, completando **33 campos de estricta solo lectura**.

* **Dentro del Alcance:**
  * Activación del modal `mdlDetalleCotizacionAmpliado` desde `btnVerDetalleCotizacion` en cualquier fila consultada de `HU-FIJ-044`.
  * Presentación en solo lectura de los 33 campos agrupados en 4 secciones con desplazamiento vertical interno y tolerancia limpia a atributos vacíos (por ejemplo, en expedientes aún en `PDT COTIZACIÓN`).
  * Normalización ortográfica To-Be de etiquetas (`CÓDIGO ÚNICO` en lugar de `CÓDIGO UNICO`, `COMENTARIO` en lugar de `COMENTARIO.:`, tildes en `SUBTERRÁNEO`).
  * Control de acceso dual (TDP multizonal y EECC aislado a su propia contrata) y cierre limpio mediante `"Cerrar"`.
* **Fuera del Alcance:**
  * La consulta general de los 10 filtros y la grilla de 25 columnas (`HU-FIJ-044`).
  * El modal `LOG COTIZACIÓN` (`HU-FIJ-310`) y la descarga `.zip` / vista `OPTIMAL ROUTE` (`HU-FIJ-311`).

### 2.2 Matriz de Controles y 4 Secciones del Modal (`mdlDetalleCotizacionAmpliado` — 33 Campos)

| Identificador Control | Tipo de Control UI | ¿Obligatorio? | Sección / Evento | Campos Literales y Comportamiento |
| :--- | :--- | :---: | :--- | :--- |
| `btnVerDetalleCotizacion` | Botón de Fila (`ACCIÓN`) | Sí | Disparador de consulta (`onClick`) | Invoca la lectura del expediente por `CÓDIGO` (`CL-XXXXXX`) y abre `mdlDetalleCotizacionAmpliado`. |
| `mdlDetalleCotizacionAmpliado` | Ventana Modal Solo Lectura | Sí | Título **`DETALLE COTIZACIÓN`** | Contenedor con desplazamiento vertical interno y 4 paneles inmutables. |
| `pnlCentralOtroOperador` | Panel Seccional (1 de 4) | Sí | **`CENTRAL OTRO OPERADOR`** (2 campos) | `NODO OTRO OPERADOR?` (ej. `NO`), `NODO OTRO OPERADOR`. |
| `pnlDatosSisego` | Panel Seccional (2 de 4) | Sí | **`DATOS SISEGO`** (10 campos) | `OPERADOR`, `TIPO DISEÑO`, `TIPO ENLACE` (`TDP - CLIENTE`), `ACCESO CLIENTE` (`AEREO`), `TENDIDO EXTERNO` (`MIXTO`), `DURACIÓN`, `NOMBRE ESTUDIO` (`ESTUDIO FO PRINCIPAL`), `TIPO CLIENTE` (`EDIFICIO MONOCLIENTE`), `CLASIFICACIÓN` (`ESTUDIO ESPECIAL GRIS`), `NOMBRE EBC`. |
| `pnlDatosFormularioCotizacion` | Panel Seccional (3 de 4) | Sí | **`DATOS FORMULARIO COTIZACIÓN`** (17 campos) | `NODO PRINCIPAL` (`CANT-CANTA`), `NODO RESPALDO`, `FACILIDADES DE RED` (`CANT`), `CANT. CTO`, `NOMBRE ESTACIÓN / CÓDIGO ÚNICO` (`NO ENCONTRADO`), `TIPO ESTACIÓN` (`MDF`), `METRO TENDIDO AÉREO`, `METRO TENDIDO SUBTERRÁNEO`, `METRO CANALIZACIÓN`, `CANT. CÁMARAS NUEVAS`, `CANT. POSTES NUEVOS`, `CANT. POSTES APOYO`, `CANT. APERTURA CÁMARA`, `REQUIERE SEIA`, `REQUIERE APROB. MML MTC`, `REQUIERE APROB. INC.`, `COMENTARIO` (As-Is `COMENTARIO.:`). |
| `pnlDatosExtra` | Panel Seccional (4 de 4 — Diferencial) | Sí | **`Datos Extra`** (4 campos) | `Distancia Marcada`, `Usa vías metropolitanas`, `Enviado a la bandeja de la contrata`, `Detalles Tipo red de diseño`. |
| `btnCerrarDetalle` | Botón de Cierre | Sí | Rotulado **`"Cerrar"`** (`onClick`) | Cierra el modal preservando los 10 filtros y la paginación vigente de `HU-FIJ-044`. |
| `spnCargaDetalle` / `tstNotificacionAlerta` | Indicador y Alerta | No | Feedback de carga / error | Muestra carga mientras responde el servicio y alerta `MSG-FIJ-856` si falla la consulta. |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (Acceso Dual: 8 Perfiles TDP + 1 Perfil EECC)

Conforme al catálogo oficial de perfiles del dominio Red Fija para `CONSULTA SISEGO` (Permiso funcional `185`), los **9 perfiles autorizados** operan exclusivamente en solo lectura:

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Actor / Tipo | Scope JWT Target | Responsabilidad en Modal `DETALLE COTIZACIÓN` |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `131` | **`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Inspección transversal de los 33 campos (incluyendo `Datos Extra`) de cualquier cotización Sisego. |
| `111` | **`IMPLANTACION_SISEGOS_GESTOR`** | Implantación y Sisegos | Gestor TDP | `fija:consulta_sisego:read` | Auditoría técnica de estudios y parámetros de cotización hasta generación de `ITEMPLAN`. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Consulta territorial de metrados, nodos MDF y atributos de diseño. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Soporte operativo e inspección de parámetros remitidos desde Sisego Web y formulario EECC. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Revisión ejecutiva de especificaciones técnicas de solicitudes históricas. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Verificación técnica de facilidades de red, canalización y acometida. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo y Despliegue | Gestor TDP | `fija:consulta_sisego:read` | Soporte transversal de trazabilidad de cotizaciones. |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | Soporte TI (TDP) | `fija:admin:soporte` | Auditoría integral de datos históricos y soporte de plataforma. |
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Empresas Colaboradoras | **EECC** | `fija:eecc_consulta_sisego:read` | Inspección en solo lectura de los 33 campos **exclusivamente para códigos `CL` de su propia contrata** (`RN-FIJ-017`). |

### 3.2 Matriz de Segregación de Funciones (SoD)

* **Carácter Inmutable (Solo Lectura — `RN-GLO-001`):** Ninguno de los 9 perfiles puede editar campos dentro de `DETALLE COTIZACIÓN`; el modal es exclusivamente informativo.
* **Aislamiento por Contrata (`RN-FIJ-017`):** Los usuarios EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) reciben `MSG-FIJ-852` si intentan abrir o invocar el detalle de un código `CL` asignado a otra empresa colaboradora.

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre | Condición de Negocio | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Control RBAC e Inmutabilidad de 33 Campos | Exige sesión vigente (`MSG-FIJ-851`) y scope autorizado; presenta las 4 secciones (`CENTRAL OTRO OPERADOR`, `DATOS SISEGO`, `DATOS FORMULARIO COTIZACIÓN`, `Datos Extra`) estrictamente en solo lectura. | Seguridad / Integridad |
| `RN-FIJ-017` | Aislamiento ABAC por Empresa Colaboradora | Restringe a usuarios EECC la visualización únicamente a cotizaciones asignadas a su propia empresa colaboradora (`MSG-FIJ-852`). | Seguridad / ABAC |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Severidad | Texto Oficial en Pantalla | Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-851` | Seguridad | `"Su sesión ha caducado. Ingrese nuevamente para consultar cotizaciones."` | Sesión expirada al solicitar la apertura del modal. |
| `MSG-FIJ-852` | Seguridad | `"Acceso denegado: No cuenta con autorización para consultar esta cotización de Sisego."` | Perfil sin autorización o intento de EECC de consultar un código `CL` de otra contrata. |
| `MSG-FIJ-856` | Error Técnico | `"Ocurrió un error al procesar la consulta o descarga solicitada. Intente nuevamente."` | Fallo de lectura o comunicación al cargar los 33 campos del detalle. |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Solicitud de Detalle desde Grilla CONSULTA SISEGO"]
        A(["🟢 Inicio: Usuario pulsa btnVerDetalleCotizacion sobre un código CL"]) --> B{"¿Sesión activa y scope autorizado?"}
        B -- "No" --> C["🔴 Bloqueo de Acceso: MSG-FIJ-851 / MSG-FIJ-852"]
        B -- "Sí" --> D{"¿Usuario es EECC y el código CL pertenece a otra contrata?"}
        D -- "Sí" --> E["🔴 Bloqueo ABAC: MSG-FIJ-852"]
        D -- "No" --> F["Consultar ficha ampliada de 33 campos en 4 secciones"]
    end

    subgraph S2 ["2. Despliegue Solo Lectura y Cierre sin Pérdida de Estado"]
        F --> G{"¿Lectura exitosa?"}
        G -- "No" --> H["Mostrar alerta MSG-FIJ-856 manteniendo filtros activos"]
        G -- "Sí" --> I["Abrir modal DETALLE COTIZACIÓN: CENTRAL OTRO OPERADOR (2), DATOS SISEGO (10), DATOS FORMULARIO COTIZACIÓN (17) y Datos Extra (4)"]
        I --> J["Usuario inspecciona ficha con scroll vertical y pulsa Cerrar"]
        J --> K(["🔴 Fin: Retorno a grilla HU-FIJ-044 sin alterar filtros ni página"])
    end

    C --> L(["🔴 Fin: Acceso Denegado"])
    E --> L
    H --> K
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Estado Cargando:** Al accionar `btnVerDetalleCotizacion`, despliega `spnCargaDetalle` evitando aperturas múltiples simultáneas.
* **Estado Desplegado (4 Secciones):** Muestra cuatro paneles diferenciados en solo lectura con desplazamiento vertical limpio: `CENTRAL OTRO OPERADOR` (2 col.), `DATOS SISEGO` (3 col.), `DATOS FORMULARIO COTIZACIÓN` (2 col.) y `Datos Extra` (4 campos adicionales), tolerando valores vacíos cuando el Sisego aún no ha sido cotizado.
* **Estado Error:** Muestra notificación `MSG-FIJ-856` o `MSG-FIJ-852` sin limpiar la grilla ni los 10 filtros de `HU-FIJ-044`.
* **Estado Cierre:** Pulsar `"Cerrar"` (`btnCerrarDetalle`) descarta el diálogo retornando inmediatamente a la posición exacta de la tabla.

---

## 7. Escenarios Operativos de Referencia

1. **Auditoría Completa por Gestor TDP:** Un `TERRITORIO_INGENIERIA_SISEGOS_GESTOR` consulta `CL-484223`, abre `DETALLE COTIZACIÓN`, revisa `TIPO ENLACE`, `NODO PRINCIPAL`, los metrados cotizados y desplaza hacia abajo para verificar `Datos Extra` (`Distancia Marcada`, `Usa vías metropolitanas`, `Enviado a la bandeja de la contrata`, `Detalles Tipo red de diseño`), cerrando el modal con `"Cerrar"`.
2. **Inspección de Registro en `PDT COTIZACIÓN`:** El usuario abre un registro aún pendiente de cotización y verifica que las secciones de solicitud (`CENTRAL OTRO OPERADOR` y `DATOS SISEGO`) muestran sus datos mientras los campos del formulario aún no diligenciados aparecen vacíos limpiamente.
3. **Bloqueo Cruzado EECC:** Un operador de una contrata intenta abrir un código `CL` asignado a otra EECC y recibe el rechazo inmediato `MSG-FIJ-852`.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-309 @cotizacion @consulta_sisego
Característica: Inspección de Ficha Técnica Ampliada en Modal DETALLE COTIZACIÓN (4 Secciones / 33 Campos)
  Como Gestor TDP o Empresa Colaboradora (EECC) autorizada en CONSULTA SISEGO
  Quiero visualizar en solo lectura las 4 secciones de DETALLE COTIZACIÓN incluyendo Datos Extra
  Para auditar de forma consolidada todos los parámetros técnicos y de diseño del Sisego

  @smoke @happy_path
  Escenario: Visualización exitosa de las 4 secciones (33 campos con Datos Extra) en DETALLE COTIZACIÓN
    Dado que un Gestor TDP o usuario EECC visualiza el registro "CL-484223" en "CONSULTA SISEGO"
    Cuando pulsa "btnVerDetalleCotizacion" en la columna "ACCIÓN"
    Entonces se abre "mdlDetalleCotizacionAmpliado" en solo lectura con las 4 secciones ("CENTRAL OTRO OPERADOR", "DATOS SISEGO", "DATOS FORMULARIO COTIZACIÓN" y "Datos Extra")
    Y "Datos Extra" muestra "Distancia Marcada", "Usa vías metropolitanas", "Enviado a la bandeja de la contrata" y "Detalles Tipo red de diseño".

  @negative @validation
  Escenario: Manejo controlado ante fallo de consulta del detalle técnico
    Dado que ocurre una incidencia de comunicación al solicitar el detalle del código "CL-484223"
    Cuando el usuario pulsa "btnVerDetalleCotizacion"
    Entonces el sistema notifica "MSG-FIJ-856" preservando intactos los filtros activos de la grilla.

  @negative @business_rule
  Escenario: Bloqueo de lectura de detalle perteneciente a otra Empresa Colaboradora
    Dado que un usuario EECC intenta consultar el detalle de un código "CL" asignado a otra contrata
    Cuando el servicio verifica "custom:eecc_id"
    Entonces rechaza la petición con HTTP 403 Forbidden y retorna "MSG-FIJ-852".

  @alternative @cancel
  Escenario: Cierre del modal DETALLE COTIZACIÓN mediante Cerrar preservando la búsqueda activa
    Dado que el usuario tiene abierto "mdlDetalleCotizacionAmpliado"
    Cuando acciona "btnCerrarDetalle" ("Cerrar")
    Entonces el modal se cierra sin alteraciones manteniendo los 10 filtros y la página vigente de "CONSULTA SISEGO".
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

### 9.1 Modal `DETALLE COTIZACIÓN` (Secciones y Estructura en Solo Lectura)
![Modal DETALLE COTIZACIÓN en CONSULTA SISEGO](assets/Detalle%20cotizaci%C3%B3n.png)

* **Hallazgos Corroborados:** Título `DETALLE COTIZACIÓN`, estructura por paneles (`CENTRAL OTRO OPERADOR`, `DATOS SISEGO`, `DATOS FORMULARIO COTIZACIÓN`), tolerancia a valores vacíos en registros `PDT COTIZACIÓN`, desplazamiento vertical hacia la 4ª sección `Datos Extra` y normalización ortográfica To-Be (`CÓDIGO ÚNICO`, `COMENTARIO`).

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:** `HU-USR-001` (Autenticación OAuth2 / RBAC) y `HU-FIJ-044` (Grilla principal de 25 columnas de `CONSULTA SISEGO`).
* **Historias Relacionadas:** `HU-FIJ-297` (Modal `DETALLE COTIZACIÓN` base de 3 secciones en validación), `HU-FIJ-310` (`LOG COTIZACIÓN`), `HU-FIJ-311` (Descarga `.zip` y `OPTIMAL ROUTE`).
* **Flujo Origen:** [sisegos-consultar_cotizacion.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional
- [x] Acceso dual (8 perfiles TDP + 1 perfil EECC con aislamiento `RN-FIJ-017`) documentado con Matriz SoD.
- [x] 4 secciones exactas y 33 campos (incluyendo `Datos Extra`) contrastados con evidencia visual real.
- [x] Cero referencias a almacenamiento físico, tablas técnicas, colores de UI o rutas absolutas.

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial de la especificación funcional `HU-FIJ-309` basada en `HU-FIJ-309-input.md`, flujo `FL-FIJ-RT-GETCONSULTACOTIZACIONIND` y la evidencia `Detalle cotización.png`. |
