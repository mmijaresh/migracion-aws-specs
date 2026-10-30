---
id: HU-SIT-026
title: "Carga Masiva: Edición Segmentada de Tecnología y Controlador de Red en Celdas"
epic: "Operaciones Masivas y Actualización en Lote de Celdas"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-014
applicable_business_rules:
  - RN-SIT-103
  - RN-SIT-105
  - RN-SIT-107
  - RN-SIT-137
  - RN-SIT-138
  - RN-SIT-139
status: Validado_Funcional
priority: High
complexity: Media
estimated_hours:
  frontend: 10.00
  backend: 12.00
  qa: 2.00
  devops_arch: 6.00
  total: 30.00
created_at: 2026-10-28T14:24:00-05:00
updated_at: 2026-10-28T14:24:00-05:00
---

# HU-SIT-026: Carga Masiva - Edición Segmentada de Tecnología y Controlador de Red en Celdas

## 1. Alineación Estratégica y Definición Funcional

### 1.1 Declaración de la Historia
* **Como:** Usuario de Operaciones / Ingeniería de Acceso Móvil con permiso de "Edición de Celdas".
* **Quiero:** Cargar un archivo CSV para actualizar masivamente la tecnología móvil (generación de red) y/o el equipo controlador asociado a celdas existentes, validando su concordancia contra los catálogos maestros.
* **Para:** Permitir migraciones tecnológicas y reasignaciones masivas de controladores (BSC, RNC) en la topología de red sin alterar la estructura física ni los parámetros de radiación electromagnética de las celdas.

### 1.2 Contexto de Negocio y Reglas Clave
Esta historia se enmarca dentro de la épica `Operaciones Masivas y Actualización en Lote de Celdas` (`HL-SIT-002`) y reutiliza el asistente en 3 pasos provisto por `HU-SIT-014`:
1. **Validación Estricta de Catálogos (`RN-SIT-137`):** Toda tecnología informada debe existir activamente en el catálogo maestro (`tbl_catalogo_tecnologias`); de lo contrario, se rechaza la fila con `MSG-SIT-ERR-098`. Todo controlador informado debe existir en `tbl_catalogo_controladores`; de lo contrario, se rechaza con `MSG-SIT-ERR-099`.
2. **Independencia de Atributos Mandatorios de Tecnología (As-Is):** El sistema no valida que la celda cuente previamente con atributos específicos de la nueva tecnología (como Sector Lógico o identificador EUTRAN); el cambio se aplica directamente si la tecnología existe en el catálogo.
3. **Desacoplamiento Técnico entre Tecnología y Controlador (As-Is):** No existe restricción relacional ni validación de compatibilidad cruzada entre la tecnología y el controlador informado.
4. **Prohibición de Vaciado en Tecnología (`RN-SIT-138`):** La tecnología es un atributo mandatorio en la celda; el envío explícito del valor `"null"` o vaciado deliberado se rechaza con `MSG-SIT-ERR-100`.
5. **Vaciado Condicional en Controlador (`RN-SIT-139`):** El envío del valor literal `"null"` en el campo Controlador está plenamente admitido para desacoplar el equipo controlador en arquitecturas distribuidas (ej. LTE eNodeB o 5G gNodeB).
6. **Preservación por Campo Vacío (`RN-SIT-103`):** Si una columna se deja en blanco en el archivo CSV, se conserva el valor preexistente en la base de datos.
7. **Omisión Segura Sin Cambios (`RN-SIT-105`):** Se omiten transacciones redundantes si los valores informados son idénticos a los vigentes en base de datos.
8. **Aislamiento Electromagnético:** No altera potencia, ganancia ni orientación, garantizando cero llamadas al motor de cálculo de PIRE.

---

## 2. Criterios de Aceptación BDD (Gherkin)

### Escenario 1: Validación exitosa y actualización de tecnología y controlador
```gherkin
Dado que el usuario con permiso "Edición de Celdas" accede a la opción "Editar celdas: Tecnología y Controlador"
Cuando carga un archivo CSV con las columnas "Celda", "Tecnología" y "Controlador":
  | Celda           | Tecnología | Controlador |
  | LIM-SJL-0010-L1 | LTE        | RNC_LIMA_02 |
Y presiona el botón "Validar"
Entonces el sistema valida que "LIM-SJL-0010-L1" exista en inventario (RN-SIT-107)
Y comprueba que "LTE" exista en el catálogo de tecnologías (RN-SIT-137)
Y comprueba que "RNC_LIMA_02" exista en el catálogo de controladores (RN-SIT-137)
Y la fila se marca con estado "OK"
Cuando el usuario confirma la importación
Entonces el sistema actualiza la celda en base de datos, genera auditoría y emite el mensaje MSG-SIT-SUC-011
```

