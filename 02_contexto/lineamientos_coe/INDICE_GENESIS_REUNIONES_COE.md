# Puntos Clave e Índice Maestro: Sesiones Técnicas Framework Genesis (Parte 1 y Parte 2)

> **Documento de Extracción Semántica y Soporte para IA (Backstage / Docs-as-Code)**  
> **Fuentes Oficiales:** Transcripciones de Sesiones Técnicas de Arquitectura Digital:
> - `Genesis Parte 1.md`: Backend Agnóstico Multi-Cloud (Azure & AWS), Maquetas Arquetipales, Token Exchange y Spring Boot.
> - `Genesis Parte 2.md`: Frontend Corporativo, MicroFrontends (Native Federation con Angular), Modelo de Composición y Event Bus.

---

## 1. Visión General y Propósito del Framework Genesis

El proyecto **Genesis** liderado por el equipo de **Arquitectura Digital (Integratel / Telefónica)** constituye la evolución integral del stack de desarrollo corporativo para modernizar los activos de software y facilitar la migración hacia arquitecturas cloud agnósticas (Azure & AWS).

```mermaid
graph TD
    CLI["iTDP CLI (antes TDP CLI)<br/>Generador Central de Maquetas"] --> BE["Genesis Backend Multi-Cloud<br/>(Spring Boot 3 / Java 21)"]
    CLI --> FE["Genesis Frontend MicroFrontends<br/>(Angular 18-22 + Native Federation)"]
    
    subgraph BE_ARCH ["Backend Agnóstico (Sesión Parte 1)"]
        BE --> ARCH_MVC["Maqueta MVC Tradicional"]
        BE --> ARCH_HEX["Maqueta Hexagonal (Puertos y Adaptadores)"]
        BE --> ARCH_SLS["Maqueta Serverless (AWS Lambda / Azure Functions)"]
        BE --> BOM["BOM & Multi-Framework Centralizado (Artifactory)"]
        BE --> SEC["Seguridad M2M Agnóstica: Keycloak + 3Scale + Secrets"]
    end
    
    subgraph FE_ARCH ["Frontend Distribuido (Sesión Parte 2)"]
        FE --> SHELL["Shell / Aplicación Host (Orquestador)"]
        FE --> REMOTES["Remotes / Microfrontends Desacoplados"]
        FE --> BUS["Custom Event Bus (Contratos Fuertemente Tipados)"]
        FE --> ISOLATION["Aislamiento Web Components & Scoped CSS"]
    end
```

---

## 2. Puntos Clave de Genesis Parte 1: Backend Agnóstico Multi-Cloud

### 2.1. Objetivos Principales de la Nueva Versión
1. **Migración e Hibridación hacia AWS sin Romper Azure:**
   - La suite previa estaba fuertemente acoplada a Azure (`table storage`, `key vault`, `azure functions`).
   - Genesis se rediseña como un marco **agnóstico** compatible con **Azure y AWS**, permitiendo que un equipo migre su carga de trabajo o conmute de nube mediante configuración sin reescribir lógica de negocio.
2. **Rebranding y Ecosistema de Herramientas:**
   - Transición corporativa de TDP a Integratel / iTDP.
   - La herramienta de línea de comandos pasa de `tdp-cli` a **`itdp-cli`** (o `iTDP CLI`), responsable de descargar y aprovisionar maquetas oficiales preconfiguradas con pipelines de Jenkins.
3. **Mitigación Continua de Vulnerabilidades:**
   - Monitoreo y actualización continua en pipelines de Jenkins (análisis de secretos, dependencias compiladas y escaneo de imágenes de contenedores Docker en Artifactory).

### 2.2. Arquitectura de Maquetas y Arquetipos Disponibles
* **Maqueta MVC (`genesis-spring-mvc`):**
  - Orientada a servicios estándar con capas Controller $\rightarrow$ Service $\rightarrow$ Repository.
* **Maqueta Hexagonal (`genesis-spring-hexagonal`):**
  - Implementa el patrón de **Puertos y Adaptadores**:
    - **Capa Core / Dominio:** Entidades y casos de uso (`usecase`) puros, desacoplados del framework y de la nube.
    - **Puertos de Entrada / Salida:** Interfaces funcionales.
    - **Adaptadores:** Controladores REST (`primary/input`), clientes WebClient/REST (`secondary/output`), repositorios y componentes de infraestructura.
* **Maqueta Serverless Agnóstica (`genesis-spring-serverless`):**
  - Reemplaza el generador clásico exclusivo de Azure Functions.
  - Implementa adaptadores intercambiables para desplegar el mismo código fuente en **Azure Functions** o en **AWS Lambda** (Java 21).
