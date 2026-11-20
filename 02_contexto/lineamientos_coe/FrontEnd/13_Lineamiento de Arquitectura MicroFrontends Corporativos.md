---
title: "Lineamiento de Arquitectura: MicroFrontends Corporativos"
module: "FrontEnd"
source_html: "13.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Frontend?](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/what-is-frontend/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/roadmap/)

---

# Lineamiento de Arquitectura: MicroFrontends Corporativos[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

| Metadato | Detalle |
| --- | --- |
| **Documento** | Lineamiento Corporativo de MicroFrontends con Native Federation y Ecosistema Heterogéneo |
| **Área** | Dirección de Arquitectura Digital / Transformación TI |
| **Versión** | 2.0 |
| **Estado** | Aprobado / Vigente |
| **Ecosistema** | Angular 21 / Stencil / Native Federation / pnpm / AWS |

---

## 1. Control de Versiones[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

| Versión | Fecha | Descripción del Cambio | Responsable |
| --- | --- | --- | --- |
| 1.0 | 19/11/2024 | Versión inicial basada en Webpack 5 y Angular Modules | Fabio Colan |
| 2.0 | 29/10/2026 | Evolución a Native Federation (ESM nativo sin Webpack), soporte de Angular 21 Standalone, estandarización con Node 24 LTS, gestor pnpm, estructura con directorio `/cfg` para devops, integración con librerías corporativas (`@tdp/va-core`, `@tdp/ng-commons`, `@tdp/st-design-components`) y arquitectura de despliegue consolidada en AWS (S3 + CloudFront OAC/CORS). | Dirección de Arquitectura Digital |

---

## 2. Resumen Ejecutivo[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

El presente lineamiento establece los principios arquitecturales, directrices de ingeniería y estándares técnicos de observabilidad para el desarrollo y despliegue de aplicaciones frontend distribuidas bajo el paradigma de **MicroFrontends (MFE)**.

La solución evoluciona de empaquetadores monolíticos basados en Webpack hacia **Native Federation** sustentado en módulos estándares de ECMAScript (**ESM / browser-native imports**) y compilación acelerada (**Vite / Angular Application Builder con esbuild**).

Bajo una topología **multirrepositorio**, se definen dos arquetipos base corporativos:
* **`ng-genesis-mf-shell-archetype`**: Aplicación Host orquestadora construida en Angular 21.
* **`ng-genesis-mf-archetype`**: Remotes federados desarrollados en Angular 21 (vistas de negocio) integrados de forma desacoplada y agnóstica.

---

## 3. Propósito y Alcance[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

- **Propósito:** Proveer un estándar corporativo homogéneo que garantice la autonomía de ciclo de vida (desarrollo, pruebas, despliegue independiente sin *build-time lock-in*), interoperabilidad framework-agnóstica (Angular/React), resiliencia, alta eficiencia de red y cumplimiento de las directivas de seguridad corporativas.
- **Alcance:** Aplica de forma mandataria a todas las células ágiles, proveedores de software y equipos de ingeniería frontend que desarrollen o mantengan canales digitales dentro de la organización.

---

## 4. Stack Tecnológico Estándar y Restricciones de Entorno[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

| Componente | Estándar Obligatorio | Justificación Técnica |
| --- | --- | --- |
| **Runtime** | **Node.js 24 LTS** | Restricción corporativa mandatoria para pipelines y desarrollo local. Provee soporte nativo optimizado de ESM, Web Crypto y rendimiento del motor V8. |
| **Package Manager** | **pnpm (>= 9.x)** | Sustituto estricto de npm/yarn. Aislamiento estricto de dependencias mediante enlaces duros (*hard links/symlinks*), erradicando el acceso fantasma (*phantom dependencies*) y optimizando el tiempo de construcción en pipelines. |
| **Motor de Federación** | **Native Federation** (`@angular-architects/native-federation` y `@module-federation/vite`) | Basado en estándares web nativos (Import Maps / ESM dinámico). Elimina el acoplamiento a Webpack y habilita el uso de `esbuild` y `Vite`. |
| **Framework Shell / MF1** | **Angular 21** | Basado en Standalone Components, Signals y `provideRouter`. |
| **Design System** | **`@tdp/st-design-components`** | Web Components compilados con Stencil, universales e interoperables entre Angular, React o Vanilla JS sin disparidades visuales. |
| **Librerías Core** | **`@tdp/va-core`**, **`@tdp/ng-commons`** | Singleton corporativo en memoria que provee el bus reactivo (`VaEventBus`), adaptadores de sesión y clientes de autenticación. |

---

## 5. Estructura de Directorios Estandarizada[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

