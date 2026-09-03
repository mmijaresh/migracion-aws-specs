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

---

## 2. Catálogo de Dominios de Negocio

Las reglas específicas de cada dominio de negocio se encuentran descentralizadas en sus respectivos archivos:

* 🏛️ **Dominio Site:** [`dominios/site.md`](dominios/site.md) (Reglas `RN-SIT-XXX` y Mensajes `MSG-XXX` de inventario y baja de sitios)
