# Catálogo: Proveedor y Tipos de Antenas — Cell Inventory

> **Módulo**: Sites Inventory / Cell Inventory  
> **Base de Datos**: `cell_inventory_db_dev`  
> **Formato**: Markdown compacto optimizado para consumo por LLM / IA (< 500 tokens).  
> **Tablas Relacionadas**: `proveedor_antenas`, `tipo_antenas`, `modelo_antenas`.

---

## 1. Proveedor de Antenas (`proveedor_antenas`)

- **Tabla BD**: `cell_inventory_db_dev.proveedor_antenas`
- **Campo de enlace en `modelo_antenas`**: `proveedor_antena_id`
- **Campo de interfaz / Excel**: `vendor_antena` / `proveedor_antena`
- **Total registros**: 25

| ID | Nombre Proveedor / Fabricante |
|:--:|---|
| 1 | AGISSON |
| 2 | AMPHENOL |
| 3 | AMPHENOL ANTEL |
| 4 | AMPHENOL ANTENNA SOLUTIONS |
| 5 | ANDREW |
| 6 | ARGUS |
| 7 | COMBA |
| 8 | COMMSCOPE |
| 9 | KATHREIN |
| 10 | MOYANO |
| 11 | RYMSA |
| 12 | ANTEL |
| 13 | HUAWEI |
| 14 | RFS |
| 15 | ALLGON |
| 16 | DUALPOL® |
| 17 | POWERWAVE |
| 18 | ROSENBERGER |
| 19 | ZDA |
| 20 | ERICSSON |
| 21 | CAMBIUM NETWORKS |
| 22 | TONGYU |
| 23 | ACE TECH |
| 24 | PROSE Technologies |
| 25 | ESB |

---

## 2. Tipos de Antena (`tipo_antenas`)

- **Tabla BD**: `cell_inventory_db_dev.tipo_antenas`
- **Campo de enlace en `modelo_antenas`**: `tipo_antena_id`
- **Campo de interfaz / Excel**: `tipo_antena`
- **Total registros**: 6

| ID | Tipo de Antena |
|:--:|---|
| 1 | SECTORIAL X/Y/Z |
| 2 | OMNIDIRECCIONAL |
| 3 | QUASI OMNIDIRECCIONAL |
| 4 | INDOOR |
| 5 | MULTIBEAM |
| 6 | ACCESS POINT SECTOR |

---

## 3. Mapeo Relacional con `modelo_antenas`

```text
cell_inventory_db_dev.modelo_antenas
├── id (PK)
├── nombre (Varchar)
├── proveedor_antena_id ──► cell_inventory_db_dev.proveedor_antenas.id
└── tipo_antena_id      ──► cell_inventory_db_dev.tipo_antenas.id
```