Todo repositorio (Shell o Remote) debe acogerse a la convención corporativa de configuración limpia. Los archivos de build y tooling residen en la raíz, dejando el directorio `/cfg` exclusivamente para artefactos de gobierno y calidad.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 | <nombre-arquetipo>/ ├── .husky/                            # Git hooks corporativos (pre-commit, commit-msg) ├── cfg/                               # Directorio reservado exclusivamente para calidad │   └── sonar-project.properties       # Configuración de escaneo SonarQube / Quality Gate │   └── devops.properties              # Configuración para despliegue de pipelines en Jenkins ├── public/                            # Recursos estáticos servidos directamente │   └── config/ │       └── federation.manifest.json   # Manifiesto de remotes para desarrollo local ├── src/                               # Código fuente de la aplicación │   ├── app/ │   │   ├── core/                      # Servicios transversales, guards y adaptadores │   │   └── ...                        # Componentes y rutas según el framework │   ├── environments/                  # Environments locales y productivos │   │   ├── environment.development.ts # Apunta a rutas relativas/locales │   │   └── environment.ts             # Apunta a CDNs externos (CloudFront) │   ├── bootstrap.ts / bootstrap.tsx   # Entry point de renderizado/ciclo de vida │   └── main.ts / main.tsx             # Inicializador de Native Federation ├── .editorconfig ├── .gitignore ├── .npmrc                             # Configuración del registro Artifactory corporativo ├── angular.json                       # Configuración de compilación (esbuild) ├── federation.config.js               # Contrato de Native Federation (Angular) ├── package.json                       # Manifiesto pnpm y scripts ├── pnpm-lock.yaml                     # Lockfile estricto corporativo └── tsconfig.json                      # Configuración de TypeScript en modo estricto |
| --- | --- |

---

## 6. Modelos de Composición: Page vs. Fragment[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

El ecosistema distingue dos naturalezas de Microfrontends:

1. **Page (MFE de Página Completa / Basado en Rutas):**

  - El MFE es dueño absoluto del viewport principal asignado a una ruta (`/billing`, `/tickets`).
  - En Angular se integra nativamente en el `loadChildren` del router delegando su propio árbol de rutas.

![Page Composite](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/microfrontend-native-fed/page_composite.png)

1. **Fragment (MFE Widget / Componente Incrustado):**

  - Coexiste junto a otros fragmentos dentro de una misma pantalla (ej. un Dashboard orquestado por el Shell).
  - No gobierna la URL del navegador. Se renderiza dentro de un elemento DOM contenedor (`HTMLElement`) facilitado por el Shell mediante contratos de ciclo de vida (`mount`/`unmount`).

![Fragment Composite](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/microfrontend-native-fed/fragment_composite.png)

---

## 7. Contratos de Integración y Federación[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

### 7.1. Configuración de Federación (`federation.config.js`)[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

Para garantizar la compatibilidad entre el Host y los Remotes, evitar la duplicación de dependencias en tiempo de ejecución y salvaguardar la coherencia de estado, ambos arquetipos deben alinear sus contratos de compartición (*shared dependencies*).

#### 7.1.1. Configuración en el Remote (`ng-genesis-mf-archetype`)[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

El Remote declara su identificador canónico, el artefacto de entrada (`remoteEntry.json`), los módulos o componentes que expone y las librerías singleton corporativas:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 | // federation.config.js (Remote: ng-genesis-mf-archetype / mf1-billing) const { withNativeFederation, shareAll } = require('@angular-architects/native-federation/config');  module.exports = withNativeFederation({   name: 'mf1-billing',   filename: 'remoteEntry.json',   exposes: {     './Routes': './src/app/billing/billing.routes.ts',     './SummaryFragment': './src/app/billing/widgets/summary.component.ts'   },   shared: {     ...shareAll({ singleton: true, strictVersion: true, requiredVersion: 'auto' }),     '@tdp/va-core': { singleton: true, strictVersion: false },     '@tdp/ng-commons': { singleton: true, strictVersion: false },     '@tdp/st-design-components': { singleton: true, strictVersion: false }   } }); |
| --- | --- |

#### 7.1.2. Configuración en la Shell (`ng-genesis-mf-shell-archetype`)[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

La aplicación Host orquestadora no expone submódulos propios, pero debe definir estrictamente el mismo esquema de dependencias compartidas para actuar como proveedor principal de las instancias singleton:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 | // federation.config.js (Shell: ng-genesis-mf-shell-archetype) const { withNativeFederation, shareAll } = require('@angular-architects/native-federation/config');  module.exports = withNativeFederation({   shared: {     ...shareAll({ singleton: true, strictVersion: true, requiredVersion: 'auto' }),     '@tdp/va-core': { singleton: true, strictVersion: false },     '@tdp/ng-commons': { singleton: true, strictVersion: false },     '@tdp/st-design-components': { singleton: true, strictVersion: false }   } }); |
| --- | --- |

