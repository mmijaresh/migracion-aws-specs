---
title: "Tecnologías Serverless, Casos de uso y requerimientos base"
module: "Plataforma"
source_html: "38.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

# Tecnologías Serverless, Casos de uso y requerimientos base[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

## TEC-4663[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

## 08/07/2024[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

**Versión 0.0.1**  

## HISTORIAL DE REVISIONES[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

| FECHA | VERSIÓN | DESCRIPCIÓN | AUTOR |
| --- | --- | --- | --- |
| 08/07/2024 | 0.0.1 | TEC-4663-Tecnologias Serverless, Casos de uso y requerimientos base. | Carmen Leydi Gonzales Sulca |

## Desarrollo CA1[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

Identificar y documentar al menos tres tecnologías serverless disponibles en Azure, proporcionando una descripción detallada de cada una, incluyendo sus características, ventajas y limitaciones.

## **Azure Functions**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

Azure Functions es un servicio de computación sin servidor que permite a los desarrolladores ejecutar código en respuesta a eventos sin la necesidad de aprovisionar o administrar infraestructura de servidores. Es ideal para implementar tareas de corta duración, procesamiento de datos, automatización de flujos de trabajo, y otros escenarios que pueden beneficiarse de la ejecución basada en eventos.

### **Características**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Desencadenadores basados en eventos:**

  - **HTTP:** Permite que las funciones se ejecuten en respuesta a solicitudes HTTP.
  - **Temporizadores:** Ejecución programada basada en cron jobs.
  - **Colas:** Ejecución en respuesta a mensajes en colas como Azure Queue Storage o Service Bus.
  - **Eventos:** Responde a eventos de Azure Event Grid y otras fuentes.

2. **Lenguajes de programación soportados:**

  - **C#:** Ideal para desarrolladores .NET.
  - **JavaScript:** Soporte para Node.js.
  - **Python:** Ideal para scripts y automatización.
  - **Java:** Para aplicaciones empresariales.
  - **PowerShell:** Para automatización y scripting.
  - **TypeScript:** Para aplicaciones basadas en JavaScript con tipado estático.

3. **Integración con otros servicios de Azure:**

  - **Azure Storage:** Para almacenar datos, archivos y mensajes.
  - **Azure Cosmos DB:** Para almacenamiento de datos globalmente distribuido.
  - **Azure Event Hubs:** Para ingestión de eventos de alta escala.
  - **Azure Service Bus:** Para mensajería entre aplicaciones.
  - **Azure Logic Apps:** Para orquestar flujos de trabajo complejos.

4. **Escalabilidad automática:**

  - Escalado en función de la demanda sin configuración manual.
  - Paga solo por el tiempo de ejecución del código.

5. **Plan de consumo y plan premium:**

  - **Plan de consumo:** Escalabilidad automática y facturación basada en las ejecuciones y recursos utilizados.
  - **Plan Premium:** Instancias pre-provisionadas, sin arranque en frío y con conectividad VNET.

### **Ventajas**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Costo-efectividad:**

  - Solo se paga por el tiempo de ejecución del código.
  - Primeras 1,000,000 ejecuciones por mes son gratuitas en el plan de consumo.

2. **Escalabilidad:**

  - Escalabilidad automática en función de la demanda, sin necesidad de intervención manual.
  - Adecuado para cargas de trabajo fluctuantes.

3. **Productividad del desarrollador:**

  - Soporte para múltiples lenguajes de programación.
  - Integración con herramientas de desarrollo como Visual Studio y Visual Studio Code.

4. **Integración nativa con otros servicios de Azure:**

  - Facilita la construcción de soluciones completas utilizando otros servicios de Azure.

### **Limitaciones**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Tiempo de ejecución limitado:**

  - En el plan de consumo, las funciones están limitadas a 5 minutos de ejecución. Esto se puede extender a 10 minutos cambiando la configuración, pero sigue siendo una limitación.

2. **Arranque en frío:**

  - En el plan de consumo, las funciones pueden experimentar una latencia inicial (arranque en frío) cuando no han sido utilizadas recientemente. Esto se puede mitigar utilizando el plan Premium.

3. **Restricciones de recursos:**

  - Limitaciones en el uso de memoria y CPU en el plan de consumo.
  - Para cargas de trabajo intensivas en recursos, es posible que sea necesario considerar el plan Premium o soluciones alternativas.

4. **Complejidad en la gestión de dependencias:**

  - Las funciones pueden necesitar la gestión de múltiples dependencias, lo que puede aumentar la complejidad del desarrollo y la implementación.

### **Ejemplos de Uso**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Procesamiento de datos:**

  - Utilizar Azure Functions para procesar datos en tiempo real desde un flujo de datos de Azure Event Hubs y almacenar los resultados en Azure Cosmos DB.

2. **Automatización de tareas:**

  - Implementar una función que se ejecute en un horario específico utilizando un temporizador para automatizar tareas como el envío de reportes diarios.

3. **Integración de aplicaciones:**

  - Utilizar Azure Functions para integrar diferentes sistemas y aplicaciones, por ejemplo, procesar mensajes en una cola de Azure Service Bus y actualizar una base de datos SQL.

```
```

```
```

| 1 | ![](../../../assets/guideline/miscellaneous/serverless/serverless-tech/Imagen1.png) |
| --- | --- |

Esta arquitectura de referencia muestra una arquitectura sin servidor orientada a eventos que ingiere un flujo de datos, procesa los datos y escribe los resultados en una base de datos de back-end. 

En este ejemplo, el componente **Azure Functions** es una opción de proceso sin servidor. Utiliza un modelo orientado a eventos, en el que un desencadenador invoca un fragmento de código (una función). En esta arquitectura, cuando los eventos llegan a **Event Hubs**, desencadenan una función que procesa los eventos y escribe los resultados en el almacenamiento.

