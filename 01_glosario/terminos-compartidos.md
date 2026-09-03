
# Términos Compartidos entre Dominios

> Este archivo contiene definiciones de negocio que aplican a múltiples dominios y que deben mantenerse consistentes en todo el ecosistema.

---

## 1. Itemplan
* **Nombre oficial:** Itemplan
* **Descripción:** Código único correlativo que identifica y brinda trazabilidad al ciclo de vida completo de una obra: cotización, OC, diseño, licencias, ejecución, liquidación y certificación.
* **Ámbitos de aplicación:** `fija`, `mas_despliegue`, `pangeaco`.
* **Atributos mínimos:** `itemplanId` (UUID/string), `itemplanCode` (string legible), `planType`, `status`, `assignedRegion`, `relatedSiteCode` (opcional — referencia a `Código Único` en dominio Site), `parentItemplanId` (opcional — para jerarquías madre/hija).
* **Reglas de uso:** La lógica y validaciones operativas concretas por dominio deben residir en `01_glosario/dominios/<dominio>.md`. No duplicar reglas aquí.

---

## 2. Expediente de Diseño
* **Descripción:** Conjunto de documentos técnicos iniciales (planos, estudios, permisos) necesarios para autorizar la ejecución de la obra.
* **Uso:** Requisito previo para pasar de planificación a ejecución; referenciar en `Itemplan` como `designPackage`.

---

## 3. Expediente de Término
* **Descripción:** Documentación final que acredita la ejecución completa de la obra (actas, certificaciones, comprobantes de gasto) y permite cierre y liquidación.
* **Uso:** Vinculado al `Itemplan` para procesos de cierre y certificación financiera.

---

## 4. Partida (Estructura PE / PI)
* **Descripción:** Unidad de costo (Partida) usada en estimaciones y certificaciones.
* **Tipos:** Planta Externa (PE) asociada a Proyecto/Estación; Planta Interna (PI) asociada a Subproyecto/Edificio.
* **Atributos mínimos:** `codigoPartida`, `descripcion`, `montoEstimado`.

---

## 5. Gobernanza
* Cambios a los términos compartidos requieren acuerdo entre los Product Owners de `fija`, `mas_despliegue` y `pangeaco`.
