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
| **HubLean** | Framework Hub Lean | Plataforma de orquestación del flujo de obras y generación Docs-as-Code |
| **GETEC** | Gestión Económica | Área responsable de emisión y atención de Órdenes de Compra (OC) y certificaciones |
| **EECC** | Empresa Colaboradora | Empresa subcontratada para cotización, diseño y ejecución en campo |
| **SAP** | SAP (ERP) | Sistema ERP corporativo para registro económico-contable |
| **RPA** | Robotic Process Automation | Automatizaciones que interconectan HubLean, GETEC y SAP para transacciones |
| **OC / PO / VR** | Orden de Compra / Posición de Orden / Vale de Reserva | Términos comerciales y de logística de materiales |
| **MDF** | Main Distribution Frame / Nodo | Central o nodo asociado a una ubicación geográfica |
| **Infraestructura Cloud** | (AWS, Spring Boot, Angular, JWT, MSK) | Herramientas y frameworks aprobados para la plataforma objetivo |

---

## 2. Catálogo de Dominios de Negocio

Las reglas específicas de cada dominio de negocio se encuentran descentralizadas en sus respectivos archivos:

* 🏛️ **Dominio Site:** [`dominios/site.md`](dominios/site.md) (Reglas `RN-SIT-XXX` y Mensajes `MSG-SIT-XXX` de inventario y baja de sitios)
* 🌐 **Dominio Fija:** [`dominios/fija.md`](dominios/fija.md) (Reglas `RN-FIJ-XXX` y Mensajes `MSG-FIJ-XXX`)
* ⚙️ **Dominio Más Despliegue:** [`dominios/mas_despliegue.md`](dominios/mas_despliegue.md) (Reglas `RN-MAS-XXX` y Mensajes `MSG-MAS-XXX`)
* 🛰️ **Dominio Pangeaco:** [`dominios/pangeaco.md`](dominios/pangeaco.md) (Reglas `RN-PAN-XXX` y Mensajes `MSG-PAN-XXX`)
* 🎫 **Dominio Ticketera:** [`dominios/ticketera.md`](dominios/ticketera.md) (Reglas `RN-TIC-XXX` y Mensajes `MSG-TIC-XXX`)
* 👥 **Módulo Transversal Usuarios:** [`dominios/usuarios.md`](dominios/usuarios.md) (Roles RBAC, Scopes OAuth2/JWT y políticas de identidad compartidas)

## 3. Términos Compartidos y Cross-Domain
* Consulte [`terminos-compartidos.md`](terminos-compartidos.md) para términos aplicables a múltiples dominios (ej: `Itemplan`, `Partida`).