[Referencia](https://learn.microsoft.com/es-mx/azure/architecture/reference-architectures/serverless/event-processing)

### **Planes**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

Azure Functions ofrece dos planes de precios principales: **Consumption** y **Premium**. A continuación, se detallan los precios considerando ejecuciones por millones de registros.

#### **Precios de planes**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

#### **Consumption Plan**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

- **Descripción:** Pagas solo por el tiempo de ejecución de tus funciones y los recursos consumidos.
- **Costo:**

  - **Ejecuciones:** $0.000016 por ejecución.
  - **Tiempo de Ejecución:** $0.000016 por GB-s.
  - **Memoria:** $0.000016 por GB de memoria por segundo.
  - **Gratis:** Primeras 1,000,000 ejecuciones y 400,000 GB-s de ejecución gratis cada mes.

| **Parámetro** | **Ejemplo 1** | **Ejemplo 2** |
| --- | --- | --- |
| **Plan** | Consumption | Consumption |
| **Memory Size** | 1536 MB (1.5 GB) | 768 MB (0.75 GB) |
| **Execution Time** | 1000 ms (1 segundo) | 500 ms (0.5 segundos) |
| **Executions per Month** | 10,000,000 | 10,000,000 |
| **Support** | Basic (Incluido) | Basic (Incluido) |
| **Licensing Program** | Microsoft Customer Agreement (MCA) | Microsoft Customer Agreement (MCA) |
| **Costo por Ejecuciones** | $144 | $144 |
| **Costo por Memoria** | $233.6 | $53.6 |
| **Costo Total** | $377.6 | $197.6 |

#### **Premium Plan**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

- **Descripción:** Ideal para aplicaciones que requieren un rendimiento más predecible y escalabilidad avanzada.
- **Costo:**

  - Instancia Premium: $0.10 por vCPU-s y $0.0125 por GB-s.

##### Instancias[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

- **EP1:** 1 vCore(s), 3.5 GB RAM, 250 GB Storage
- **EP2:** 2 vCore(s), 7 GB RAM, 250 GB Storage
- **EP3:** 4 vCore(s), 14 GB RAM, 250 GB Storage

| Parámetro | EP1 (Pay as you go) | EP1 (1 año) | EP1 (3 años) | EP2 (Pay as you go) | EP2 (1 año) | EP2 (3 años) | EP3 (Pay as you go) | EP3 (1 año) | EP3 (3 años) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Instancia** | EP1 | EP1 | EP1 | EP2 | EP2 | EP2 | EP3 | EP3 | EP3 |
| **Número de Instancias** | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| **Costo Instancia** | $515.50 | $428.86 | $350.54 | $1,031.00 | $855.73 | $701.08 | $2,062.00 | $1,711.46 | $1,402.15 |
| **Support (Basic)** | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 |
| **Support (Developer)** | $29 | $29 | $29 | $29 | $29 | $29 | $29 | $29 | $29 |
| **Support (Standard)** | $100 | $100 | $100 | $100 | $100 | $100 | $100 | $100 | $100 |
| **Support (Professional Direct)** | $1,000 | $1,000 | $1,000 | $1,000 | $1,000 | $1,000 | $1,000 | $1,000 | $1,000 |
| **Costo Total (Basic)** | $515.50 | $428.86 | $350.54 | $1,031.00 | $855.73 | $701.08 | $2,062.00 | $1,711.46 | $1,402.15 |
| **Costo Total (Developer)** | $544.50 | $457.86 | $379.54 | $1,060.00 | $884.73 | $730.08 | $2,091.00 | $1,740.46 | $1,431.15 |
| **Costo Total (Standard)** | $615.50 | $528.86 | $450.54 | $1,131.00 | $955.73 | $801.08 | $2,162.00 | $1,811.46 | $1,502.15 |
| **Costo Total (Professional Direct)** | $1,515.50 | $1,428.86 | $1,350.54 | $2,031.00 | $1,855.73 | $1,701.08 | $3,062.00 | $2,711.46 | $2,402.15 |

**Cuadro de Resumen Costos Solo Plan**

| **Plan** | **Instancia** | **Número de Instancias** | **Costo Instancia (Pay as you go)** | **Costo Instancia (1 año)** | **Costo Instancia (3 años)** |
| --- | --- | --- | --- | --- | --- |
| **Premium** | EP1 | 1 | $515.50 | $428.86 | $350.54 |
| **Premium** | EP2 | 1 | $1,031.00 | $855.73 | $701.08 |
| **Premium** | EP3 | 1 | $2,062.00 | $1,711.46 | $1,402.15 |

## **Azure Logic Apps**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

Azure Logic Apps es una plataforma de integración basada en la nube que permite automatizar flujos de trabajo empresariales y orquestar procesos comerciales entre servicios y aplicaciones. Es una solución serverless que facilita la creación de flujos de trabajo que integran múltiples servicios de Azure y terceros sin necesidad de escribir mucho código.

### **Características**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Conectores Predefinidos:**

  - **Amplia Gama de Conectores:** Incluye conectores para servicios de Azure (como Azure Functions, Azure Storage, y Cosmos DB) y aplicaciones de terceros (como Office 365, Salesforce, y SAP).
  - **Soporte para Protocolos:** HTTP, FTP, SFTP, SOAP, y más.

2. **Desencadenadores y Acciones:**

  - **Desencadenadores:** Inician un flujo de trabajo en respuesta a eventos como la recepción de un correo electrónico, la creación de un registro en una base de datos, o un evento en una cola.
  - **Acciones:** Realizan operaciones como enviar correos electrónicos, actualizar registros de bases de datos, o llamar a APIs externas.

3. **Diseñador Visual:**

  - **Interfaz de Arrastrar y Soltar:** Permite crear y configurar flujos de trabajo complejos de manera visual.
  - **Depuración y Monitoreo:** Herramientas integradas para probar, depurar y monitorear los flujos de trabajo.

4. **Integración con DevOps:**

  - **CI/CD:** Integración con Azure DevOps y GitHub para implementar flujos de trabajo de integración y entrega continua.

### **Ventajas**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Reducción de la Complejidad:**

  - Facilita la creación de flujos de trabajo de integración sin necesidad de escribir mucho código.
  - Conectores predefinidos reducen la necesidad de desarrollo personalizado.

2. **Escalabilidad y Disponibilidad:**

  - Escalabilidad automática basada en la demanda.
  - Alta disponibilidad garantizada por la infraestructura de Azure.

3. **Productividad:**

  - Diseñador visual intuitivo acelera el desarrollo de flujos de trabajo.
  - Amplia gama de conectores simplifica la integración con múltiples servicios y aplicaciones.

4. **Costos:**

  - Modelo de precios basado en el consumo, lo que significa que solo se paga por lo que se utiliza.
  - Primeras 4,000 acciones estándar por mes son gratuitas.

### **Limitaciones**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Costo de Acciones Premium:**

  - Las acciones que utilizan conectores premium (como Salesforce o SAP) tienen un costo adicional.
  - Los costos pueden aumentar rápidamente con el uso intensivo de conectores premium.

2. **Latencia:**

  - Los flujos de trabajo pueden experimentar latencia, especialmente cuando integran múltiples servicios y aplicaciones.

3. **Límites de Ejecución:**

  - Existen límites en el número de acciones y ejecuciones simultáneas que pueden impactar el rendimiento en escenarios de alta demanda.

4. **Depuración Compleja:**

  - La depuración de flujos de trabajo complejos puede ser difícil, especialmente cuando involucran múltiples servicios y dependencias.

### **Ejemplos de Uso**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Automatización de Procesos Empresariales:**

  - Automatizar la creación de facturas en un sistema ERP cuando se reciben pedidos en un sistema CRM.

2. **Integración de Aplicaciones:**

  - Sincronizar datos entre Salesforce y una base de datos SQL en Azure para mantener la coherencia de la información de clientes.

3. **Orquestación de Servicios:**

  - 

Crear un flujo de trabajo que coordina la ejecución de varias Azure Functions en respuesta a eventos de Azure Event Grid.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/serverless/serverless-tech/Imagen2.png)

En el diagrama de ejemplo:

- API Management acepta llamadas API en forma de solicitudes HTTP.
- API Management enruta de manera segura las solicitudes HTTP a Logic Apps.
- Cada solicitud HTTP activa una ejecución en Logic Apps:
- Logic Apps utiliza parámetros de plantilla seguros para recuperar credenciales de base de datos de Azure Key Vault. Logic Apps utiliza la Seguridad de la Capa de Transporte (TLS) para enviar las credenciales de la base de datos y una instrucción de base de datos al gateway de datos local. El gateway de datos local se conecta a una base de datos SQL Server para ejecutar la instrucción.
- SQL Server almacena los datos y los pone a disposición de las aplicaciones que los usuarios acceden.
- Azure Monitor recopila información sobre los eventos y el rendimiento de Logic Apps.

### **Planes**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

Azure Logic Apps ofrece dos planes de precios principales: Standard y Consumption. A continuación, considerando ejecuciones por millones de registros.

### **Precios de Planes**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

### **Consumption Plan**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

- **Descripción**: Pagas solo por el número de ejecuciones y las acciones realizadas dentro de las Logic Apps.
- **Costo**:

  - **Acciones y Conectores**: $0.000025 por acción ejecutada y conector estándar.
  - **Conectores Empresariales**: $0.001 por acción de conector empresarial.
  - **Gratis**: Primeras 4,000 acciones estándar gratis cada mes.

- **Tiers:**

  - Premium
  - Developer

**Ejemplos**

**Escenario 1: Tier Premium**

**Configuración**:

- **Acciones Estándar por Mes**: 5,000,000
- **Conectores Empresariales por Mes**: 1,000,000
- **Support**: Basic (Included)

**Escenario 2: Tier Developer**

**Configuración**:

- **Acciones Estándar por Mes**: 2,000,000
- **Conectores Empresariales por Mes**: 500,000
- **Support**: Basic (Included)

**Costos de Soporte**

- **Basic (Incluido)**: $0
- **Developer**: $29 por mes
- **Standard**: $100 por mes
- **Professional Direct**: $1,000 por mes

**Cuadro Resumen costos con soporte**

| **Parámetro** | **Premium (sin soporte)** | **Premium (con Developer)** | **Premium (con Standard)** | **Premium (con Professional)** | **Developer (sin soporte)** | **Developer (con Developer)** | **Developer (con Standard)** | **Developer (con Professional)** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Acciones Estándar** | 5,000,000 | 5,000,000 | 5,000,000 | 5,000,000 | 2,000,000 | 2,000,000 | 2,000,000 | 2,000,000 |
| **Conectores Empresariales** | 1,000,000 | 1,000,000 | 1,000,000 | 1,000,000 | 500,000 | 500,000 | 500,000 | 500,000 |
| **Costo Acciones** | $124.90 | $124.90 | $124.90 | $124.90 | $49.90 | $49.90 | $49.90 | $49.90 |
| **Costo Conectores** | $1,000 | $1,000 | $1,000 | $1,000 | $500 | $500 | $500 | $500 |
| **Soporte (Basic)** | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 |
| **Soporte (Developer)** | - | $29 | - | - | - | $29 | - | - |
| **Soporte (Standard)** | - | - | $100 | - | - | - | $100 | - |
| **Soporte (Professional Direct)** | - | - | - | $1,000 | - | - | - | $1,000 |
| **Costo Total** | $1,124.90 | $1,153.90 | $1,224.90 | $2,124.90 | $549.90 | $578.90 | $649.90 | $1,549.90 |

**Cuadro Resumen de Costos Solo (sin soporte)**

| **Tier** | **Acciones Estándar** | **Conectores Empresariales** | **Costo Acciones** | **Costo Conectores** | **Costo Total** |
| --- | --- | --- | --- | --- | --- |
| **Premium** | 5,000,000 | 1,000,000 | $124.90 | $1,000 | $1,124.90 |
| **Developer** | 2,000,000 | 500,000 | $49.90 | $500 | $549.90 |

#### **Standard Plan**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

- **Descripción**: Tarifas planas para la ejecución de aplicaciones lógicas, con precios basados en el consumo de recursos (vCPU y memoria).
- **Costo**:

  - **Instancia Standard**: $0.10 por vCPU-s y $0.0125 por GB-s.

    - Instancias:

      - WS1: 1 vCore, 3.5 GB RAM, 250 GB Storage
      - WS2: 2 vCores, 7 GB RAM, 250 GB Storage
      - WS3: 4 vCores, 14 GB RAM, 250 GB Storage

  - **Acciones y Conectores**: Incluidas en el costo de las instancias.
  - **Tiers:**

    - Premium
    - Developer

  - **Integration Service Environment:**

    - Premium: $7.21 por hora por unidad, $3.61 por hora por unidad escalada.

  - **Integration Accounts:**

    - Standard: $1.37 por hora.
    - Basic: $0.41 por hora.