---

### 7.2. Inicialización en Runtime y Manifiesto Local en la Shell[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

#### 7.2.1. Entrada Principal de Ejecución (`main.ts`)[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

En la Shell, la inicialización del motor de Native Federation debe resolverse de forma asíncrona previo a la carga y arranque del módulo bootstrap de Angular:

```
```

```
```

| 1 2 3 4 5 6 7 | // src/main.ts (Shell: ng-genesis-mf-shell-archetype) import { initFederation } from '@angular-architects/native-federation';  initFederation('config/federation.manifest.json')   .catch((err) => console.error('Error al inicializar Native Federation en Shell:', err))   .then(() => import('./bootstrap'))   .catch((err) => console.error('Error al arrancar la aplicación:', err)); |
| --- | --- |

#### 7.2.2. Manifiesto Local de Remotes (`federation.manifest.json`)[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

Para el entorno local (`environment.development.ts`), los microfrontends registrados se declaran en el manifiesto estático ubicado en `public/config/`:

```
```

```
```

| 1 2 3 4 | // public/config/federation.manifest.json (Shell) {   "mf1-billing": "http://localhost:4201/remoteEntry.json" } |
| --- | --- |

---

### 7.3. Integración y Consumo de Remotes en la Shell[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

#### 7.3.1. Modelo Page: Enrutamiento con Carga Perezosa (`app.routes.ts`)[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

La Shell resuelve la navegación hacia las vistas completas de los microfrontends mediante la función `loadRemoteModule` integrada con `loadChildren` del router de Angular 21 Standalone:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 | // src/app/app.routes.ts (Shell) import { Routes } from '@angular/router'; import { loadRemoteModule } from '@angular-architects/native-federation';  export const routes: Routes = [   {     path: '',     redirectTo: 'billing',     pathMatch: 'full'   },   {     path: 'billing',     loadChildren: () =>       loadRemoteModule('mf1-billing', './Routes')         .then((m) => m.BILLING_ROUTES)   },   {     path: '**',     loadComponent: () =>       import('./core/pages/not-found/not-found.component').then((m) => m.NotFoundComponent)   } ]; |
| --- | --- |

#### 7.3.2. Modelo Fragment: Carga Dinámica de Componentes / Widgets[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

Para la composición de fragmentos o widgets (ej. Dashboard con múltiples slots), la Shell realiza la carga dinámica del componente remoto mediante `loadRemoteModule` e instanciación a través de `ViewContainerRef`:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 | // src/app/pages/dashboard/dashboard.component.ts (Shell) import { Component, OnInit, ViewChild, ViewContainerRef } from '@angular/core'; import { loadRemoteModule } from '@angular-architects/native-federation';  @Component({   selector: 'app-dashboard',   standalone: true,   template: `     <div class="dashboard-container">       <h1>Panel Corporativo</h1>       <!-- Contenedor dinámico donde se incrusta el Fragment remoto -->       <div class="widget-slot">         <ng-container #summaryWidgetContainer></ng-container>       </div>     </div>   ` }) export class DashboardComponent implements OnInit {   @ViewChild('summaryWidgetContainer', { read: ViewContainerRef, static: true })   widgetContainer!: ViewContainerRef;    async ngOnInit(): Promise<void> {     try {       // Carga dinámica del Fragment expuesto por el Remote       const remoteModule = await loadRemoteModule('mf1-billing', './SummaryFragment');        // Instanciación del componente Standalone dentro del slot DOM       this.widgetContainer.clear();       this.widgetContainer.createComponent(remoteModule.SummaryComponent);     } catch (error) {       console.error('Error al cargar el fragmento remoto ./SummaryFragment:', error);     }   } } |
| --- | --- |

---

## 8. Patrones de Comunicación Inter-MFE[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

Queda expresamente restringido el uso de `localStorage`, `sessionStorage` o `IndexedDB` como canales de mensajería reactiva en tiempo real (debido a limitaciones de bloqueo en el main thread, falta de soporte sincrónico entre pestañas del mismo origen y restricciones cross-domain).

Se establecen tres mecanismos estandarizados:

![Comunicacion MFE](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/microfrontend-native-fed/patrones_comunicacion.jpg)

### 8.1. Shell hacia MFE (Contexto Inicial y Parámetros)[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

Se realiza a través de las propiedades inyectadas en la función `mount(el, props)` o bindings de entrada. El Shell inyecta el token de acceso, datos del usuario activo y configuración de canal.

### 8.2. MFE hacia Shell (Acciones de Nivel Superior)[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

