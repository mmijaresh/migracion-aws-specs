---
id: HU-SIT-001
title: HU-SIT-001 - Funcional
domain: sites_inventory
bounded_context: sites_inventory
applicable_business_rules:
  - RN-SIT-001
  - RN-GLO-003
---

# HU-SIT-001 - Especificación Funcional

1. Declaración (Como / Quiero / Para)
   - Como Gestor Integratel quiero gestionar documentos por Código Único para mantener trazabilidad documental.

2. Descripción del Requerimiento
   - Página: Administrador de Documentos (dentro de Plan de Obras -> Site Inventory -> Admin Documentos)
   - Objetivo: permitir búsqueda, filtrado, creación, descarga, eliminación y edición de metadatos de documentos asociados a un `Código Único`.

3. Matriz de Reglas de Negocio
   - `RN-SIT-001` (Formato Código Único)
   - `RN-GLO-003` (Hitos documentales y metadatos obligatorios)

4. Flujo Operativo y Proceso End-to-End (Mermaid)
```mermaid
flowchart LR
  A[Login] --> B[Ir a Plan de Obras]
  B --> C[Seleccionar Site Inventory]
  C --> D[Admin Documentos]
  D --> E[Ingresar Código Único y Filtrar]
  E --> F[Tabla de Documentos (Descargar / Eliminar / Nuevo Documento)]
  F --> G[Crear Nuevo Documento -> Guardar]
```

5. Prototipos y Estados Visuales To-Be
   - Tabla con columnas: [Seleccionar] [DocId] [Código Único] [Descripción] [Autor] [Fecha Creación] [Fecha Actualización] [Acciones]
   - Botón "Nuevo Documento" abre modal con campos: Código Único (search), Descripción (texto), Archivo (upload), Observaciones (textarea).

6. Posibles Escenarios Operativos
   - Happy Path: Usuario con rol correcto crea documento válido; aparece en la tabla.
   - Alternativo: Archivo excede 10MB -> validación y mensaje.
   - Bordes: Código Único inexistente -> tabla vacía con mensaje "No se encontraron documentos".

7. Criterios de Aceptación (Gherkin BDD)
@HU-SIT-001 @happy_path
Scenario: Crear documento
  Given el usuario "Gestor Integratel" autenticado
  When crea un documento válido para "LA00123" y pulsa Guardar
  Then el documento aparece en la tabla y se muestra mensaje de éxito

8. Evidencias Visuales y Referencias As-Is
   - Incluir capturas del legacy si existen en `04_borradores/HU-SIT-001/assets/`.

9. Dependencias Funcionales
   - `usuarios` (verificar rol y scopes)
   - `sites-inventory` (validación y búsqueda por Código Único)

10. Quality Gates (DoR / DoD Funcional)
   - DoR: Frontmatter completo, RN referenciadas.
   - DoD: BDD automatizados, revisión PO aprobada.

