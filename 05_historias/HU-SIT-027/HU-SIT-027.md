---
id: HU-SIT-027
title: "Carga Masiva: Edición Segmentada de Identificadores de Red (LAC/TAC, eNodeB) y Potencia con Recálculo de PIRE"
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
  - RN-SIT-140
  - RN-SIT-141
  - RN-SIT-142
  - RN-SIT-143
  - RN-SIT-144
status: Validado_Funcional
priority: High
complexity: Alta
estimated_hours:
  frontend: 14.00
  backend: 16.00
  qa: 4.00
  devops_arch: 8.00
  total: 42.00
created_at: 2026-10-28T14:31:00-05:00
updated_at: 2026-10-28T14:31:00-05:00
---

# HU-SIT-027: Carga Masiva - Edición Segmentada de Identificadores de Red (LAC/TAC, eNodeB) y Potencia con Recálculo de PIRE

## 1. Alineación Estratégica y Definición Funcional

### 1.1 Declaración de la Historia
* **Como:** Usuario de Operaciones / Ingeniería de Radiofrecuencia con permiso de "Edición de Celdas".
* **Quiero:** Cargar un archivo CSV focalizado para actualizar de forma masiva los identificadores de enrutamiento móvil (LAC/TAC, eNodeB) y la potencia de transmisión de celdas existentes, validando los rangos numéricos y recalculando automáticamente la Potencia Efectiva Irradiada (PIRE).
* **Para:** Ajustar masivamente configuraciones de potencia de salida y áreas de localización tras cambios de core o rebalanceos de red, garantizando el recálculo preciso de la potencia efectiva sin modificar parámetros mecánicos ni frecuencias.

### 1.2 Contexto de Negocio y Reglas Clave
Esta historia se enmarca dentro de la épica `Operaciones Masivas y Actualización en Lote de Celdas` (`HL-SIT-002`) y utiliza el asistente en 3 pasos provisto por `HU-SIT-014`:
1. **Validación de Rango Numérico LAC/TAC (`RN-SIT-140`):** Admite valores enteros o decimales, positivos o negativos, dentro del rango estricto `[-9999.99 a 9999.99]`. Si se supera este rango, se rechaza con `MSG-SIT-ERR-101`.
2. **Validación de Rango y Unidad Oficial en Potencia (`RN-SIT-141`):** La potencia se ingresa e interpreta directamente en **dBm**, admitiendo valores en el rango `[-999.99 a 999.99] dBm`. Valores fuera de rango se rechazan con `MSG-SIT-ERR-102`.
3. **Formato Libre para eNodeB (`RN-SIT-142`):** El identificador `eNodeB` admite cadenas alfanuméricas o numéricas sin restricción rígida de tipo entero.
4. **Prohibición de Vaciado en eNodeB para Tecnología LTE (`RN-SIT-144`):** Si la celda destino pertenece a tecnología LTE, se prohíbe el envío del valor `"null"` para vaciar el campo eNodeB, emitiendo el mensaje `MSG-SIT-ERR-104`.
5. **Recálculo Automático de PIRE (`RN-SIT-143`):** Al actualizarse la potencia de transmisión, el motor backend ejecuta el recálculo síncrono del balance de enlace en dBm: `PIRE = Potencia + Ganancia de Antena - Pérdida de Conector`.
6. **Preservación por Campo Vacío (`RN-SIT-103`):** Celdas en blanco en el CSV conservan intactos los valores vigentes en la base de datos.
7. **Omisión Segura Sin Cambios (`RN-SIT-105`):** Registros con datos idénticos no disparan transacciones redundantes ni recálculos innecesarios.

---

## 2. Criterios de Aceptación BDD (Gherkin)

### Escenario 1: Validación y actualización exitosa de LAC/TAC, eNodeB y Potencia con recálculo de PIRE
```gherkin
Dado que el usuario accede a la opción "Editar celdas: Lac Tac, eNodeB y potencia"
Cuando sube un archivo CSV con las columnas "Celda", "Lac Tac", "Enode B" y "Potencia":
  | Celda           | Lac Tac | Enode B    | Potencia |
  | LIM-SJL-0015-L1 | 4501.00 | ENB_SJL_01 | 43.00    |
Y la celda posee Ganancia de Antena = 17.5 dBi y Pérdida de Conector = 0.5 dB en BD
Y presiona "Validar"
Entonces la fila es evaluada con estado "OK"
Cuando el usuario presiona "Confirmar Carga"
Entonces el sistema actualiza la celda en base de datos
Y calcula automáticamente el nuevo PIRE = 43.00 + 17.5 - 0.5 = 60.00 dBm (RN-SIT-143)
Y genera el registro de auditoría y muestra el mensaje MSG-SIT-SUC-011
```

