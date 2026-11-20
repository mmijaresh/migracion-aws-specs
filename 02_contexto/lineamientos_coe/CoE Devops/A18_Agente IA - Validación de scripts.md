---
title: "Agente IA - Validación de scripts"
module: "CoE Devops"
source_html: "A18.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Agente IA - Validación de scripts[](A18_Agente%20IA%20-%20Validaci%C3%B3n%20de%20scripts.md)

Los pipelines de base de datos incluyen un stage de validación automática de los scripts
**SQL** antes de aplicarlos: el **Query Safety Validator**. Su objetivo es detectar queries
riesgosas (operaciones destructivas, cambios de alto impacto) antes de que lleguen a la base
de datos.

## Cómo funciona[](A18_Agente%20IA%20-%20Validaci%C3%B3n%20de%20scripts.md)

1. Antes del stage de Update, el pipeline escanea la carpeta `src/scripts/<version>/` en
   busca de archivos `.sql`.
2. Si encuentra scripts, arma un payload y lo envía al servicio del validador (API de IA),
   que analiza cada archivo y devuelve un veredicto por script.
3. Según el resultado, el pipeline decide el *gate*:
    - **ALLOW**: continúa normalmente.
    - **WARN**: marca el build como inestable, pero continúa.
    - **BLOCK**: detiene el pipeline; el cambio no se aplica.
4. Se genera y archiva un artefacto JSON con el detalle del análisis.

## Alcance: solo scripts SQL[](A18_Agente%20IA%20-%20Validaci%C3%B3n%20de%20scripts.md)

**El validador analiza únicamente archivos `.sql`.** Esto tiene una implicación importante
por escenario:

| Escenario | ¿Pasa por el validador? |
| --- | --- |
| PostgreSQL Azure | Sí (scripts `.sql`) |
| PostgreSQL Onpremise | Sí (scripts `.sql`) |
| Cosmos DB (NoSQL) | **No** (los changelogs son JSON) |

Cuando no hay archivos `.sql` que analizar (caso Cosmos), el stage detecta la ausencia,
**omite la validación y continúa** sin marcar error.

**Importante para Cosmos:** al no pasar por el validador automático, los cambios de
Cosmos DB **no tienen la red de seguridad de IA**. Su revisión (queries, updates
destructivos, borrado de contenedores) queda a cargo de la **revisión manual en el PR**.

## Resultado en el log[](A18_Agente%20IA%20-%20Validaci%C3%B3n%20de%20scripts.md)

El stage imprime un resumen con la decisión, la severidad y el detalle por archivo
(hallazgos, regla que disparó, recomendación). Si el veredicto es BLOCK, el pipeline
finaliza con error indicando el motivo.

Ejemplo de un resultado **BLOCK** (un `DELETE` masivo sin `WHERE` detectado por el validador):

![Resultado BLOCK del validador](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-postgresql/7.png)

## Reglas de validación[](A18_Agente%20IA%20-%20Validaci%C3%B3n%20de%20scripts.md)

El validador evalúa cada script contra un catálogo de reglas agrupadas por categoría (DML,
DDL, seguridad, inyección/evasión, ejecución dinámica, performance, datos sensibles,
transaccionalidad y dialecto). Cada regla tiene una severidad y define si la operación se
bloquea (`BLOCK`) o se permite (`ALLOW`) según el nivel de riesgo aceptado.

![Catálogo de reglas de validación SQL](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-postgresql/Reglas.png)

| Código | Categoría | Descripción | Severidad | Acción |
| --- | --- | --- | --- | --- |
| R-DML-001 | DML Safety | `DELETE` sin `WHERE` | critical | BLOCK |
| R-DML-002 | DML Safety | `UPDATE` sin `WHERE` | critical | BLOCK |
| R-DML-003 | DML Safety | `DELETE` con `WHERE` tautológico (`1=1`) | critical | BLOCK |
| R-DML-004 | DML Safety | `UPDATE` con `WHERE` tautológico | critical | BLOCK |
| R-DML-005 | DML Safety | `MERGE`/`UPSERT` sin condición `ON` específica | high | BLOCK |
| R-DDL-001 | DDL Destructive | `TRUNCATE TABLE` | critical | BLOCK |
| R-DDL-002 | DDL Destructive | `DROP TABLE` | critical | BLOCK |
| R-DDL-003 | DDL Destructive | `ALTER TABLE DROP COLUMN` | high | BLOCK |
| R-DDL-004 | DDL Destructive | `ALTER TABLE MODIFY/CHANGE COLUMN` (tipo de dato) | high | BLOCK |
| R-DDL-005 | DDL Destructive | Columna `NOT NULL` sin `DEFAULT` | high | BLOCK |
| R-SEC-001 | Seguridad/Privilegios | `GRANT` | high | BLOCK |
| R-SEC-002 | Seguridad/Privilegios | `CREATE USER` | high | BLOCK |
| R-INJ-001 | Inyección/Evasión | Múltiples sentencias sin formato Liquibase | high | BLOCK |
| R-INJ-002 | Inyección/Evasión | Comentarios de bloque junto a operaciones peligrosas | high | BLOCK |
| R-EXEC-001 | Ejecución Dinámica | `EXECUTE IMMEDIATE` / `sp_executesql` / `EXEC` con concatenación | critical | BLOCK |
| R-PERF-001 | Performance | `ALTER TABLE` con `ADD COLUMN` / `ENGINE=` / `CONVERT TO` | medium | ALLOW |
| R-PERF-002 | Performance | `CREATE INDEX` sin `CONCURRENTLY` (PostgreSQL) u `ONLINE/INPLACE` (MySQL) | medium | ALLOW |
| R-DATA-001 | Datos Sensibles | `INTO OUTFILE` / `COPY TO` / `BCP OUT` | high | BLOCK |
| R-DATA-002 | Datos Sensibles | `SELECT` sobre tablas con `pii_` / `sec_` / `sensitive_` / `credentials` / `passwords` | high | BLOCK |
| R-TXN-001 | Transaccionalidad | `COMMIT` explícito dentro de un `--changeset` | high | BLOCK |
| R-DIAL-001 | Dialecto | Dialecto SQL no reconocido | medium | ALLOW |

La columna Acción refleja el comportamiento con `maxRiskAccepted=medium`. Las reglas
`critical` y `high` bloquean el pipeline; las `medium` permiten continuar.