**Ejemplos** 

**Escenario 1: Instancia WS1**

**Configuración**:

- **Instancia**: WS1 (1 vCore, 3.5 GB RAM)
- **Tier**: Premium
- **Número de Instancias**: 1
- **Connectors por Mes**: 1,000,000
- **Enterprise Connectors por Mes**: 100,000
- **Integration Service Environment**: 1 unidad
- **Integration Accounts**: 1 Standard, 1 Basic
- **Support**: Basic (Included)

**Escenario 2: Instancia WS2**

**Configuración**:

- **Instancia**: WS2 (2 vCores, 7 GB RAM)
- **Tier**: Developer
- **Número de Instancias**: 1
- **Connectors por Mes**: 500,000
- **Enterprise Connectors por Mes**: 50,000
- **Integration Service Environment**: 1 unidad
- **Integration Accounts**: 1 Standard, 1 Basic
- **Support**: Developer

**Costos de Soporte**

- **Basic (Incluido)**: $0
- **Developer**: $29 por mes
- **Standard**: $100 por mes
- **Professional Direct**: $1,000 por mes

**Cuadro Resumen costos con soporte**

| **Parámetro** | **WS1 (Premium)** | **WS1 (Developer)** | **WS2 (Premium)** | **WS2 (Developer)** | **WS3 (Premium)** | **WS3 (Developer)** |
| --- | --- | --- | --- | --- | --- | --- |
| **Instancia** | $180.97 | $180.97 | $361.94 | $361.94 | $723.88 | $723.88 |
| **Connectors** | $125 | $125 | $62.50 | $62.50 | $125 | $125 |
| **Enterprise Connectors** | $100 | $100 | $50 | $50 | $100 | $100 |
| **Integration Service Env** | $5,263.30 | $2,635.30 | $5,263.30 | $2,635.30 | $5,263.30 | $2,635.30 |
| **Integration Accounts** | $1,299.40 | $1,299.40 | $1,299.40 | $1,299.40 | $1,299.40 | $1,299.40 |
| **Support (Basic)** | $0 | $0 | $0 | $0 | $0 | $0 |
| **Support (Developer)** | - | $29 | - | $29 | - | $29 |
| **Support (Standard)** | - | - | - | - | - | - |
| **Support (Professional)** | - | - | - | - | - | - |
| **Costo Total (Basic)** | $6,968.67 | $4,409.14 | $7,137.14 | $4,479.14 | $7,611.58 | $4,883.58 |
| **Costo Total (Developer)** | - | $4,438.14 | - | $4,508.14 | - | $4,912.58 |

**Cuadro Resumen costos sin soporte**

| **Plan** | **Instancia** | **Tier** | **Conectores** | **Enterprise Connectors** | **ISE (Premium)** | **ISE (Developer)** | **Standard IA** | **Basic IA** | **Costo Total** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Standard** | WS1 | Premium | $125 | $100 | $5,263.30 | - | $1,000.10 | $299.30 | $6,968.67 |
| **Standard** | WS1 | Developer | $125 | $100 | - | $2,635.30 | $1,000.10 | $299.30 | $4,409.14 |
| **Standard** | WS2 | Premium | $62.50 | $50 | $5,263.30 | - | $1,000.10 | $299.30 | $7,137.14 |
| **Standard** | WS2 | Developer | $62.50 | $50 | - | $2,635.30 | $1,000.10 | $299.30 | $4,479.14 |
| **Standard** | WS3 | Premium | $125 | $100 | $5,263.30 | - | $1,000.10 | $299.30 | $7,611.58 |
| **Standard** | WS3 | Developer | $125 | $100 | - | $2,635.30 | $1,000.10 | $299.30 | $4,883.58 |

## **Azure Event Grid**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

Azure Event Grid es un servicio de enrutamiento de eventos totalmente administrado que permite a las aplicaciones reaccionar a eventos en casi tiempo real. Actúa como un sistema de distribución de eventos que permite la construcción de aplicaciones orientadas a eventos y desacopladas, facilitando la integración entre varios servicios de Azure y aplicaciones de terceros.

### **Características**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Modelo de Publicación-Suscripción:**

  - **Publicadores de Eventos:** Cualquier servicio que genere eventos. Ejemplos incluyen Azure Blob Storage, Azure Functions, y aplicaciones personalizadas.
  - **Suscriptores de Eventos:** Servicios o aplicaciones que reaccionan a eventos. Ejemplos incluyen Azure Functions, Logic Apps, y Webhooks.

2. **Tipos de Eventos:**

  - **Eventos del Sistema:** Eventos generados por servicios de Azure, como la creación de blobs en Azure Storage o inserciones de datos en Azure Cosmos DB.
  - **Eventos Personalizados:** Eventos generados por aplicaciones y servicios personalizados.

3. **Entrega de Eventos:**

  - **Baja Latencia:** Entrega de eventos con baja latencia, garantizando la rapidez en la respuesta de las aplicaciones.
  - **Fiabilidad:** Garantiza la entrega de eventos mediante la reintentos automáticos en caso de fallos.

4. **Escalabilidad Automática:**

  - Diseñado para escalar automáticamente según la carga de eventos, sin necesidad de configuración manual.

5. **Integración con Otros Servicios de Azure:**

  - **Azure Functions:** Para ejecutar código en respuesta a eventos.
  - **Azure Logic Apps:** Para orquestar flujos de trabajo en respuesta a eventos.
  - **Azure Service Bus y Event Hubs:** Para escenarios de mensajería avanzada y transmisión de datos.

### **Ventajas**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Desacoplamiento de Aplicaciones:**

  - Permite construir aplicaciones desacopladas que reaccionan a eventos, mejorando la modularidad y la mantenibilidad del código.

2. **Escalabilidad y Disponibilidad:**

  - Escalabilidad automática para manejar grandes volúmenes de eventos.
  - Alta disponibilidad garantizada por la infraestructura de Azure.

3. **Costo-efectividad:**

  - Pago por evento publicado y entregado, lo que reduce los costos operativos.

4. **Integración Sencilla:**

  - Fácil integración con servicios de Azure y aplicaciones personalizadas mediante webhooks.

### **Limitaciones**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Costo de Eventos Altos:**

  - Los costos pueden aumentar significativamente con un alto volumen de eventos, aunque es más costo-efectivo en comparación con otros enfoques de integración.

2. **Latencia de Red:**

  - La latencia de entrega de eventos puede ser afectada por la latencia de red, especialmente en escenarios de eventos de gran volumen o cuando los suscriptores están en diferentes regiones.

3. **Dependencia de Azure:**

  - Aunque se puede integrar con servicios de terceros, Event Grid está optimizado para servicios de Azure, lo que puede ser una limitación para algunas aplicaciones híbridas o multi-nube.

### **Ejemplos de Uso**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Notificación de Cambios en Almacenamiento:**

  - Enviar notificaciones en tiempo real a Azure Functions cuando se crean, actualizan o eliminan blobs en Azure Storage.

2. **Procesamiento de Eventos de IoT:**

  - Reaccionar a eventos de dispositivos IoT mediante Azure IoT Hub y procesar los datos en tiempo real utilizando Azure Functions.

3. **Automatización de Tareas:**

  - Orquestar flujos de trabajo de Logic Apps en respuesta a eventos como la creación de registros en bases de datos o la recepción de correos electrónicos.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/serverless/serverless-tech/Imagen3.png)

Ejemplo: Eventos de Empleados es un Tópico de Event Grid al cual la aplicación de RRHH puede enviar mensajes. Esto incluye eventos para nuevos empleados y empleados que se retiran de la organización. Cada mensaje contiene información sobre el empleado, su departamento y el tipo de evento.  Para ello, se aprovisiona un Tópico de Event Grid. Esto proporcionará un punto final para publicar eventos personalizados desde la aplicación de RRHH. El nombre del tópico debe ser único en la región, ya que es un servicio accesible públicamente en Azure. La ubicación también debe estar en una región que tenga disponible el servicio de Event Grid. Normalmente se opta por la ubicación westus2 o consulto la lista de servicios proporcionados en cada región de Azure.

```
```

```
```

| 1 2 3 | az eventgrid topic create --name <topic-name> \ --location <location> \ --resource-group <resource group name> |
| --- | --- |

Resultado:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 | { "endpoint": "https://<topic name>.westus2-1.eventgrid.azure.net/api/events", "id": "/subscriptions/xxxx-xxx-xx-xxx-xx/resourceGroups/eventgridsolution-rg/providers/Microsoft.EventGrid/topics/<topic name>", "location": "westus2", "name": "<topic name>", "provisioningState": "Succeeded", "resourceGroup": "eventgridsolution-rg", "tags": null, "type": "Microsoft.EventGrid/topics" } |
| --- | --- |