* **Config Server Agnóstico (`genesis-spring-configserver`):**
  - Capacidad de resolver propiedades y secretos conectándose a **Azure Key Vault** o a **AWS Secrets Manager** de forma transparente.

### 2.3. Modelo de Dependencias: BOM y Multi-Framework
* **`genesis-bom`:** Gestiona el parent POM corporativo, versiones de Java (Java 21 LTS), Spring Boot 3.x y dependencias oficiales para evitar conflictos de librerías.
* **`genesis-multi-framework`:** Distribuye librerías internas reutilizables y adaptadores de nube, centralizados en el repositorio corporativo JFrog Artifactory (`paks/genesis`).

### 2.4. Gestión de Seguridad y Tokens (M2M y On-Premise)
* **Librería Token M2M Agnóstica (`token-machine-to-machine`):**
  - Sustituye componentes legados dependientes de Azure Managed Identities.
  - Se apoya en Kubernetes / EKS Service Accounts (`Client Assertions`) federados con **Keycloak**.
  - Permite invocar gateways corporativos **3Scale** y APIs en Azure/AWS validando el Access Token en memoria y propagándolo vía interceptores.
* **Librería Token On-Premise (`genesis-spring-tokenonpremise-starter`):**
  - Encapsula la obtención de tokens de autorización para servicios internos heredados (Active Directory / APIs IBM).
  - Almacenamiento seguro del token refrescado: **Azure Table Storage** en Azure vs. **Amazon DynamoDB** en AWS.
  - Desencriptación de secretos maestros (`SaltKey`) usando Key Vault o Secrets Manager.

---

## 3. Puntos Clave de Genesis Parte 2: Frontend y MicroFrontends (MFE)

### 3.1. Problemática del Monolito Frontend Actual
1. **Acoplamiento y Tiempos Excesivos de Build:**
   - Aplicaciones monolíticas gigantescas donde cualquier cambio exige compilar todo el artefacto, generando pipelines lentos (afectando visores y módulos críticos).
2. **Riesgo Operativo en Pases a Producción (Blast Radius):**
   - Un error o fallo en un módulo secundario bloquea toda la aplicación y fuerza rollbacks masivos de la suite completa.
3. **Fricción en el Release Management:**
   - Equipos obligados a coordinar ramas y versiones complejas para poder certificar pequeñas mejoras.

### 3.2. Estrategia de MicroFrontends con Native Federation
* **¿Por qué Microfrontends?**
  - Descomposición en *mini-apps* independientes: cada microfrontend posee su propio repositorio Git, pipeline CI/CD, despliegue desacoplado (AWS S3 + CloudFront o Azure Blob Storage) y ciclo de vida autónomo.
* **Selección Tecnológica: Native Federation:**
  - Se selecciona **Native Federation** sobre Module Federation por su compatibilidad nativa con **Angular** y el compilador moderno **esbuild**, garantizando builds ultrarrápidos y soporte para estándares web abiertos.
* **Baseline Tecnológico:**
  - Modernización a versiones recientes de **Angular (Angular 18 / 20+)** y adopción del Design System corporativo **ETIP** (versión 6).
* **Aislamiento de Estilos y Web Components:**
  - Uso de Web Components / Shadow DOM o Scoped CSS para garantizar que los estilos de una mini-app no contaminen ni colisionen con los de la aplicación anfitriona (*Shell*).

### 3.3. Modelos de Composición Frontend
1. **Composición por Página (Page Composition):**
   - El Shell provee el marco y enruta rutas completas (`/billing`, `/maintenance`) hacia el microfrontend remoto (`remoteEntry.json`).
   - El microfrontend remoto asume el control del sub-enrutamiento interno de su página.
2. **Composición por Fragmento / Widget (Frame / Fragment Composition):**
   - Múltiples microfrontends coexisten simultáneamente dentro de la misma vista o dashboard (ej. tarjetas de métricas, widgets de estado, paneles laterales), orquestados dinámicamente por el Shell.

### 3.4. Comunicación y Contratos entre MicroFrontends
* **Canales de Comunicación:**
  1. *Shell $\rightarrow$ Remote:* Envío de propiedades iniciales (`props`: tokens JWT, perfil de usuario logueado, flags de permisos, identificadores de entidad) y funciones delegadas (redirecciones globales, logout).
  2. *Remote $\rightarrow$ Shell:* Notificaciones de eventos de navegación o actualización de cabeceras/título.
  3. *Remote $\rightarrow$ Remote (Desacoplado):* Comunicación estrictamente desacoplada a través del Event Bus corporativo.