### Escenario 2: Rechazo por tecnología no homologada en catálogo
```gherkin
Dado que el usuario carga un archivo CSV en el Paso 1
Cuando la fila contiene:
  | Celda           | Tecnología | Controlador |
  | LIM-ATE-0022-L1 | 6G_HYPER   | BSC_ATE_01  |
Y presiona "Validar"
Entonces el sistema detecta que "6G_HYPER" no existe en el catálogo maestro
Y marca la fila con estado "ERROR"
Y muestra el mensaje MSG-SIT-ERR-098: "Tecnología: El valor no coincide con nuestro catálogo, por favor verifique: 6G_HYPER"
```

### Escenario 3: Rechazo por intento de vaciado en tecnología mediante "null"
```gherkin
Dado que el usuario carga un archivo CSV en el Paso 1
Cuando la fila contiene:
  | Celda           | Tecnología | Controlador |
  | LIM-MFL-0005-U1 | null       | BSC_SURCO   |
Y presiona "Validar"
Entonces el sistema identifica la violación de la regla RN-SIT-138
Y marca la fila con estado "ERROR"
Y despliega el mensaje MSG-SIT-ERR-100: "Tecnología: No se permite vaciar la tecnología de la celda."
```

### Escenario 4: Desasociación permitida de controlador mediante valor "null"
```gherkin
Dado que el usuario carga un archivo CSV para una celda migrada a LTE
Cuando la fila contiene:
  | Celda           | Tecnología | Controlador |
  | LIM-LIN-0033-L1 | LTE        | null        |
Y presiona "Validar"
Entonces el sistema reconoce que el envío de "null" en Controlador está permitido (RN-SIT-139)
Y marca la fila con estado "OK"
Cuando confirma la importación
Entonces el sistema persiste el campo controlador como NULL en base de datos sin generar errores
```

---

## 3. Arquitectura Técnica y Contratos

### 3.1 Endpoints OpenAPI 3.0
* **POST `/api/v1/celdas/masivo/tecnologia-controlador/validar`**: Valida existencia de celdas, consistencia sintáctica, pertenencia a catálogos y reglas de vaciado sin persistir datos. Retorna resumen estadístico y detalle de filas conformes y observadas.
* **POST `/api/v1/celdas/masivo/tecnologia-controlador/ejecutar`**: Persiste de forma atómica y por lotes (JDBC Batching) las modificaciones sobre las celdas válidas en `tbl_celdas`, registra trazabilidad en `tbl_auditoria_celdas` y emite evento Kafka.

### 3.2 Persistencia Relacional (Aurora PostgreSQL 16)
* Actualización dirigida sobre las columnas `tecnologia` y `controlador_red` en `tbl_celdas`.
* Validaciones referenciales contra `tbl_catalogo_tecnologias` (`nombre_tecnologia`) y `tbl_catalogo_controladores` (`nombre_controlador`).
* Inserción en `tbl_auditoria_celdas` registrando usuario, timestamp, operación masiva y valores anterior y nuevo.

### 3.3 Event Streaming Kafka MSK
* **Tópico:** `cell.inventory.tech-controller.updated.v1`
* **Esquema:** CloudEvents v1.0 con detalle de celda, tecnología anterior/nueva y controlador anterior/nuevo.

---

## 4. Estimación y Desglose de Esfuerzo

| Componente / Tarea | Disciplina | Horas Estimadas |
| :--- | :---: | :---: |
| Adaptación del asistente de carga masiva (selectores de catálogos y plantilla reducida) | Frontend | 10.00 |
| Lógica transaccional de validación contra catálogos, reglas de vaciado y batch update | Backend | 12.00 |
| Diseño de casos de prueba automatizados y validación BDD en Cypress/Jest | QA | 2.00 |
| Configuración de contratos OpenAPI, tópicos MSK y pipelines CI/CD | DevOps / Arq | 6.00 |
| **Total General Estimado** | **Multidisciplinario** | **30.00** |

---

## 5. Trazabilidad y Gestión de Dependencias

* **Historia Prerrequisito:** `HU-SIT-014` (Motor Transaccional y Asistente Base de Importación Masiva en 3 Pasos).
* **Épica Contenedora:** `HL-SIT-002` (Operaciones Masivas y Actualización en Lote de Celdas).
* **Dependencia Compartida:** Dominio `usuarios` (Autenticación JWT y verificación de scopes RBAC `sites:cells:write`).
* **Documentos Relacionados:**
  - Especificación Funcional: [HU-SIT-026-funcional.md](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-SIT-026/HU-SIT-026-funcional.md)
  - Visor HTML Funcional: [HU-SIT-026-funcional.html](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-SIT-026/HU-SIT-026-funcional.html)
  - Especificación Técnica: [HU-SIT-026-tecnica.md](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-SIT-026/HU-SIT-026-tecnica.md)
  - Visor HTML Técnico: [HU-SIT-026-tecnica.html](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-SIT-026/HU-SIT-026-tecnica.html)
