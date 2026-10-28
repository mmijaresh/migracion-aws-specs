---
id: HU-SIT-029
title: "Carga Masiva: Edición Segmentada de Canalización Radio (ARFCN) en Celdas"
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
  - RN-SIT-148
  - RN-SIT-149
  - RN-SIT-150
status: Validado_Funcional
priority: High
complexity: Media
estimated_hours:
  frontend: 10.00
  backend: 12.00
  qa: 2.00
  devops_arch: 6.00
  total: 30.00
created_at: 2026-10-28T14:50:00-05:00
updated_at: 2026-10-28T14:50:00-05:00
---

# HU-SIT-029: Carga Masiva - Edición Segmentada de Canalización Radio (ARFCN) en Celdas

## 1. Alineación Estratégica y Definición Funcional

### 1.1 Declaración de la Historia
* **Como:** Usuario de Operaciones / Planificación de Frecuencias con permiso de "Edición de Celdas".
* **Quiero:** Cargar un archivo CSV ultraligero para actualizar de forma masiva los canales absolutos de radiofrecuencia (ARFCN / EARFCN / UARFCN) asignados a celdas existentes, validando que la cadena no supere la longitud técnica establecida.
* **Para:** Agilizar planes de reasignación de canales de frecuencia y mitigación de interferencias de radio sin alterar el hardware, la antena ni los sectores de las celdas.

### 1.2 Contexto de Negocio y Reglas Clave
Esta historia se enmarca dentro de la épica `Operaciones Masivas y Actualización en Lote de Celdas` (`HL-SIT-002`) y reutiliza el wizard base en 3 pasos de `HU-SIT-014`:
1. **Control de Longitud Máxima y Permisividad de Formato (`RN-SIT-148`):** El campo `ARFCN` admite cualquier cadena de texto (números enteros, decimales, negativos, letras o códigos alfanuméricos) de hasta 200 caracteres. Si supera este límite, la fila se rechaza con el mensaje oficial `MSG-SIT-ERR-107`.
2. **Desacoplamiento Frente a la Banda de Frecuencia (`RN-SIT-148`, `RN-SIT-150`):** El sistema no valida concordancia matemática ni relación física entre el canal ARFCN ingresado y la banda de frecuencia activa de la celda.
3. **Preservación y Vaciado Condicional (`RN-SIT-149`):** Dejar la columna en blanco en el CSV preserva el valor original de la celda en base de datos (`RN-SIT-103`). El envío explícito de la cadena literal `"null"` limpia y vacía el canal asignado (asigna NULL en base de datos).
4. **Aislamiento Técnico de Radiofrecuencia (`RN-SIT-150`):** La actualización de ARFCN no modifica bandas, antenas, potencias, azimuth, tilts ni balances de potencia (cero recálculo de PIRE).
5. **Validación Existencial de Celda (`RN-SIT-107`):** Toda celda informada debe existir activamente en el inventario; en caso contrario, se rechaza con `MSG-SIT-ERR-078`.
6. **Omisión Segura Sin Cambios (`RN-SIT-105`):** Registros con valores idénticos a los vigentes son omitidos de la persistencia para optimizar el rendimiento.

---

## 2. Criterios de Aceptación BDD (Gherkin)

### Escenario 1: Actualización masiva exitosa de canal ARFCN
```gherkin
Dado que el usuario accede a la opción "Editar celdas: ARFCN"
Cuando carga un archivo CSV con las columnas "Celda" y "ARFCN":
  | Celda           | ARFCN                  |
  | LIM-SJL-0010-L1 | 1850;1875;EARFCN_1200  |
Y presiona el botón "Validar"
Entonces el sistema confirma la existencia de la celda en inventario (RN-SIT-107)
Y valida que la longitud del campo ARFCN no supera 200 caracteres (RN-SIT-148)
Y marca la fila con estado "OK"
Cuando el usuario presiona "Confirmar Carga"
Entonces el sistema persiste el nuevo valor de ARFCN en base de datos
Y genera el registro de auditoría correspondiente y emite el mensaje MSG-SIT-SUC-011
```