* **Mecanismo del Event Bus:**
  - Basado en **Custom Events nativos de JavaScript** (`window.dispatchEvent` / `addEventListener`), evitando dependencias pesadas de librerías externas.
  - **Contratos Fuertemente Tipados:** Los payloads deben apegarse a interfaces TypeScript estrictas expuestas en los contratos del microfrontend para evitar mensajes no tipados o inconsistentes.

---

## 4. Matriz de Correspondencia de Términos (Phonetic Speech-to-Text Mapping)

Dado que las transcripciones de las reuniones fueron procesadas mediante motores automáticos de voz a texto (STT), los siguientes términos deben normalizarse al indexar y consultar:

| Término en Transcripción Bruta | Término Técnico Real / Normalizado | Contexto Técnico en Genesis |
| :--- | :--- | :--- |
| `TDP clic`, `PECLIM`, `D.P.C.`, `GameX` | **iTDP CLI** (antes TDP CLI) | CLI oficial de scaffolding de microservicios y maquetas |
| `gente insisten`, `DNAsis`, `gente no es` | **Genesis** / Framework Genesis | Framework transversal corporativo de Integratel / Telefónica |
| `exavonal`, `desagornar`, `segundo al` | **Hexagonal** / Arquitectura Hexagonal | Patrón Ports & Adapters para microservicios desacoplados |
| `server las`, `serverless` | **Serverless** (AWS Lambda / Azure Func) | Maqueta de ejecución basada en eventos sin servidor |
| `Kiclo`, `Kicklock` | **Keycloak** | Identity Provider corporativo para federación Kubernetes M2M |
| `SAP C3 scale`, `piste IBM`, `AP C3 scale`| **3Scale API Gateway** / IBM DataPower | Gateways corporativos de gestión de APIs y tokens |
| `table de storage`, `table storage` | **Azure Table Storage** | Almacenamiento NoSQL para tokens en nube Azure |
| `daín número de vintimí`, `daño de un` | **Amazon DynamoDB** | Base de datos NoSQL para tokens y catálogos en AWS |
| `surequivo`, `keyboard`, `Azure Equipo` | **Azure Key Vault** | Gestor de secretos corporativos en Azure |
| `secret manager` | **AWS Secrets Manager** | Gestor de secretos corporativos en AWS |
| `raccompt 2` | **Catálogo de Errores v2** | Motor centralizado de mapeo de excepciones y códigos de error |
| `native y el Chon`, `90 de el derecho` | **Native Federation** | Estrategia de federación de módulos en Angular / esbuild |
| `aplicación chain`, `aplicativa 80`, `chefe`| **Shell Application** | Aplicación contenedora/host orquestadora de microfrontends |
| `remotes`, `remote entry` | **Remotes (`remoteEntry.json`)** | Microfrontends desacoplados expuestos dinámicamente |
| `hitframe`, `página fragmento` | **Frame / Fragment Composition** | Modelo de composición de múltiples MFE en un solo dashboard |
| `ETIP versión 6`, `Angola 22` | **ETIP v6 / Angular Moderno** | Design System corporativo y versión de Angular target |

---

## 5. Tabla de Consulta Rápida para Agentes de IA

| Pregunta / Necesidad Técnica | Sección Genesis de Referencia | Directiva de Arquitectura Target |
| :--- | :--- | :--- |
| **¿Cómo crear un microservicio nuevo?** | Genesis Parte 1 (`itdp-cli`) | Ejecutar `itdp-cli` para descargar arquetipo MVC o Hexagonal con parent POM `genesis-bom`. |
| **¿Cómo desplegar funciones en nube?** | Genesis Parte 1 (`genesis-spring-serverless`) | Usar maqueta Serverless con adaptadores agnósticos para AWS Lambda o Azure Functions. |
| **¿Cómo autenticar microservicios M2M?** | Genesis Parte 1 (`token-machine-to-machine`) | Federar Service Account en Kubernetes con Keycloak y consumir 3Scale. |
| **¿Cómo consumir APIs legacy On-Premise?** | Genesis Parte 1 (`genesis-spring-tokenonpremise-starter`) | Consumir starter; en AWS el token se guarda en DynamoDB y los secretos en Secrets Manager. |
| **¿Cómo modularizar una app Angular?** | Genesis Parte 2 (MicroFrontends) | Crear Shell + Remotes desacoplados usando Native Federation con Angular y ETIP v6. |
| **¿Cómo comunicar dos microfrontends?** | Genesis Parte 2 (Event Bus) | Usar Custom Events sobre `window` con contratos TypeScript fuertemente tipados; no acoplar estado directo. |
