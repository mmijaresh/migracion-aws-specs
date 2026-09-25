# Nomenclatura Global, Siglas y Términos del Sistema

> Este documento contiene los acrónimos y conceptos técnicos transversales que aplican a todos los dominios y microservicios del proyecto de migración a AWS.

---

## 1. Siglas y Abreviaturas Transversales

| Sigla / Término | Significado Completo | Definición en el Proyecto |
| :--- | :--- | :--- |
| **AWS** | Amazon Web Services | Nube pública destino de la arquitectura To-Be |
| **BSS** | Business Support System | Capa de servicios de soporte al negocio, clientes y operaciones |
| **MS-CON** | Microservicio de Conexión | Conector de integración (gRPC / Kafka / Legados) |
| **MS-BSS** | Microservicio de Negocio | Microservicio Spring Boot 3 con lógica de dominio |
| **HU / US** | Historia de Usuario | Unidad de entrega de valor funcional o técnica |
| **BDD** | Behavior-Driven Development | Desarrollo guiado por comportamiento con sintaxis Gherkin |
| **RN** | Regla de Negocio | Condición funcional obligatoria |
| **MSG** | Mensaje del Sistema | Mensaje tipificado (éxito, error, confirmación) |
| **DoR** | Definition of Ready | Criterios para considerar una historia lista para desarrollo |
| **DoD** | Definition of Done | Criterios para considerar una historia terminada y entregada |
| **DLT** | Dead Letter Topic | Tópico Kafka de descarte y reintento de mensajes fallidos |
| **JWT** | JSON Web Token | Token de autenticación transmitido en cabecera `Authorization` |
| **MSK** | Amazon Managed Streaming for Apache Kafka | Broker de eventos administrado en AWS |
| **HubLean** | Plataforma Hub Lean | Sistema / Portal objetivo para la orquestación del flujo de obras |
| **Hamlin / Jablin / Happing** | Plan de Obras (Sistema As-Is) | Alias / nombres informales con los que el equipo denomina al sistema actual Plan de Obras (el cual alberga los 4 módulos de gestión de obras) |
| **GETEC** | Gestión Económica | Área responsable de emisión y atención de Órdenes de Compra (OC) y certificaciones |
| **EECC** | Empresa Colaboradora | Empresa subcontratada para cotización, diseño y ejecución en campo |
| **SAP** | SAP (ERP) | Sistema ERP corporativo para registro económico-contable |
| **RPA** | Robotic Process Automation | Automatizaciones que interconectan HubLean, GETEC y SAP para transacciones |
| **OC / PO** | Orden de Compra / Purchase Order | Documento comercial y de compromiso financiero con proveedores |
| **VR** | Vale de Reserva | Solicitud y autorización de reserva de materiales de almacén |
| **CL** | Carta / Código de Liquidación | Documento formal de liquidación técnica presentado por la EECC |
| **MDF** | Main Distribution Frame / Nodo | Central o nodo físico principal asociado a una ubicación geográfica |
| **SISEGO** | Sistema de Seguimiento de Gestión de Obras | Plataforma corporativa de gestión de proyectos y clientes B2B |
| **Web SMART** | Portal Web de Factibilidad y Pedidos | Interfaz comercial/técnica para ingreso y seguimiento de órdenes especiales |
| **SIROPE** | Sistema de Redes Ópticas y Planta Externa | Plataforma de inventario y provisión mayorista de fibra óptica |
| **P.E.S.** | Programación de Ejecución de Sitio | Asignación de fecha hito obligatoria en el saneamiento y alta de un sitio |
| **FVT / TSS** | Factibilidad Técnica / Technical Site Survey | Levantamiento técnico y topográfico preliminar del sitio |
| **ATP** | Acceptance Test Procedure | Protocolo y acta de pruebas de aceptación técnica de la obra |
| **LPE** | Licencia de Planta Externa | Permiso municipal y estatal para rotura de vías o intervención física |
| **Reporte AC/DC** | Reporte Eléctrico AC/DC | Estudio técnico de acometida, transformadores y energía de respaldo |
| **Torrero** | Operador de Infraestructura Pasiva | Empresa dueña o arrendadora de torres e infraestructura de soporte |

---

## 2. Catálogo de Dominios de Negocio

Las reglas específicas de cada dominio de negocio se encuentran descentralizadas en sus respectivos archivos:

* 🏛️ **Dominio Sites Inventory (`sites_inventory`):** [`dominios/sites_inventory.md`](dominios/sites_inventory.md) (Reglas `RN-SIT-XXX` y Mensajes `MSG-SIT-XXX` de inventario, B&S y baja de sitios)
* 🌐 **Dominio Fija (`fija`):** [`dominios/fija.md`](dominios/fija.md) (Reglas `RN-FIJ-XXX` y Mensajes `MSG-FIJ-XXX`)
* ⚙️ **Dominio Más Despliegue (`mas_despliegue`):** [`dominios/mas_despliegue.md`](dominios/mas_despliegue.md) (Reglas `RN-MAS-XXX` y Mensajes `MSG-MAS-XXX` de obras +Despliegue / Plan Obra 2.1)
* 🛰️ **Dominio Pangeaco (`pangeaco`):** [`dominios/pangeaco.md`](dominios/pangeaco.md) (Reglas `RN-PAN-XXX` y Mensajes `MSG-PAN-XXX`)
* 🎫 **Dominio Ticketera (`ticketera`):** [`dominios/ticketera.md`](dominios/ticketera.md) (Reglas `RN-TIC-XXX` y Mensajes `MSG-TIC-XXX`)
* 👥 **Módulo Transversal Usuarios (`usuarios`):** [`dominios/usuarios.md`](dominios/usuarios.md) (Roles RBAC, Scopes OAuth2/JWT y políticas de identidad compartidas)

---

## 3. Catálogo de Flujos de Proceso Modelados

Los diagramas modulares de procesos en Mermaid se encuentran estructurados en `02_contexto/flujos/`:
* **Fija:** `02_contexto/flujos/fija/` (Planta Interna, Planta Externa, Rutas, Sisegos, Emergencias, Mayorista, Cableado de Edificios, OC Grupal, Obra Pública).
* **Más Despliegue:** `02_contexto/flujos/mas_despliegue/` (+Despliegue).
* **Sites Inventory:** `02_contexto/sites_inventory/flujos/` (Busqueda y saneamiento,Gestion de codigos unicos, Gestion de inventario de celdas, etc).

---

## 4. Términos Compartidos y Cross-Domain
* Consulte [`terminos-compartidos.md`](terminos-compartidos.md) para conceptos aplicables a múltiples dominios (ej: `Itemplan`, `Baremo`, `Jerarquía Madre/Hija`).
