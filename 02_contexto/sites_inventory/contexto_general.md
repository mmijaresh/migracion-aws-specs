# GESOSIS — Dominio SiteInventory

## Propósito

SiteInventory administra el inventario de sitios y la información estructural necesaria para los procesos operativos de infraestructura y obras.

## Tipos de estación identificados

tipos estacion:

- EBC
- HBTS
- CATV
- CAV
- ERMO
- URA
- LOCA
- PASIVO
- RFO

## Información del sitio identificada

Entre los atributos descritos históricamente se encuentran:

- dirección;
- tipo de torre;
- propietarios;
- indicador de instalación pública;
- quién instaló la torre;
- si el sitio/torre es propiedad de Integratel;
- datos de infraestructura;
- información relacionada al inventario.

La lista exacta de campos obligatorios debe provenir del glosario y de las historias oficiales, no de esta descripción general.

## Formas de creación de un sitio

Se identificaron dos vías principales.

### A. Creación manual

El usuario selecciona la acción de crear sitio mediante el botón "NUEVO" en la grilla principal.

> 📄 **Documento Oficial de Flujo y Contexto:**  
> Consulte el flujo completo E2E, diagramas Mermaid y matriz de reactividad en [`creacion_codigo_unico_manual.md`](./flujos/creacion_codigo_unico_manual.md) (`FLUJO-SIT-CREACION-MANUAL`).

Se muestra un formulario modal interactivo estructurado en tres pestañas (`Resumen`, `Torre`, `Propietario`) con campos obligatorios y condicionales.

El formulario debe contemplar:

- obligatoriedad transversal al guardar (`RN-SIT-018`);
- validaciones por campo y formato de coordenadas (`RN-SIT-013`);
- reactividad condicional de estación móvil (`RN-SIT-024`), torre (`RN-SIT-025`, `RN-SIT-026`) y propietario (`RN-SIT-017`);
- reglas de negocio y derivación automática de situación (`RN-SIT-020`);
- mensajes de error y éxito oficiales (`MSG-SIT-SUC-001`, `MSG-SIT-ERR-005`, etc.);
- persistencia del sitio y generación de Código Único correlativo departamental (`RN-SIT-001`);
- auditoría de creación.

### B. Creación derivada de Búsqueda y Saneamiento

Existe un proceso previo denominado **Búsqueda y Saneamiento**.

El proceso parte de un requerimiento.

Un gestor/representante de Integratel registra la solicitud para nuevos sitios o para regularización/saneamiento.

El requerimiento se asigna a una contrata/proveedor/torrero.

El proceso genera un código de seguimiento.

El flujo puede pasar por etapas antes de completar la creación/inventario definitivo del sitio.

## Conceptos asociados

Se han identificado:

- requerimiento;
- tracking/código de seguimiento;
- contratista;
- torrero;
- TSS;
- FVT;
- Código Único de Sitio;
- altas;
- bajas;
- NR/R;
- saneamiento;
- inventario;
- mantenimiento.

## Módulos SiteInventory

La partición funcional mencionada incluye:

1. Unique Codes / Códigos Únicos.
2. Búsqueda y Saneamiento.
3. Cell Inventory / Inventario celdas.
4. Site Decommission / Baja de sitios.
5. Maintenance / Mantenimiento.

## Flujo conceptual

```mermaid
flowchart TD
    A[Solicitud / Requerimiento] --> B[Búsqueda y Saneamiento]
    B --> C[Asignación a Contrata / Torrero]
    C --> D[TSS / FVT / Validaciones]
    D --> E[Generación / Validación de Código Único]
    E --> F[Alta / Inventario de Sitio]
    F --> G[Mantenimiento / Actualizaciones]
    F --> H[Procesos posteriores de obra]
```

Este diagrama es conceptual; las etapas exactas y las transiciones deben provenir de las reglas oficiales.

## Integración con Gestión de Obras

SiteInventory es fuente funcional para determinadas operaciones de Mas Despliegue.

La arquitectura objetivo busca que las integraciones sean mediante contratos explícitos, no acceso directo a tablas de otro dominio.
