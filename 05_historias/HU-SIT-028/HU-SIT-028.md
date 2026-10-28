---
id: HU-SIT-028
title: "Carga Masiva: Edición Segmentada del Modelo de Equipo en Celdas"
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
  - RN-SIT-145
  - RN-SIT-146
  - RN-SIT-147
status: Validado_Funcional
priority: High
complexity: Media
estimated_hours:
  frontend: 10.00
  backend: 12.00
  qa: 2.00
  devops_arch: 6.00
  total: 30.00
created_at: 2026-10-28T14:40:00-05:00
updated_at: 2026-10-28T14:40:00-05:00
---

# HU-SIT-028: Carga Masiva - Edición Segmentada del Modelo de Equipo en Celdas

## 1. Alineación Estratégica y Definición Funcional

### 1.1 Declaración de la Historia
* **Como:** Usuario de Operaciones / Gestión de Hardware con permiso de "Edición de Celdas".
* **Quiero:** Cargar un archivo CSV focalizado para actualizar de forma masiva el modelo de equipo de hardware (eNodeB/BTS/BBU) asociado a celdas existentes, validando que el modelo pertenezca al catálogo maestro homologado.
* **Para:** Mantener actualizado el inventario de equipamiento activo tras modernizaciones de hardware (hardware swap), renovaciones tecnológicas o cambios de proveedor sin afectar la configuración lógica ni física de radiofrecuencia.

### 1.2 Contexto de Negocio y Reglas Clave
Esta historia forma parte de la épica `Operaciones Masivas y Actualización en Lote de Celdas` (`HL-SIT-002`) y reutiliza el wizard base en 3 pasos de `HU-SIT-014`:
1. **Validación Estricta de Catálogo de Equipos (`RN-SIT-145`):** Todo modelo de equipo informado debe encontrarse activo en el catálogo maestro (`tbl_catalogo_modelos_equipo`). Si no coincide exactamente, la fila se rechaza con el mensaje oficial `MSG-SIT-ERR-105`.
2. **Independencia Tecnológica As-Is (`RN-SIT-145`):** El sistema no valida coherencia ni compatibilidad técnica entre el fabricante o modelo de hardware y la tecnología móvil de la celda.
3. **Granularidad por Celda As-Is (`RN-SIT-145`):** La actualización opera de forma aislada a nivel de código de celda, sin sincronizar forzosamente a las demás celdas que conviven en el mismo nodo físico.
4. **Prohibición de Vaciado en Modelo de Equipo (`RN-SIT-146`):** Toda celda requiere obligatoriamente estar asociada a un modelo de equipo; se prohíbe el envío explícito del literal `"null"` o vaciado deliberado, emitiendo el mensaje `MSG-SIT-ERR-106`.
5. **Aislamiento Técnico Total (`RN-SIT-147`):** No altera antenas, potencias, tilt, azimut, banda, sectores ni cálculos de PIRE (cero impacto electromagnético).
6. **Preservación por Campo Vacío (`RN-SIT-103`):** Celdas en blanco en el archivo CSV no eliminan ni sobreescriben el valor existente en base de datos.
7. **Omisión Segura Sin Cambios (`RN-SIT-105`):** Registros con modelos idénticos a los vigentes son omitidos de la persistencia para optimizar el rendimiento.

---

## 2. Criterios de Aceptación BDD (Gherkin)

### Escenario 1: Actualización masiva exitosa de modelo de equipo homologado
```gherkin
Dado que el usuario accede a la opción "Editar celdas: Modelo Equipo"
Cuando carga un archivo CSV con las columnas "Celda" y "Modelo Equipo":
  | Celda           | Modelo Equipo       |
  | LIM-SJL-0010-L1 | BBU5900_HUAWEI_V2   |
Y presiona el botón "Validar"
Entonces el sistema confirma la existencia de la celda en inventario (RN-SIT-107)
Y valida que "BBU5900_HUAWEI_V2" existe activamente en el catálogo maestro de equipos (RN-SIT-145)
Y marca la fila con estado "OK"
Cuando el usuario presiona "Confirmar Carga"
Entonces el sistema persiste el nuevo modelo de equipo en base de datos
Y genera el registro de auditoría correspondiente y emite el mensaje MSG-SIT-SUC-011
```