*Referencia: [https://learn.microsoft.com/en-us/archive/msdn-magazine/2018/february/azure-event-driven-architecture-in-the-cloud-with-azure-event-grid*](https://learn.microsoft.com/en-us/archive/msdn-magazine/2018/february/azure-event-driven-architecture-in-the-cloud-with-azure-event-grid)*

### **Planes**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

Azure Event Grid ofrece dos niveles de precios: **Basic** y **Standard**. A continuación, considerando operaciones por millones de registros.

### **Precios de Planes**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

### **Basic Plan**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

- **Descripción**: Ideal para aplicaciones que requieren una baja latencia y alta fiabilidad de entrega de eventos.
- **Costo**:

  - **Operaciones**: $0.60 por millón de operaciones.
  - **Gratis**: Primeras 100,000 operaciones gratis cada mes.

**Ejemplo**

**Configuración:**
- Operations per Month: 1,000,000
- Support: Basic (Included)

**Costos de Soporte**
- Support:
- Basic (Incluido): $0
- Developer: $29 por mes
- Standard: $100 por mes
- Professional Direct: $1,000 por mes

**Cuadro de resumen costos total**

| **Parámetro** | **Basic (sin soporte)** | **Basic (con Developer)** | **Basic (con Standard)** | **Basic (con Professional)** |
| --- | --- | --- | --- | --- |
| **Operaciones** | 1,000,000 | 1,000,000 | 1,000,000 | 1,000,000 |
| **Costo Operaciones** | $0.54 | $0.54 | $0.54 | $0.54 |
| **Soporte (Basic)** | $0 | $0 | $0 | $0 |
| **Soporte (Developer)** | - | $29 | - | - |
| **Soporte (Standard)** | - | - | $100 | - |
| **Soporte (Professional)** | - | - | - | $1,000 |
| **Costo Total** | $0.54 | $29.54 | $100.54 | $1,000.54 |

**Cuadro de resumen costos sin soporte.**

| **Plan** | **Operaciones** | **Costo por Operación** | **Costo Total** |
| --- | --- | --- | --- |
| **Basic** | 100,000 | Gratis | Gratis |
| **Basic** | 1,000,000 | $0.60 / millón | $0.54 |

### **Standard Plan**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

- **Descripción**: Incluye todas las características del nivel Basic, más soporte para eventos avanzados y suscripciones.
- **Costo**:

  - Throughput Units: $0.40 por unidad de capacidad por hora.
  - Event Operations: Primer millón de operaciones gratis, luego $0.30 por millón de operaciones.
  - MQTT Operations: Primer millón de operaciones gratis, luego $0.30 por millón de operaciones.

**Ejemplo** 

**Configuración**:

- **Throughput Units**: 2
- **Horas por Mes**: 730
- **Event Operations**: 50,000,000
- **MQTT Operations**: 25,000,000
- **Support**: Developer
- **Dev/Test Pricing**: Incluido

**Cuadro Resumen Costos** 

| Parámetro | Standard (sin soporte) | Standard (con Developer) | Standard (con Standard) | Standard (con Professional) |
| --- | --- | --- | --- | --- |
| **Throughput Units** | $584 | $584 | $584 | $584 |
| **Event Operations** | $14.70 | $14.70 | $14.70 | $14.70 |
| **MQTT Operations** | $7.20 | $7.20 | $7.20 | $7.20 |
| **Soporte (Basic)** | $0 | $0 | $0 | $0 |
| **Soporte (Developer)** | - | $29 | - | - |
| **Soporte (Standard)** | - | - | $100 | - |
| **Soporte (Professional)** | - | - | - | $1,000 |
| **Costo Total** | $605.90 | $634.90 | $705.90 | $1,605.90 |

## **Azure Key Vault**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

Azure Key Vault es un servicio de administración de secretos, claves y certificados que ayuda a mejorar la seguridad de las aplicaciones mediante la centralización y la protección de la información confidencial. Como un servicio serverless, Azure Key Vault facilita la gestión de credenciales y datos sensibles sin necesidad de gestionar infraestructura.

### **Características**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Almacenamiento y Gestión de Secretos:**

  - **Secretos:** Almacena y administra información confidencial, como contraseñas, tokens de API y otros datos sensibles.
  - **Claves:** Administra claves criptográficas utilizadas para cifrado, descifrado, y firmas digitales.
  - **Certificados:** Administra certificados SSL/TLS y permite la automatización de su renovación.

2. **Integración con Azure Services:**

  - **Azure Functions:** Las funciones pueden acceder a secretos almacenados en Key Vault para mejorar la seguridad de las aplicaciones serverless.
  - **Azure Logic Apps:** Automatiza flujos de trabajo que requieren acceso a secretos seguros.

3. **Seguridad y Control de Acceso:**

  - **Control de Acceso Basado en Roles (RBAC):** Gestiona quién tiene acceso a los datos sensibles mediante políticas granulares.
  - **Autenticación y Autorización:** Utiliza Azure Active Directory (AAD) para autenticar y autorizar el acceso a los recursos del Key Vault.

4. **Auditoría y Monitoreo:**

  - **Azure Monitor y Azure Security Center:** Ofrecen visibilidad y monitoreo de accesos y operaciones en Key Vault, facilitando el cumplimiento y la seguridad.

### **Ventajas**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Seguridad Mejorada:**

  - Centraliza la gestión de secretos, reduciendo el riesgo de exposición de datos sensibles.
  - Utiliza hardware de seguridad (HSM) para proteger las claves criptográficas.

2. **Automatización y Gestión Eficiente:**

  - Facilita la rotación automática de certificados y secretos, asegurando que siempre se utilicen credenciales actualizadas.

3. **Escalabilidad y Alta Disponibilidad:**

  - Proporciona escalabilidad automática para manejar cargas variables sin necesidad de intervención manual.
  - Alta disponibilidad garantizada por la infraestructura de Azure.

4. **Integración Sencilla:**

  - Fácil integración con otros servicios de Azure y aplicaciones personalizadas mediante API REST y SDKs.

### **Limitaciones**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Costo Adicional:**

  - Las operaciones de Key Vault, como el almacenamiento de secretos y las solicitudes de recuperación, tienen costos asociados que pueden acumularse con el uso intensivo.

2. **Latencia:**

  - Las operaciones de acceso a secretos pueden introducir latencia adicional en las aplicaciones, especialmente en escenarios de alta demanda.

3. **Dependencia de la Infraestructura de Azure:**

  - Aunque ofrece integración con múltiples servicios, Azure Key Vault está optimizado para su uso dentro del ecosistema de Azure, lo que puede limitar su aplicabilidad en entornos híbridos o multi-nube.

### **Ejemplos de Uso**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Gestión de Credenciales:**

  - Almacenar y acceder de forma segura a credenciales de base de datos y tokens de API en aplicaciones serverless usando Azure Functions.

2. **Protección de Claves Criptográficas:**

  - Utilizar claves almacenadas en Key Vault para cifrar y descifrar datos en aplicaciones y servicios.

3. **Automatización de Certificados:**

  - Configurar Azure Logic Apps para automatizar la renovación y despliegue de certificados SSL/TLS.

Ejemplo:

```
```

```
```

| 1 2 3 4 5 6 | builder.Services.AddSingleton<IDocumentClient>(ctx => { var config = ctx.GetService<IConfiguration>(); var cosmosDBEndpoint = config.GetValue<string>("CosmosDBEndpoint"); var cosmosDBKey = config.GetValue<string>("CosmosDBKey"); return new DocumentClient(new Uri(cosmosDBEndpoint), cosmosDBKey); }); |
| --- | --- |

### **Planes**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

Azure Key Vault ofrece costos diferentes según el tipo de operaciones y el plan seleccionado (Standard o Premium).

#### **Precios de Planes**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

##### **Operaciones Standard y Premium**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

```
```

```
```

| 1 2 3 4 5 | - Operaciones Standard: $0.03 por 10,000 operaciones. - Operaciones Avanzadas: $0.15 por 10,000 operaciones. - Renovaciones de Certificados: $3.00 por renovación. - HSM Protected Keys (Premium): $1.00 por llave. - Managed HSM Pools: $3.20 por hora por HSM pool. |
| --- | --- |

**Ejemplo** 

**Escenario 1: Operaciones Standard (Precios Normales)**

**Configuración:**

- Operations per Month: 1,000,000
- Advanced Operations per Month: 500,000
- Certificate Renewals per Month: 100
- HSM Protected Keys: 1,000
- Managed HSM Pools: 2 HSM Pools
- Horas por Mes: 730 (equivalente a 24 horas por 30.42 días)
- Support: Basic (Included)

**Escenario 2: Operaciones Premium con Dev/Test Pricing**

**Configuración:**

- Operations per Month: 2,000,000
- Advanced Operations per Month: 1,000,000
- Certificate Renewals per Month: 200
- HSM Protected Keys: 2,000
- Managed HSM Pools: 3 HSM Pools
- Horas por Mes: 730
- Support: Developer

**Costos de Soporte**

- Basic (Incluido): $0
- Developer: $29 por mes
- Standard: $100 por mes
- Professional Direct: $1,000 por mes

**Cuadro Resumen de Costos Total**

| Parámetro | Standard (sin soporte) | Standard (con Developer) | Standard (con Standard) | Standard (con Professional) |
| --- | --- | --- | --- | --- |
| **Operaciones Standard** | $3 | $3 | $3 | $3 |
| **Operaciones Avanzadas** | $7.50 | $7.50 | $7.50 | $7.50 |
| **Renovaciones de Certificados** | $300 | $300 | $300 | $300 |
| **HSM Protected Keys** | $1,000 | $1,000 | $1,000 | $1,000 |
| **Managed HSM Pools** | $4,672 | $4,672 | $4,672 | $4,672 |
| **Soporte (Basic)** | $0 | $0 | $0 | $0 |
| **Soporte (Developer)** | - | $29 | - | - |
| **Soporte (Standard)** | - | - | $100 | - |
| **Soporte (Professional)** | - | - | - | $1,000 |
| **Costo Total** | $5,982.50 | $6,011.50 | $6,082.50 | $6,982.50 |

**Cuadro Resumen de Costos Solo (sin soporte)**

| Plan | Operaciones Standard | Operaciones Avanzadas | Renovaciones | HSM Keys | HSM Pools | Costo Total |
| --- | --- | --- | --- | --- | --- | --- |
| **Standard** | 1,000,000 | 500,000 | 100 | 1,000 | 2 | $5,982.50 |
| **Premium** | 2,000,000 | 1,000,000 | 200 | 2,000 | 3 | $13,133 |

## **Azure Kubernetes Service (AKS)**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

Azure Kubernetes Service (AKS) es un servicio de orquestación de contenedores totalmente administrado que simplifica el despliegue, la administración y las operaciones de Kubernetes. AKS permite ejecutar aplicaciones en contenedores y se integra perfectamente con otros servicios de Azure.

### **Características**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Gestión Automatizada de Kubernetes:**

  - **Despliegue Simplificado:** Provisión automática de nodos y clústeres de Kubernetes.
  - **Actualizaciones Automáticas:** Gestión de actualizaciones de seguridad y versiones de Kubernetes.

2. **Escalabilidad Automática:**

  - **Escalado de Nodos:** Escalado automático de los nodos del clúster en función de la demanda de la aplicación.
  - **Escalado de Pods:** Escalado horizontal automático de los pods basado en la carga de trabajo y el consumo de recursos.

3. **Integración con Servicios de Azure:**

  - **Azure DevOps:** Integración para CI/CD y despliegues automatizados.
  - **Azure Monitor y Log Analytics:** Monitoreo y análisis de logs y métricas de clústeres y aplicaciones.
  - **Azure Active Directory (AAD):** Autenticación y autorización mediante AAD.

4. **Opciones de Almacenamiento y Redes:**

  - **Soporte para Azure Disks y Azure Files:** Almacenamiento persistente para aplicaciones.
  - **Redes Virtuales (VNET):** Integración con redes virtuales para aislar y proteger clústeres.

### **Ventajas**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Gestión Simplificada:**

  - Reduce la complejidad de gestionar clústeres de Kubernetes con automatización y gestión de servicios integrados.

2. **Escalabilidad y Disponibilidad:**

  - Escalabilidad automática de nodos y pods para manejar cargas de trabajo variables.
  - Alta disponibilidad y recuperación ante desastres mediante la replicación de nodos.

3. **Seguridad y Cumplimiento:**

  - Integración con Azure Active Directory para gestión de identidades y accesos.
  - Cumplimiento con estándares de seguridad y privacidad mediante configuraciones de seguridad y auditoría.

4. **Ecosistema Integrado:**

  - Integración con servicios de Azure para una solución de orquestación de contenedores completa y optimizada.

### **Limitaciones**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Costo Adicional:**

  - Los costos pueden aumentar rápidamente con la escala y el uso intensivo de recursos.

2. **Curva de Aprendizaje:**

  - Requiere conocimientos de Kubernetes y la arquitectura de contenedores para maximizar su potencial.

3. **Latencia:**

  - La comunicación entre servicios y la escalabilidad pueden introducir latencia, especialmente en escenarios de alta demanda.

4. **Dependencia de la Infraestructura de Azure:**

  - Aunque se integra bien con otros servicios de Azure, puede no ser óptimo para entornos híbridos o multi-nube.

### **Ejemplos de Uso**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Despliegue de Aplicaciones Microservicios:**

  - Utilizar AKS para gestionar y escalar aplicaciones basadas en microservicios con balanceo de carga y descubrimiento de servicios.

2. **Procesamiento de Datos en Tiempo Real:**

  - Integrar AKS con Azure Event Hubs y Azure Functions para procesar flujos de datos en tiempo real.

3. **Automatización de DevOps:**

  - Configurar pipelines de CI/CD con Azure DevOps para automatizar el despliegue y las actualizaciones de aplicaciones en contenedores.

Ejemplo:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/serverless/serverless-tech/Imagen4.jpg)

