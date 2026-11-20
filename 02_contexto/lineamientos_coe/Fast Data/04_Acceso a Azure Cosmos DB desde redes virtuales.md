---
title: "Acceso a Azure Cosmos DB desde redes virtuales"
module: "Fast Data"
source_html: "04.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Fast Data?](https://backstage.genesiswebapps.net/docs/default/component/fast-data/overview/what-is-fastdata/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/fast-data/overview/roadmap/)

---

# Acceso a Azure Cosmos DB desde redes virtuales[](04_Acceso%20a%20Azure%20Cosmos%20DB%20desde%20redes%20virtuales.md)

Fecha: 12-08-2024 14:50

# Configuración de Acceso a Azure Cosmos DB desde Redes Virtuales (VNet)[](04_Acceso%20a%20Azure%20Cosmos%20DB%20desde%20redes%20virtuales.md)

| **VERSIÓN** | **FECHA** | **DESCRIPCIÓN** | **RESPONSABLE** |
| --- | --- | --- | --- |
| **1.0** | **12/08/2024** | **Creación del documento** | **Mayron Curay** |

# 1. Descripción General[](04_Acceso%20a%20Azure%20Cosmos%20DB%20desde%20redes%20virtuales.md)

Azure Cosmos DB es una base de datos NoSQL distribuida globalmente que permite alta disponibilidad y baja latencia. Para mejorar la seguridad, se puede restringir el acceso a tu instancia de Cosmos DB para que solo las instancias dentro de redes virtuales específicas (VNet) puedan conectarse a ella. Esto se logra configurando las opciones de red y, opcionalmente, usando endpoints privados para proporcionar una capa adicional de seguridad.

# 2. Proposito[](04_Acceso%20a%20Azure%20Cosmos%20DB%20desde%20redes%20virtuales.md)

Puede configurar las cuentas de Azure Cosmos DB para permitir el acceso solo desde una subred específica de una red virtual de Azure. Para limitar el acceso a una cuenta de Azure Cosmos DB con conexiones desde una subred de una red virtual:

- Habilite el punto de conexión de servicio para Azure Cosmos DB para enviar la identidad de la subred y de la red virtual a Azure Cosmos DB.

- Agregue una regla en la cuenta de Azure Cosmos DB para especificar la subred como origen desde el cual se puede tener acceso a la cuenta.