Se realiza mediante callbacks pasados como props por el Shell (`onNavigateTo(url)`, `onSessionExpired()`), delegando la navegación global al router principal.

### 8.3. MFE hacia MFE (Desacoplado y Asíncrono)[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

Se implementa mediante el **`VaEventBus`** provisto por `@tdp/va-core` (singleton compartido en memoria basado en RxJS) o, en su defecto, eventos desacoplados del DOM (`window.CustomEvent` con directivas `bubbles: true, composed: true`):

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 | // Emisión desde React 19 o Angular 21: import { VaEventBus } from '@tdp/va-core'; VaEventBus.getInstance().emit('BILLING_INVOICE_PAID', { invoiceId: 'REC-2026-99', amount: 129.50 });  // Recepción y suscripción en Angular 21: VaEventBus.getInstance().on<{ invoiceId: string }>('BILLING_INVOICE_PAID')   .pipe(takeUntilDestroyed())   .subscribe(payload => {     this.refreshAccountBalance(payload.invoiceId);   }); |
| --- | --- |

---

## 9. Manifiesto Dinámico y Despliegues Canarios / Beta[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

El Shell no debe recompilarse al alternar entornos o activar versiones experimentales. La federación se resuelve mediante manifiestos dinámicos en tiempo de ejecución:

1. **Entorno Local (Dev):** `environment.development.ts` apunta a `config/federation.manifest.json` relativo (resolviendo puertos `localhost`).
2. **Entornos Cloud (Prod/QA):** `environment.ts` apunta a una URL absoluta en un CDN externo (ej. `https://config-cdn.organizacion.com/mfe/federation.manifest.json`).
3. **Versiones Beta / Canarios por Perfil:** El Shell evalúa los *claims* o grupos del token de sesión (`access_token`) mediante un inicializador de aplicación, alternando la URL del `remoteEntry.json` de producción hacia la versión Beta sin impactar a los usuarios generales:

```
```

```
```

| 1 2 3 4 5 6 | const isBetaTester = tokenClaims?.groups?.includes('PILOT_BETA_GROUP'); const remoteEntryUrl = isBetaTester    ? 'https://beta-cdn.organizacion.com/mf1/remoteEntry.json'   : 'https://prod-cdn.organizacion.com/mf1/remoteEntry.json';  await initFederation({ 'mf1-billing': remoteEntryUrl }); |
| --- | --- |

---

## 10. Arquitectura de Despliegue en AWS (Consolidada)[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

Para cumplir con la gobernanza de costos en la nube y aislar las políticas de seguridad y caché, se adopta el modelo **2 Distribuciones de CloudFront + 1 S3 Bucket Consolidado**:

![Arquitectura Despliegue AWS](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/microfrontend-native-fed/arq_despliegue_aws.jpg)

### Reglas de Infraestructura[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

1. **S3 Bucket Único Privado:** Bloqueo de acceso público al 100% (*Block Public Access: ON*). Prohibido el uso de Static Website Hosting.
2. **CloudFront OAC (Origin Access Control):** Firma criptográfica SigV4 mandataria para autorizar lecturas desde CloudFront hacia S3.
3. **CloudFront Shell (`ng-genesis-mf-shell-archetype`):**

  - Apunta al bucket con `OriginPath: /shell`.
  - Reglas de error personalizadas: Códigos `403` y `404` redirigen a `/index.html` con código de respuesta `200 OK` (requerido para el soporte SPA de Angular Router).

4. **CloudFront MFEs (`ng-genesis-mf-archetype`):**

  - Apunta al bucket con `OriginPath: /mfes`.
  - **CORS Obligatorio:** Integra una política de cabeceras (`ResponseHeadersPolicy`) con `Access-Control-Allow-Origin: *` (o dominios corporativos específicos) y métodos `GET, HEAD, OPTIONS`.

---

## 11. Gobernanza y Calidad de Código[](13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)

- **Estandarización de Herramientas:** Queda prohibida la ejecución de comandos `npm install` en repositorios federados; el pipeline rechazará construcciones que no contengan `pnpm-lock.yaml`.
- **Calidad y SonarQube:** Todo análisis estático se parametriza desde `cfg/sonar-project.properties`. No se permitirá el paso a producción de ningún MFE que incumpla el *Quality Gate* corporativo (cobertura unitaria mínima del 80% y 0 vulnerabilidades bloqueantes).
- **Compatibilidad Semántica:** Todo cambio en los esquemas de eventos o en los contratos de interfaces expuestas debe ceñirse a Versionado Semántico (SemVer). Las versiones que introduzcan cambios destructivos (*breaking changes*) deben soportar un período de deprecación de al menos una versión menor anterior.