KEDA (Kubernetes Event-Driven Autoscaler) Es un proyecto de código abierto iniciado por Microsoft y Red Hat, y ha sido donado a la Cloud Native Computing Foundation (CNCF). Actualmente es mantenido por una comunidad de más de 200 colaboradores y ha sido adoptado por muchas organizaciones grandes. En términos de su estatus como proyecto de la CNCF, actualmente se encuentra en la Etapa de Incubación, lo que significa que el proyecto ha pasado por una diligencia debida significativa y está en camino hacia la Etapa de Graduación.

Antes de KEDA, la escalabilidad horizontal de un despliegue en Kubernetes se lograba a través del Horizontal Pod Autoscaler (HPA), que depende de métricas de recursos como CPU y memoria para determinar cuándo se deben desplegar réplicas adicionales. Estar limitado a la CPU y la memoria es un poco insuficiente para ciertas cargas de trabajo. Esto es especialmente cierto para aplicaciones que necesitan procesar mensajes de una cola o aplicaciones basadas en HTTP que pueden manejar una cantidad específica de solicitudes HTTP entrantes a la vez. KEDA busca llenar ese vacío y proporciona un marco mucho más robusto para la escalabilidad, trabajando en conjunto con el HPA. 

**Paso para crear cluster AKS serverless**

- Navegar a la página principal del portal de Azure.
- Selecciona Crear un recurso > Contenedores.
- En el recurso Azure Kubernetes Service (AKS), selecciona Crear.
- En la página de Básicos, configura las siguientes opciones:

  - Detalles del proyecto: Selecciona una suscripción de Azure, luego selecciona o crea un grupo de recursos de Azure, como myResourceGroup.
  - Detalles del clúster: Ingresa un nombre para el clúster de Kubernetes, como myAKSCluster. Selecciona una región y la versión de Kubernetes para el clúster de AKS.

- Seleccionar Siguiente: Node pools y marcar *Habilitar nodos virtuales.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/serverless/serverless-tech/Imagen5.png)

- Seleccionar Review + create.
- Después de la validación, seleccionar create.