### Escenario 2: Rechazo por modelo de equipo no registrado en catálogo
```gherkin
Dado que el usuario procesa un lote de actualización masiva
Cuando la fila contiene:
  | Celda           | Modelo Equipo       |
  | LIM-ATE-0022-L1 | BTS_GENERICA_CUSTOM |
Y presiona "Validar"
Entonces el sistema detecta que "BTS_GENERICA_CUSTOM" no existe en el catálogo maestro
Y marca la fila con estado "ERROR"
Y despliega el mensaje MSG-SIT-ERR-105: "Modelo Equipo: El valor no coincide con nuestro catálogo, por favor verifique: BTS_GENERICA_CUSTOM"
```

### Escenario 3: Rechazo por intento de vaciar el modelo de equipo mediante "null"
```gherkin
Dado que el usuario procesa un archivo CSV
Cuando la fila contiene:
  | Celda           | Modelo Equipo |
  | LIM-MFL-0005-U1 | null          |
Y presiona "Validar"
Entonces el sistema detecta la violación de la regla RN-SIT-146
Y marca la fila con estado "ERROR"
Y despliega el mensaje MSG-SIT-ERR-106: "Modelo Equipo: No se permite vaciar el modelo de equipo de la celda."
```

### Escenario 4: Preservación de valor original ante columna en blanco
```gherkin
Dado que la celda "LIM-LIN-0033-L1" tiene registrado el modelo "DBS3900" en inventario
Cuando el usuario sube un archivo CSV con la fila:
  | Celda           | Modelo Equipo |
  | LIM-LIN-0033-L1 |               |
Y presiona "Validar"
Entonces el sistema aplica la regla de preservación RN-SIT-103
Y mantiene el valor original "DBS3900" sin alterar la base de datos
```

---

## 3. Arquitectura Técnica y Contratos

### 3.1 Endpoints OpenAPI 3.0
* **POST `/api/v1/celdas/masivo/modelo-equipo/validar`**: Valida existencia de celdas, pertenencia al catálogo maestro de equipos homologados y políticas de no vaciado sin alterar la base de datos.
* **POST `/api/v1/celdas/masivo/modelo-equipo/ejecutar`**: Persiste de forma atómica y por lotes (JDBC Batching) sobre `tbl_celdas`, registra trazabilidad en `tbl_auditoria_celdas` y emite evento Kafka.

### 3.2 Persistencia Relacional (Aurora PostgreSQL 16)
* Actualización dirigida sobre la columna `modelo_equipo` en `tbl_celdas`.
* Validación referencial contra la tabla `tbl_catalogo_modelos_equipo` (`nombre_modelo`).
* Inserción en `tbl_auditoria_celdas` registrando usuario, timestamp, operación masiva y valores anterior/nuevo.

### 3.3 Event Streaming Kafka MSK
* **Tópico:** `cell.inventory.equipment-model.updated.v1`
* **Esquema:** CloudEvents v1.0 con detalle de celda, modelo de equipo anterior y modelo nuevo.

---

## 4. Estimación y Desglose de Esfuerzo

| Componente / Tarea | Disciplina | Horas Estimadas |
| :--- | :---: | :---: |
| Adaptación del asistente de carga masiva (selector de catálogo y plantilla simplificada) | Frontend | 10.00 |
| Lógica transaccional de validación contra catálogo maestro, regla de no vaciado y batch update | Backend | 12.00 |
| Diseño de casos de prueba automatizados y validación BDD en Cypress/Jest | QA | 2.00 |
| Contratos OpenAPI, tópicos MSK y pipelines CI/CD | DevOps / Arq | 6.00 |
| **Total General Estimado** | **Multidisciplinario** | **30.00** |

---

## 5. Trazabilidad y Gestión de Dependencias

* **Historia Prerrequisito:** `HU-SIT-014` (Motor Transaccional y Asistente Base de Importación Masiva en 3 Pasos).
* **Épica Contenedora:** `HL-SIT-002` (Operaciones Masivas y Actualización en Lote de Celdas).
* **Dependencia Compartida:** Dominio `usuarios` (Autenticación JWT y scope `sites:cells:write`).
* **Documentos Relacionados:**
  - Especificación Funcional: [HU-SIT-028-funcional.md](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-SIT-028/HU-SIT-028-funcional.md)
  - Visor HTML Funcional: [HU-SIT-028-funcional.html](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-SIT-028/HU-SIT-028-funcional.html)
  - Especificación Técnica: [HU-SIT-028-tecnica.md](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-SIT-028/HU-SIT-028-tecnica.md)
  - Visor HTML Técnico: [HU-SIT-028-tecnica.html](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-SIT-028/HU-SIT-028-tecnica.html)