### Escenario 2: Rechazo por longitud excedida en campo ARFCN
```gherkin
Dado que el usuario procesa un lote de actualización masiva
Cuando la fila contiene una cadena ARFCN de 205 caracteres:
  | Celda           | ARFCN                                                                                                                                                                                                           |
  | LIM-ATE-0022-L1 | CANAL_RADIO_ARFCN_SUPER_EXTENSO_LURIGANCHO_NORTE_SECTOR_01_FRECUENCIA_PRIMARIA_SECUNDARIA_TERCIARIA_1234567890_ABCDEFGHIJKLM_NOPQRSTUVWXYZ_AAAABBBBCCCCDDDDEEEEFFFFGGGGHHHHIIIIJJJJKKKKLLLLMMMMNNNNOOOOPPPPQQQQ |
Y presiona "Validar"
Entonces el sistema detecta que la longitud supera el límite de 200 caracteres (RN-SIT-148)
Y marca la fila con estado "ERROR"
Y despliega el mensaje MSG-SIT-ERR-107: "ARFCN: Longitud excedida (máx. 200 caracteres): CANAL_RADIO_..."
```

### Escenario 3: Vaciado exitoso de canal ARFCN mediante "null"
```gherkin
Dado que la celda "LIM-MFL-0005-U1" tiene asignado el canal "UARFCN_10562"
Cuando el usuario sube un archivo CSV con la fila:
  | Celda           | ARFCN |
  | LIM-MFL-0005-U1 | null  |
Y presiona "Validar"
Entonces el sistema reconoce que el envío de "null" está admitido para vaciado (RN-SIT-149)
Y marca la fila con estado "OK"
Cuando el usuario confirma la carga
Entonces el sistema actualiza la celda estableciendo el canal ARFCN como NULL en base de datos
```

### Escenario 4: Preservación de canal preexistente ante columna en blanco
```gherkin
Dado que la celda "LIM-LIN-0033-L1" tiene registrado el ARFCN "625"
Cuando el usuario sube un archivo CSV con la fila:
  | Celda           | ARFCN |
  | LIM-LIN-0033-L1 |       |
Y presiona "Validar"
Entonces el sistema aplica la regla de preservación RN-SIT-103
Y mantiene el valor original "625" en inventario sin modificar la base de datos
```

---

## 3. Arquitectura Técnica y Contratos

### 3.1 Endpoints OpenAPI 3.0
* **POST `/api/v1/celdas/masivo/arfcn/validar`**: Valida existencia de celdas y longitud máxima de la cadena ARFCN (hasta 200 caracteres) sin alterar la base de datos.
* **POST `/api/v1/celdas/masivo/arfcn/ejecutar`**: Persiste de forma atómica y por lotes (JDBC Batching) sobre `tbl_celdas`, registra trazabilidad en `tbl_auditoria_celdas` y emite evento Kafka.

### 3.2 Persistencia Relacional (Aurora PostgreSQL 16)
* Actualización dirigida sobre la columna `arfcn` (VARCHAR(200)) en `tbl_celdas`.
* Soporte para vaciado (`NULL`) ante el envío del literal `"null"`.
* Inserción en `tbl_auditoria_celdas` registrando usuario, timestamp, operación masiva y valores anterior/nuevo.

### 3.3 Event Streaming Kafka MSK
* **Tópico:** `cell.inventory.arfcn.updated.v1`
* **Esquema:** CloudEvents v1.0 con detalle de celda, canal ARFCN anterior y canal nuevo.

---

## 4. Estimación y Desglose de Esfuerzo

| Componente / Tarea | Disciplina | Horas Estimadas |
| :--- | :---: | :---: |
| Adaptación del asistente de carga masiva (selectores y plantilla simplificada) | Frontend | 10.00 |
| Lógica transaccional de validación de longitud, política de vaciado y batch update | Backend | 12.00 |
| Diseño de casos de prueba automatizados y validación BDD en Cypress/Jest | QA | 2.00 |
| Contratos OpenAPI, tópicos MSK y pipelines CI/CD | DevOps / Arq | 6.00 |
| **Total General Estimado** | **Multidisciplinario** | **30.00** |

---

## 5. Trazabilidad y Gestión de Dependencias

* **Historia Prerrequisito:** `HU-SIT-014` (Motor Transaccional y Asistente Base de Importación Masiva en 3 Pasos).
* **Épica Contenedora:** `HL-SIT-002` (Operaciones Masivas y Actualización en Lote de Celdas).
* **Dependencia Compartida:** Dominio `usuarios` (Autenticación JWT y scope `sites:cells:write`).
* **Documentos Relacionados:**
  - Especificación Funcional: [HU-SIT-029-funcional.md](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-SIT-029/HU-SIT-029-funcional.md)
  - Visor HTML Funcional: [HU-SIT-029-funcional.html](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-SIT-029/HU-SIT-029-funcional.html)
  - Especificación Técnica: [HU-SIT-029-tecnica.md](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-SIT-029/HU-SIT-029-tecnica.md)
  - Visor HTML Técnico: [HU-SIT-029-tecnica.html](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-SIT-029/HU-SIT-029-tecnica.html)