Referencia: [https://medium.com/kpmg-uk-engineering/serverless-flavour-to-azure-kubernetes-services-aks-ae92a6476289](https://medium.com/kpmg-uk-engineering/serverless-flavour-to-azure-kubernetes-services-aks-ae92a6476289)

### **Planes**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

Presenta 3 niveles: Free (non-production), Standard, Premium.

#### **Precios de planes**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

#### **Free (non-production)**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

- **Cluster Management**: Gratis.
- **Node Costs**: $0.092 por hora por nodo (D2s_v5).
- **Managed OS Disks**: $3.06 por mes por disco (S4 - 32 GB).

#### **Standard**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

- **Cluster Management**: $0.10 por hora por nodo.
- **Node Costs**: $0.092 por hora por nodo (D2s_v5).
- **Managed OS Disks**: $3.06 por mes por disco (S4 - 32 GB).

#### **Premium**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

- **Cluster Management**: $0.15 por hora por nodo.
- **Node Costs**: $0.092 por hora por nodo (D2s_v5).
- **Managed OS Disks**: $3.06 por mes por disco (S4 - 32 GB).

**Ejemplos:**

***Escenario 1: Plan Free (non-production)***

**Configuración**:

- **Nodes**: 10 (D2s_v5)
- **Hours per Month**: 730
- **Managed OS Disks**: 10 (S4 - 32 GB)
- **Support**: Basic (Included)

**Escenario 2: Plan Standard**

**Configuración**:

- **Nodes**: 20 (D2s_v5)
- **Hours per Month**: 730
- **Managed OS Disks**: 20 (S4 - 32 GB)
- **Support**: Developer

**Escenario 3: Plan Premium**

**Configuración**:

- **Nodes**: 50 (D2s_v5)
- **Hours per Month**: 730
- **Managed OS Disks**: 50 (S4 - 32 GB)
- **Support**: Standard

**Costos de Soporte**

- **Basic (Incluido)**: $0
- **Developer**: $29 por mes
- **Standard**: $100 por mes
- **Professional Direct**: $1,000 por mes

**Cuadro de resumen costos con soporte**

| Para**metro** | **Free (sin soporte)** | **Standard (sin soporte)** | **Premium (sin soporte)** | **Free (con Developer)** | **Standard (con Developer)** | **Premium (con Standard)** |
| --- | --- | --- | --- | --- | --- | --- |
| **Cluster Management** | $0 | $1,460 | $5,475 | $0 | $1,460 | $5,475 |
| **Nodes** | $671.60 | $1,343.20 | $3,358 | $671.60 | $1,343.20 | $3,358 |
| **Managed OS Disks** | $30.60 | $61.20 | $153 | $30.60 | $61.20 | $153 |
| **Soporte (Basic)** | $0 | $0 | $0 | $0 | $0 | $0 |
| **Soporte (Developer)** | - | - | - | $29 | $29 | - |
| **Soporte (Standard)** | - | - | - | - | - | $100 |
| **Costo Total** | $702.20 | $2,864.40 | $8,986 | $730.20 | $2,893.40 | $9,086 |

**Cuadro de resumen costos sin soporte**

| **Plan** | **Cluster Management** | **Nodes** | **Managed OS Disks** | **Costo Total** |
| --- | --- | --- | --- | --- |
| **Free** | $0 | $671.60 | $30.60 | $702.20 |
| **Standard** | $1,460 | $1,343.20 | $61.20 | $2,864.40 |
| **Premium** | $5,475 | $3,358 | $153 | $8,986 |

## **Azure Container Apps (Kubernetes + Azure Functions)**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

Azure Container Apps es un servicio serverless que permite ejecutar aplicaciones y microservicios en contenedores sin necesidad de gestionar la infraestructura subyacente. Este servicio se basa en Kubernetes y permite la integración con Azure Functions para crear flujos de trabajo serverless. Azure Container Apps facilita el despliegue y la escalabilidad automática de contenedores, soportando aplicaciones escritas en cualquier lenguaje y framework.

### **Características**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Despliegue y Gestión de Contenedores:**

  - **Despliegue Simplificado:** Despliega aplicaciones en contenedores sin necesidad de gestionar la infraestructura de Kubernetes.
  - **Escalabilidad Automática:** Escalado automático basado en la demanda del tráfico y el uso de recursos.

2. **Integración con Azure Functions:**

  - **Funciones en Contenedores:** Ejecuta Azure Functions dentro de contenedores, aprovechando la infraestructura serverless.
  - **Triggers y Bindings:** Soporta triggers y bindings de Azure Functions para reaccionar a eventos como HTTP requests, mensajes en colas, y más.

3. **Soporte para Microservicios:**

  - **Orquestación de Microservicios:** Permite la creación y gestión de arquitecturas de microservicios, facilitando la comunicación y coordinación entre servicios.

4. **Entorno Multilenguaje:**

  - **Soporte para Múltiples Lenguajes:** Permite el uso de cualquier lenguaje de programación y framework, proporcionando flexibilidad en el desarrollo de aplicaciones.

5. **Redes y Seguridad:**

  - **Integración con VNET:** Soporte para redes virtuales de Azure, proporcionando seguridad y aislamiento de red.
  - **Autenticación y Autorización:** Integración con Azure Active Directory para gestionar identidades y accesos.

### **Ventajas**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Despliegue Simplificado:**

  - Facilita el despliegue de aplicaciones en contenedores sin la necesidad de gestionar clústeres de Kubernetes directamente.
  - Reducción de la complejidad operativa al abstraer la infraestructura subyacente.

2. **Escalabilidad y Disponibilidad:**

  - Escalado automático de contenedores basado en la carga de trabajo, asegurando que las aplicaciones puedan manejar picos de tráfico sin intervención manual.
  - Alta disponibilidad garantizada por la infraestructura de Azure.

3. **Flexibilidad y Productividad:**

  - Soporte para cualquier lenguaje de programación y framework, proporcionando flexibilidad en el desarrollo.
  - Integración con Azure Functions permite crear flujos de trabajo serverless de manera sencilla.

4. **Integración con Ecosistema de Azure:**

  - Fácil integración con otros servicios de Azure como Azure Logic Apps, Azure Event Grid, y Azure DevOps para CI/CD.

### **Limitaciones**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Costo Adicional:**

  - Los costos pueden acumularse rápidamente con el uso intensivo de recursos y escalabilidad automática.
  - Las aplicaciones que requieren alta disponibilidad y escalabilidad pueden incurrir en costos adicionales.

2. **Curva de Aprendizaje:**

  - Aunque simplifica el despliegue de contenedores, aún se requiere conocimiento de contenedores y microservicios para maximizar su potencial.

3. **Dependencia de la Infraestructura de Azure:**

  - Optimizado para uso dentro del ecosistema de Azure, lo que puede limitar la aplicabilidad en entornos híbridos o multi-nube.

4. **Latencia:**

  - La latencia puede ser introducida en la comunicación entre servicios, especialmente en escenarios de alta demanda.

### **Ejemplos de Uso**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Despliegue de Aplicaciones Microservicios:**

  - Utilizar Azure Container Apps para gestionar y escalar aplicaciones basadas en microservicios con balanceo de carga y descubrimiento de servicios.

2. **Procesamiento de Datos en Tiempo Real:**

  - Integrar Azure Container Apps con Azure Event Hubs y Azure Functions para procesar flujos de datos en tiempo real.

3. **Automatización de DevOps:**

  - Configurar pipelines de CI/CD con Azure DevOps para automatizar el despliegue y las actualizaciones de aplicaciones en contenedores.

Comparativa:

| **Caso de uso** | **Aplicaciones Contenedor de Azure** | **Azure Functions** | **Otras opciones** |
| --- | --- | --- | --- |
| **API HTTP única** | Buena opción | Opción potencialmente buena, dependiendo de tus requisitos sobre tiempos de respuesta y patrones de uso; el inicio en frío puede ser un problema. | App Service, Instancias de Contenedor de Azure |
| **Múltiples APIs HTTP** | Ajuste potencial, dependiendo de los requisitos de recursos y número de APIs. La tarificación por contenedor puede resultar en costos más altos que otras opciones. | Ajuste potencial, especialmente si puedes usar un Plan Premium o Plan de App Service. Buena opción si no te preocupa el tiempo de inicio en frío. | Servicio Kubernetes de Azure, App Service |
| **Aplicación web** | Ajuste potencial. Puede resultar más económico que el App Service estándar dependiendo de los requisitos de recursos. | Ajuste pobre | App Service, Instancias de Contenedor de Azure |
| **Procesamiento de colas** | Ajuste razonable | Buena opción. Escalamiento automático y el número de solicitudes gratuitas lo hacen una manera coste efectiva para un número bajo a medio de mensajes. | App Service (vía WebJob), Logic Apps |
| **Trabajos programados** | Ajuste razonable (usando Dapr Cron binding o similar). Además, el equipo está trabajando en soporte para Jobs. | Buena opción, usando funciones disparadas por temporizador. | App Service (vía WebJob), Logic Apps |
| **Ejecución de flujos de trabajo** | Ajuste promedio; Dapr puede usarse para alojar flujos de trabajo de Logic Apps en una aplicación contenedor, pero esto podría resultar excesivamente complejo. | Buena opción, usando Durable Functions | Logic Apps |

Referencia: [https://endjin.com/blog/2023/01/bye-bye-azure-functions-hello-azure-container-apps-part-6-conclusions](https://endjin.com/blog/2023/01/bye-bye-azure-functions-hello-azure-container-apps-part-6-conclusions)

### **Planes**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

**Azure Container Apps** ofrece diferentes costos según el tipo de plan y las configuraciones seleccionadas.

#### **Planes y Costos:**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

#### **Consumption**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

- **Requests**: Primeros 2 millones de requests gratis, $0.40 por millón de requests adicionales.
- **vCPU**: Primeros 180,000 vCPU-seconds gratis, $0.000024 por vCPU-second adicionales.
- **Memory**: Primeros 360,000 GiB-seconds gratis, $0.00003 por GiB-second adicionales.

#### **Dedicated**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

- **vCPU**: $0.04 por vCPU-second.
- **Memory**: $0.05 por GiB-second.

#### **Dedicated - GPU Enabled**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

- **vCPU**: $0.08 por vCPU-second.
- **Memory**: $0.10 por GiB-second.
- **GPU**: $0.50 por GPU-second.

#### **Dynamic Sessions**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

- **Requests**: $0.50 por millón de requests.
- **vCPU**: $0.05 por vCPU-second.
- **Memory**: $0.06 por GiB-second.

**Ejemplos**

***Escenario 1: Plan Consumption***

**Configuración**:

- **Requests per Month**: 10,000,000
- **Concurrent Requests per Container App**: 20
- **Execution Time per Request**: 100 ms
- **vCPU**: 1
- **Memory**: 1 GiB
- **Support**: Basic (Included)

***Escenario 2: Plan Dedicated***

**Configuración**:

- **Requests per Month**: 10,000,000
- **Concurrent Requests per Container App**: 20
- **Execution Time per Request**: 100 ms
- **vCPU**: 1
- **Memory**: 1 GiB
- **Support**: Developer

***Escenario 3: Plan Dedicated - GPU Enabled***

**Configuración**:

- **Requests per Month**: 10,000,000
- **Concurrent Requests per Container App**: 20
- **Execution Time per Request**: 100 ms
- **vCPU**: 1
- **Memory**: 1 GiB
- **GPU**: 0.1
- **Support**: Standard

***Escenario 4: Plan Dynamic Sessions***

**Configuración**:

- **Requests per Month**: 10,000,000
- **Concurrent Requests per Container App**: 20
- **Execution Time per Request**: 100 ms
- **vCPU**: 1
- **Memory**: 1 GiB
- **Support**: Professional Direct

**Cuadro resumen costos total**

| **Parámetro** | **Consumption (sin soporte)** | **Dedicated (sin soporte)** | **Dedicated GPU (sin soporte)** | **Dynamic Sessions (sin soporte)** | **Consumption (con Developer)** | **Dedicated (con Developer)** | **Dedicated GPU (con Standard)** | **Dynamic Sessions (con Professional)** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Requests** | $3.20 | - | - | $5 | $3.20 | - | - | $5 |
| **vCPU** | $19.68 | $40 | $80 | $50 | $19.68 | $40 | $80 | $50 |
| **Memory** | $19.20 | $50 | $100 | $60 | $19.20 | $50 | $100 | $60 |
| **GPU** | - | - | $500 | - | - | - | $500 | - |
| **Soporte (Basic)** | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 |
| **Soporte (Developer)** | - | - | - | - | $29 | $29 | - | - |
| **Soporte (Standard)** | - | - | - | - | - | - | $100 | - |
| **Soporte (Professional)** | - | - | - | - | - | - | - | $1,000 |
| **Costo Total** | $42.08 | $90 | $680 | $115 | $71.08 | $119 | $780 | $1,115 |

**Cuadro resumen costos sin soporte**

| **Plan** | **Requests** | **vCPU** | **Memory** | **GPU** | **Costo Total** |
| --- | --- | --- | --- | --- | --- |
| **Consumption** | $3.20 | $19.68 | $19.20 | - | $42.08 |
| **Dedicated** | - | $40 | $50 | - | $90 |
| **GPU Enabled** | - | $80 | $100 | $500 | $680 |
| **Dynamic** | $5 | $50 | $60 | - | $115 |

## **Azure Storage (Blob Storage)**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

Azure Blob Storage es un servicio de almacenamiento de objetos altamente escalable y económico que permite almacenar grandes cantidades de datos no estructurados, como documentos, videos, imágenes, backups y logs. Este servicio es ideal para aplicaciones que necesitan almacenamiento escalable y acceso rápido a datos a través de HTTP/HTTPS. Como servicio serverless, Azure Blob Storage no requiere gestión de infraestructura, permitiendo a los usuarios centrarse en el desarrollo de sus aplicaciones.

### **Características**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. 

**Tipos de Almacenamiento:**

  - **Block Blobs:** Almacena datos como bloques individuales. Ideal para documentos y archivos multimedia.
  - **Append Blobs:** Optimizado para operaciones de anexado, útil para logs y archivos de auditoría.
  - **Page Blobs:** Almacena archivos de disco virtual (VHD) y admite operaciones de lectura y escritura aleatorias.

2. 

**Redundancia y Disponibilidad:**

  - **LRS (Local Redundant Storage):** Replicación dentro de una región.
  - **ZRS (Zone Redundant Storage):** Replicación en varias zonas de disponibilidad dentro de una región.
  - **GRS (Geo-Redundant Storage):** Replicación en dos regiones geográficas.
  - **RA-GRS (Read-Access Geo-Redundant Storage):** Igual que GRS pero con acceso de lectura en la región secundaria.

3. 

**Escalabilidad y Rendimiento:**

  - Almacenamiento ilimitado y escalabilidad automática para manejar grandes volúmenes de datos y solicitudes.
  - Integración con Content Delivery Network (CDN) para mejorar la entrega de contenido globalmente.

4. 

**Seguridad:**

  - **Encriptación en Reposo y en Tránsito:** Protege los datos tanto en reposo como durante la transferencia.
  - **Control de Acceso:** Integración con Azure Active Directory y SAS (Shared Access Signatures) para gestión de accesos.

5. 

**Integración y Acceso:**

  - **API REST y SDKs:** Acceso programático a los datos desde diferentes lenguajes de programación.
  - **Azure Data Lake Storage Gen2:** Capacidades avanzadas de análisis y procesamiento de datos.

### **Ventajas**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Costo-Efectividad:**

  - Modelo de precios basado en el uso, con diferentes niveles de almacenamiento y transacciones para optimizar costos.
  - Opciones de almacenamiento en frío y archivo para datos de acceso infrecuente, a menor costo.

2. **Escalabilidad y Disponibilidad:**

  - Almacenamiento escalable sin límites, adecuado para grandes volúmenes de datos.
  - Alta disponibilidad garantizada por la replicación de datos y opciones de redundancia.

3. **Seguridad y Cumplimiento:**

  - Cumplimiento con estándares de seguridad y privacidad, incluyendo GDPR, HIPAA y más.
  - Encriptación automática y controles de acceso granulares para proteger los datos sensibles.

4. **Integración con el Ecosistema de Azure:**

  - Fácil integración con otros servicios de Azure como Azure Functions, Azure Logic Apps, y Azure Data Factory para crear soluciones completas y eficientes.

### **Limitaciones**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Latencia:**

  - Las operaciones de lectura y escritura pueden experimentar latencia, especialmente para datos replicados geográficamente.

2. **Costo de Operaciones Intensivas:**

  - Las aplicaciones con operaciones intensivas de lectura/escritura pueden incurrir en costos significativos debido a las tarifas por transacción.

3. **Gestión de Datos:**

  - La gestión y organización de grandes volúmenes de datos puede volverse compleja sin una planificación adecuada.

4. **Límites de Servicio:**

  - Existen límites en la cantidad de datos que se pueden transferir y en la velocidad de transferencia, que pueden afectar el rendimiento en escenarios de alto uso.

### **Ejemplos de Uso**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

1. **Almacenamiento de Archivos Multimedia:**

  - Utilizar Azure Blob Storage para almacenar y distribuir imágenes, videos y otros archivos multimedia, integrando con CDN para mejorar la entrega.

2. **Backup y Recuperación:**

  - Almacenar backups de bases de datos y otros sistemas críticos, aprovechando las opciones de redundancia y alta disponibilidad.

3. **Procesamiento de Big Data:**

  - Integrar con Azure Data Lake Storage Gen2 para almacenar y procesar grandes volúmenes de datos para análisis y machine learning.

### **Planes**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

Azure Blob Storage ofrece una solución escalable y segura para almacenar grandes volúmenes de datos no estructurados. Los costos y planes dependen del tipo de redundancia, la estructura de archivos y el nivel de acceso (tiers) seleccionado.

**Tipos de Redundancia**
- Locally Redundant Storage (LRS): Réplica de datos dentro de una región.
- Zone-Redundant Storage (ZRS): Réplica de datos en múltiples zonas dentro de una región.
- Geo-Redundant Storage (GRS): Réplica de datos en una región secundaria.
- Read-Access Geo-Redundant Storage (RA-GRS): Igual que GRS, pero con acceso de   lectura a la región secundaria.
- Geo-Zone-Redundant Storage (GZRS): Combinación de ZRS y GRS.
- Read-Access Geo-Zone-Redundant Storage (RA-GZRS): Igual que GZRS, pero con acceso de lectura a la región secundaria.

**Niveles de Acceso (Tiers)**
- Hot: Para datos a los que se accede con frecuencia.
- Cool: Para datos a los que se accede con menor frecuencia.
- Archive: Para datos que rara vez se acceden.

**Estructura de Archivos**
- Hierarchical Namespace (NFS v3.0, SFTP Protocol): Estructura de directorios para organizar y gestionar datos.
- Flat Namespace: Estructura de almacenamiento plana sin jerarquía.

#### **Precios de Azure Blob Storage**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

#### **Hot Tier**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

- **Almacenamiento**: $0.0184 por GB al mes.
- **Lecturas**: $0.004 por 10,000 operaciones.
- **Escrituras**: $0.05 por 10,000 operaciones.
- **Listar**: $0.05 por 10,000 operaciones.

#### **Cool Tier**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

- **Almacenamiento**: $0.01 por GB al mes.
- **Lecturas**: $0.01 por 10,000 operaciones.
- **Escrituras**: $0.10 por 10,000 operaciones.
- **Listar**: $0.10 por 10,000 operaciones.

#### **Archive Tier**[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

- **Almacenamiento**: $0.00099 por GB al mes.
- **Recuperación**: $0.02 por GB.
- **Recuperación de alta prioridad**: $0.05 por GB.

**Ejemplos** 

**Escenario 1: Hot Tier con LRS y Hierarchical Namespace**

**Configuración**:

- **Almacenamiento**: 10 TB (10,240 GB)
- **Lecturas**: 5,000,000
- **Escrituras**: 2,500,000
- **Listar**: 1,000,000

**Escenario 2: Cool Tier con ZRS y Flat Namespace**

**Configuración**:

- **Almacenamiento**: 50 TB (51,200 GB)
- **Lecturas**: 1,000,000
- **Escrituras**: 500,000
- **Listar**: 200,000

**Cuadro de Resumen Costos**

| **Tipo de Almacenamiento** | **Almacenamiento** | **Lecturas** | **Escrituras** | **Listar** | **Recuperación** | **Costo Total** |
| --- | --- | --- | --- | --- | --- | --- |
| **Hot Tier (LRS)** | $188.42 | $2.00 | $12.50 | $5.00 | - | $207.92 |
| **Cool Tier (ZRS)** | $512.00 | $1.00 | $5.00 | $2.00 | - | $520.00 |

## Desarrollo CA2[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

*Investigar y documentar al menos cinco casos de uso exitosos de tecnologías serverless en Azure en diferentes industrias, destacando cómo estas tecnologías han mejorado la eficiencia, escalabilidad y costo-efectividad de las soluciones implementadas.*

## Caso 1: Sector Energía - Portugal[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

**Tecnologías Utilizadas**:

- **Azure Functions**: Automatización de procesos de mantenimiento predictivo.
- **Azure Logic Apps**: Integración de datos de sensores IoT.
- **Azure Stream Analytics**: Análisis de datos en tiempo real.
- **Azure Blob Storage**: Almacenamiento de datos de sensores.

**Descripción**: Se implementó tecnologías serverless en Azure para mejorar el mantenimiento predictivo de sus instalaciones de generación de energía. Azure Functions automatiza la respuesta a alertas generadas por los sensores IoT, mientras que Azure Stream Analytics procesa estos datos en tiempo real para identificar patrones y predecir fallos potenciales.

**Beneficios**:

- **Eficiencia**: Reducción del tiempo de inactividad gracias al mantenimiento predictivo.
- **Escalabilidad**: Capacidad de procesar grandes volúmenes de datos de múltiples instalaciones.
- **Costo-Efectividad**: Ahorro en costos de mantenimiento mediante la prevención de fallos.

## Caso 2: Sector Retail - Global[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

**Tecnologías Utilizadas**:

- **Azure Functions**: Gestión de inventarios y procesamiento de pedidos en tiempo real.
- **Azure Event Grid**: Gestión de eventos para actualizaciones de stock.
- **Azure Cosmos DB**: Almacenamiento y gestión de datos de clientes y transacciones.

**Descripción**: Se implemento Azure Functions para gestionar inventarios y procesar pedidos en tiempo real, mejorando la eficiencia en la cadena de suministro. Azure Event Grid facilita la gestión de eventos para actualizaciones de stock, asegurando que los datos estén siempre actualizados en Azure Cosmos DB.

**Beneficios**:

- **Eficiencia**: Mejora en la precisión y rapidez del procesamiento de pedidos.
- **Escalabilidad**: Manejo eficiente de grandes volúmenes de datos de clientes y transacciones.
- **Costo-Efectividad**: Reducción de costos operativos mediante la automatización de procesos

## Caso 3: Sector Telecomunicaciones- Emiratos Árabes Unidos[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

**Tecnologías Utilizadas**:

- **Azure Operator Nexus**
- **Azure Operator 5G Core**

**Descripción**: Se colaboró estrechamente con Microsoft para transformar su red en un "telco" digital. Utilizando Azure Operator Nexus y Azure Operator 5G Core, logrando mejorar la eficiencia y automatización de su red, lo que les permitió ofrecer nuevos servicios y mejorar la experiencia del cliente. La integración de capacidades de IA y automatización facilitó la monetización de su infraestructura y servicios 5G.

**Beneficios**:

- **Eficiencia**: Mejoras significativas en la automatización y gestión de la red.
- **Escalabilidad**: Capacidad de manejar un volumen creciente de usuarios y servicios.
- **Costo-Efectividad**: Reducción del costo total de propiedad mediante la optimización de recursos y operaciones.

## Caso 4: Sector Financiero – Hong Kong[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

**Tecnologías Utilizadas**:

- **Azure Container Apps**: Para ejecutar aplicaciones de contenedores sin gestionar la infraestructura subyacente.
- **Azure Kubernetes Service (AKS)**: Para gestionar y orquestar los contenedores en un entorno escalable y seguro.
- **Azure DevOps**: Para la integración y entrega continua (CI/CD).

**Descripción**: Se implementó Azure Container Apps para modernizar su infraestructura de TI y mejorar la escalabilidad y flexibilidad de sus aplicaciones bancarias. Utilizando Azure Container Apps junto con Azure Kubernetes Service (AKS), lo cual permitió desplegar rápidamente nuevas aplicaciones y actualizaciones sin interrupciones, asegurando un alto nivel de disponibilidad y rendimiento.

**Beneficios**:

- **Eficiencia**: Automatización de despliegues y actualizaciones de aplicaciones.
- **Escalabilidad**: Capacidad para escalar aplicaciones según la demanda sin gestionar la infraestructura.
- **Costo-Efectividad**: Reducción de costos operativos mediante el uso de una solución serverless.

## Caso 5: Sector Telecomunicaciones - Global[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

**Tecnologías Utilizadas**:

- **Azure Event Grid**: Para la gestión y distribución de eventos en tiempo real.
- **Azure Functions**: Para automatizar y procesar eventos entrantes.
- **Azure Logic Apps**: Para la integración y orquestación de flujos de trabajo.

**Descripción**: La empresa utiliza Azure Event Grid para mejorar la gestión de eventos y la integración de sistemas en sus redes de telecomunicaciones. Event Grid permite gestionar eventos en tiempo real, como actualizaciones de red y alertas de sistema, asegurando una rápida respuesta y resolución de problemas. Al integrar Event Grid con Azure Functions y Azure Logic Apps, lo cual ha automatizado muchas de sus operaciones críticas, reduciendo el tiempo de inactividad y mejorando la eficiencia operativa.

**Beneficios**:

- **Eficiencia**: Automatización de procesos y rápida gestión de eventos.
- **Escalabilidad**: Capacidad para manejar grandes volúmenes de eventos en tiempo real.
- **Costo-Efectividad**: Reducción de costos operativos mediante la automatización y optimización de recursos.

# Desarrollo CA3[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

*Establecer una lista de requerimientos base necesarios para implementar una solución serverless en Azure, incluyendo aspectos como la gestión de recursos, la seguridad, la escalabilidad y el rendimiento, asegurándose de que sean claros y medibles.*

## Requerimientos Base para Implementar una Solución Serverless con Azure Container Apps[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

Para implementar una solución serverless en Azure utilizando Azure Container Apps con el plan Dedicated GPU Enabled, es fundamental considerar varios aspectos críticos como la gestión de recursos, la seguridad, la escalabilidad y el rendimiento. A continuación se detallan los requerimientos base necesarios (Tomar los valores del parámetro de ejemplo):

### 1. Gestión de Recursos[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

- **Configuración Inicial**:

  - Requests per Month: 10,000,000
  - Concurrent Requests per Container App: 20
  - Execution Time per Request: 100 ms
  - vCPU: 1
  - Memory: 1 GiB
  - GPU: 0.1

- **Aprovisionamiento de Recursos**:

  - **Azure CLI** o **Portal de Azure**: Utilizar para la creación y gestión de los recursos necesarios.
  - **Resource Groups**: Organizar los recursos en grupos para facilitar la administración y gestión de permisos.

- **Monitorización y Logging**:

  - **Azure Monitor**: Configurar alertas y dashboards para monitorizar el uso de CPU, memoria y GPU.
  - **Log Analytics**: Recolectar y analizar logs de aplicaciones y contenedores.

### 2. Seguridad[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

- **Autenticación y Autorización**:

  - **Azure Active Directory (AAD)**: Implementar AAD para la autenticación y autorización de usuarios y aplicaciones.
  - **Managed Identities**: Utilizar identidades administradas para acceder a otros servicios de Azure de manera segura.

- **Gestión de Acceso**:

  - **Role-Based Access Control (RBAC)**: Definir roles y permisos específicos para los usuarios y servicios que interactúan con los Azure Container Apps.
  - **Azure Key Vault**: Almacenar y gestionar secretos, claves y certificados utilizados por la aplicación.

- **Seguridad en la Red**:

  - **Virtual Network (VNet)**: Implementar redes virtuales para aislar los recursos y controlar el tráfico de red.
  - **Network Security Groups (NSG)**: Configurar reglas de NSG para controlar el acceso a los recursos.

### 3. Escalabilidad[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

- **Auto-Scaling**:

  - **Azure Container Apps**: Configurar políticas de auto-escalado basadas en métricas como el número de solicitudes concurrentes y el uso de CPU/GPU.
  - **Horizontal Scaling**: Añadir más instancias de contenedores en función de la demanda.

- **Gestión de Cargas de Trabajo**:

  - **Azure Load Balancer**: Implementar balanceo de carga para distribuir el tráfico entre múltiples instancias de contenedores.

### 4. Rendimiento[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

- **Optimización de Aplicaciones**:

  - **Microservicios**: Descomponer la aplicación en microservicios para mejorar la modularidad y el rendimiento.
  - **Almacenamiento en Caché**: Utilizar servicios de caché como Azure Cache for Redis para mejorar la latencia y el rendimiento de la aplicación.

- **Monitorización de Rendimiento**:

  - **Application Insights**: Monitorizar el rendimiento de la aplicación y detectar problemas de rendimiento en tiempo real.
  - **Azure Metrics**: Analizar métricas de uso de recursos (CPU, memoria, GPU) para ajustar configuraciones y mejorar el rendimiento.

## Ejemplo de Configuración[](38_Tecnolog%C3%ADas%20Serverless%2C%20Casos%20de%20uso%20y%20requerimientos%20base.md)

Para configurar Azure Container Apps con el plan Dedicated GPU Enabled utilizando Azure CLI, seguir los pasos a continuación:

1. **Crear un Grupo de Recursos**:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/serverless/serverless-tech/Imagen6.png)

1. **Crear una Aplicación de Contenedores con GPU Dedicada**:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/serverless/serverless-tech/Imagen7.png)

1. **Configurar el Auto-Scaling**:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/serverless/serverless-tech/Imagen8.png)