### Escenario 2: Rechazo por valor de LAC/TAC fuera del rango permitido
```gherkin
Dado que el usuario procesa un lote de actualización masiva
Cuando la fila contiene:
  | Celda           | Lac Tac  | Enode B    | Potencia |
  | LIM-ATE-0020-L1 | 15000.50 | ENB_ATE_02 | 40.00    |
Y presiona "Validar"
Entonces el sistema detecta que 15000.50 supera el límite máximo de 9999.99 (RN-SIT-140)
Y marca la fila con estado "ERROR"
Y despliega el mensaje MSG-SIT-ERR-101: "LAC/TAC: Valor fuera de rango permitido (-9999.99 a 9999.99): 15000.50"
```

### Escenario 3: Rechazo por valor de Potencia fuera de rango en dBm
```gherkin
Dado que el usuario procesa un archivo CSV
Cuando la fila contiene:
  | Celda           | Lac Tac | Enode B    | Potencia |
  | LIM-MFL-0008-L1 | 2100.00 | ENB_MFL_01 | 1200.00  |
Y presiona "Validar"
Entonces el sistema detecta que 1200.00 supera el rango permitido de [-999.99 a 999.99] dBm (RN-SIT-141)
Y marca la fila con estado "ERROR"
Y despliega el mensaje MSG-SIT-ERR-102: "Potencia: Valor fuera de rango permitido (-999.99 a 999.99): 1200.00"
```

### Escenario 4: Rechazo por intento de vaciar eNodeB en celda LTE
```gherkin
Dado que la celda "LIM-LIN-0012-L1" tiene tecnología "LTE"
Cuando el usuario carga un CSV con la fila:
  | Celda           | Lac Tac | Enode B | Potencia |
  | LIM-LIN-0012-L1 | 3200.00 | null    | 43.00    |
Y presiona "Validar"
Entonces el sistema detecta intento de vaciado de eNodeB en una celda LTE (RN-SIT-144)
Y marca la fila con estado "ERROR"
Y despliega el mensaje MSG-SIT-ERR-104: "Enode B: No se permite vaciar el identificador eNodeB para celdas de tecnología LTE."
```

---

## 3. Arquitectura Técnica y Contratos

### 3.1 Endpoints OpenAPI 3.0
* **POST `/api/v1/celdas/masivo/lac-tac-enodeb-potencia/validar`**: Valida existencia de celdas, rangos numéricos de LAC/TAC y Potencia, formato de eNodeB y restricciones por tecnología LTE. Retorna listado de celdas válidas y observadas.
* **POST `/api/v1/celdas/masivo/lac-tac-enodeb-potencia/ejecutar`**: Persiste por lotes (JDBC Batching) sobre `tbl_celdas`, ejecuta el recálculo síncrono de PIRE (`potencia + ganancia_antena - perdida_conector`), genera auditoría en `tbl_auditoria_celdas` y emite evento Kafka.

### 3.2 Persistencia Relacional (Aurora PostgreSQL 16)
* Modificación sobre las columnas `lac_tac`, `enodeb`, `potencia` y `pire` en `tbl_celdas`.
* Consulta de atributos electromagnéticos preexistentes (`ganancia_antena`, `perdida_conector`) para el balance de radiofrecuencia.
* Registro de auditoría comparativa en `tbl_auditoria_celdas`.

### 3.3 Event Streaming Kafka MSK
* **Tópico:** `cell.inventory.rf-parameters.updated.v1`
* **Esquema:** CloudEvents v1.0 con detalle de valores anteriores y nuevos de LAC/TAC, eNodeB, Potencia y el PIRE recalculado.

---

## 4. Estimación y Desglose de Esfuerzo

| Componente / Tarea | Disciplina | Horas Estimadas |
| :--- | :---: | :---: |
| Adaptación del asistente de carga masiva (selectores, validaciones visuales y resumen) | Frontend | 14.00 |
| Motor de validación de rangos numéricos, recálculo matemático de PIRE y batch update | Backend | 16.00 |
| Casos de prueba automatizados para rangos numéricos, cálculo de PIRE y BDD | QA | 4.00 |
| Contratos OpenAPI, esquemas CloudEvents MSK y pipelines de integración continua | DevOps / Arq | 8.00 |
| **Total General Estimado** | **Multidisciplinario** | **42.00** |

---

## 5. Trazabilidad y Gestión de Dependencias

* **Historia Prerrequisito:** `HU-SIT-014` (Motor Transaccional y Asistente Base de Importación Masiva en 3 Pasos).
* **Épica Contenedora:** `HL-SIT-002` (Operaciones Masivas y Actualización en Lote de Celdas).
* **Dependencia Compartida:** Dominio `usuarios` (Autenticación JWT y scope `sites:cells:write`).
* **Documentos Relacionados:**
  - Especificación Funcional: [HU-SIT-027-funcional.md](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-SIT-027/HU-SIT-027-funcional.md)
  - Visor HTML Funcional: [HU-SIT-027-funcional.html](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-SIT-027/HU-SIT-027-funcional.html)
  - Especificación Técnica: [HU-SIT-027-tecnica.md](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-SIT-027/HU-SIT-027-tecnica.md)
  - Visor HTML Técnico: [HU-SIT-027-tecnica.html](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-SIT-027/HU-SIT-027-tecnica.html)
