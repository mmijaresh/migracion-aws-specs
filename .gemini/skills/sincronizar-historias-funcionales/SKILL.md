---
name: sincronizar-historias-funcionales
description: Activar cuando el usuario solicite sincronizar, promover o registrar historias validadas funcionalmente para staging en 05_historias/_validadas_funcional/, usando exclusivamente el índice local 05_historias/relacion_historias_estado.csv y ejecución aislada por ID.
---

# Habilidad: Sincronización Funcional O(1) basada en índice local

Esta habilidad elimina el escaneo masivo de carpetas y la fuerza bruta de comparación de archivos.  
Opera sobre un acelerador de lectura local: `05_historias/relacion_historias_estado.csv` (excluido de Git vía `.gitignore` para control puramente local a $0.00 tokens).

> 📌 **Aclaración de SSOT:** El estado funcional nace y se gobierna exclusivamente en el borrador (`04_borradores/<ID>/<ID>-input.md`). El archivo CSV no constituye una capa de estados independiente ni persistida en el repositorio; es un índice cache local derivado para optimizar el consumo de tokens en los agentes de IA.

---

## 🛑 Reglas estrictas de ejecución

1. **Sin escaneo de directorios:** no listar ni recorrer `04_borradores/` ni `05_historias/` para descubrir IDs.
2. **Sin diff de contenido:** no calcular diferencias entre archivos para decidir sincronización.
3. **Sin bash/Linux/Git:** no usar `cp`, `sed`, `rsync`, `git`, ni comandos equivalentes de SO.
4. **Ejecución aislada por ID:** para promover, ejecutar únicamente:
   - `python scripts/promover_historia.py <ID>`
5. **Auto-sincronización del índice:** tras ejecutar la promoción de las historias elegibles, disparar siempre la actualización del CSV:
   - `python scripts/sincronizar_relacion_historias.py`

---

## ⚙️ Algoritmo operativo

### Paso 1: Lectura O(1) del índice local

Leer únicamente:

- `05_historias/relacion_historias_estado.csv`

Columnas mínimas requeridas:

- `codigo_historia`
- `domain`
- `tiene_funcional`
- `estado_borrador`
- `fecha_last_updated_historia`

Si el CSV no existe, responder bloqueado y solicitar ejecución previa:

```bash
python scripts/sincronizar_relacion_historias.py
```

### Paso 2: Enrutamiento por elegibilidad

Para los IDs solicitados por el usuario (unitario, lista o rango), procesar solo los que en CSV cumplan:

- `tiene_funcional == true`
- `estado_borrador == 'Validado_Funcional'`

Regla de descarte:

- si no cumple condiciones de elegibilidad → marcar **Bloqueado** con detalle del motivo (`tiene_funcional=false` o `estado_borrador` distinto de `Validado_Funcional`).

### Paso 3: Ejecución aislada de promoción

Para cada ID elegible, ejecutar:

```bash
python scripts/promover_historia.py <ID>
```

El script es el responsable de:

- actualizar el estado a `Validado_Funcional` en los archivos oficiales de origen (`05_historias/<ID>/`),
- preparar el staging temporal `.tmp_<ID>` garantizando atomicidad,
- copiar `-funcional.md`, `-funcional.html` y `assets/`,
- aprovisionar la copia aislada en `05_historias/_validadas_funcional/<ID>/` para revisión de Integratel.

### Paso 4: Disparo de sincronización automática del índice CSV

Inmediatamente después de ejecutar la promoción de las historias elegibles, ejecutar el refresco del índice local:

```bash
python scripts/sincronizar_relacion_historias.py
```

Esto garantiza que el archivo `05_historias/relacion_historias_estado.csv` quede 100% actualizado con el nuevo estado en staging de forma transparente e inmediata.

### Paso 5: Reporte de salida (mantener formato)

Entregar siempre la tabla Markdown de balance:

```markdown
### 📋 Balance de Sincronización Funcional (Staging Integratel)

| ID Historia | Dominio | Estado Borrador | Acción Ejecutada | Detalle / Destino |
| :--- | :--- | :---: | :---: | :--- |
| `HU-SIT-001` | `sites_inventory` | `Validado_Funcional` | 🟢 **Promovido a Staging** | Ejecutado `python scripts/promover_historia.py HU-SIT-001` |
| `HU-SIT-002` | `sites_inventory` | `Draft` | ⚠️ **Bloqueado** | El borrador aún no está en `Validado_Funcional` |
| `HU-SIT-003` | `sites_inventory` | `Validado_Funcional` | ⚠️ **Bloqueado** | `tiene_funcional=false` según CSV |

*Índice local `05_historias/relacion_historias_estado.csv` sincronizado automáticamente.*
```

---

## ✅ Resultado esperado

La habilidad debe ser determinista, portable (Windows/Mac/Linux) y de costo mínimo de tokens:  
sin escaneos, sin comandos de shell dependientes de plataforma, con auto-sincronización del índice y sin operaciones Git.
