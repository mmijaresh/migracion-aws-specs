---
title: "Update Angular 9v a v21"
module: "FrontEnd"
source_html: "11.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Frontend?](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/what-is-frontend/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/roadmap/)

---

# Update Angular 9v a v21[](11_Update%20Angular%209v%20a%20v21.md)

En el presente documento se describe el funcionamiento de la migración del framework de Angular desde su versión 9 hasta la 21.

## 1. CONTROL DE VERSIONES DEL DOCUMENTO[](11_Update%20Angular%209v%20a%20v21.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 01/10/2020 | Documento inicial | Samuel Ospina |
| 1.1 | 01/10/2021 | Agregando cuado de compatibilidad | Fabio Colan |
| 1.2 | 14/01/2025 | Actualización de Angular 15 a la 18 | Fabio Colan |
| 1.3 | 06/10/2026 | Actualización de Angular 18 a la 21 | Jorge Lopez |

## 2. Resumen Ejecutivo[](11_Update%20Angular%209v%20a%20v21.md)

En el presente documento se describen como actualizar las aplicaciones desarrolladas con Angular  una version inferior a un aversion superior. 

## 3. Propósito[](11_Update%20Angular%209v%20a%20v21.md)

El propósito de este documento es que las diferentes mesas de trabajo aprendan como actualiza angular a la ultima versión en este caso seria la versión 21.  En este caso iniciando desde una versión 8.

## 4. Migración de 8 a 9[](11_Update%20Angular%209v%20a%20v21.md)

Para realizar la migración progresiva desde la versión 8 a la 9 realizar los siguientes pasos, y luego de la migración probablemente debemos terminar de configurar las librerías externas de Angular

### 4.1. Pre-Requisitos[](11_Update%20Angular%209v%20a%20v21.md)

- Node 10.13 o Superior.
- Cambiar Renderer a Renderer2
- Usar Importaciones dinámicas, cambiar:

```
```

```
```

| 1 2 3 4 5 | Const routes: Routes = [{     path: 'lazy',_     // The following string syntax for loadChildren is deprecated_     loadChildren: './lazy/lazy.module#LazyModule',_   }]; |
| --- | --- |

Por: 

```
```

```
```

| 1 2 3 4 5 | const routes: Routes = [{     path: 'lazy',     // The new import() syntax     loadChildren: () => import('./lazy/lazy.module').then(m => m.LazyModule)   }]; |
| --- | --- |

- Eliminar del angular.json es5BrowserSupport y en el tsconfig.json cambiar target a es2015. 

### 4.2. Iniciando la Actualización[](11_Update%20Angular%209v%20a%20v21.md)

- Aplicar el siguiente comando: `cmd /C "set "NG_DISABLE_VERSION_CHECK=1" && npx @angular/cli@8 update @angular/cli@8 @angular/core@8"`
- Luego ejecutar el siguiente comando: `cmd /C "set "NG_DISABLE_VERSION_CHECK=1" && npx @angular/cli@9 update @angular/cli@9 @angular/core@9"`

- Ya tienes instalado *TypeScript 3.8*, en donde el compilador va a verificar mas cosas por el cual te invitamos a revisar el uso de la versión [TypeScript 3.7](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-3-7.html) a la [TypeScript 3.8](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-3-8.html).

- Si tu proyecto depende de librerías especificas de Angular, puedes entrar a este link y verificar como migrarlas; [https://v9.angular.io/guide/updating-to-version-9](https://v9.angular.io/guide/updating-to-version-9)

- Si utilizar ngForm debes cambiarlo por **ng-form**.

### 4.3. Después de la actualización[](11_Update%20Angular%209v%20a%20v21.md)

- Angular 9 introduce **$localize()** para utilizarlo utilizar `ng add @angular/localize`

- Para Pruebas Unitarias utilizar TestBed.get por TestBed.inject 

| | |
|Ver.| Link|
|Migración 9|[https://v9.angular.io/guide/updating-to-version-9](https://v9.angular.io/guide/updating-to-version-9)|

## 5. Migración de 9 a 10.[](11_Update%20Angular%209v%20a%20v21.md)

Para realizar la migración progresiva desde la versión 9 a la 10 realizar los siguientes pasos, y luego de la migración probablemente debemos terminar de configurar las librerías externas de Angular

### 5.1. Pre-Requisitos[](11_Update%20Angular%209v%20a%20v21.md)

- Node 12 o Superior.
- Si se utiliza entryComponents se deben remover de los Módulos al igual que **ANALYZE_FOR_ENTRY_COMPONENTS**.

### 5.2. Iniciando la Actualización[](11_Update%20Angular%209v%20a%20v21.md)

- Aplicar el siguiente comando: `npx @angular/cli@10 update @angular/core@10 @angular/cli@10`
- Cambiar el nombre del archivo **.browserslistrc** por **.browserslist**.
- Ahora tenemos actualizado TypeScript de la Version3.8 a [TypeScript 3.9](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-3-9.html).
- En los Angular Form no se utiliza mas la escucha de eventos para los tipos Number por el cual se debe aplicar [input events](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/input_event).
- Para las validaciones en los formularios con minLength y maxLength se utilizara length  en los controles del formulario.

### 5.3. Después de la actualización[](11_Update%20Angular%209v%20a%20v21.md)

No existen consideraciones después de la actualización 

## 6. Migración de 10 a 11[](11_Update%20Angular%209v%20a%20v21.md)

Para realizar la migración progresiva desde la versión 10 a la 11 realizar los siguientes pasos, y luego de la migración probablemente debemos terminar de configurar las librerías externas de Angular 

### 6.1. Pre-Requisitos[](11_Update%20Angular%209v%20a%20v21.md)

- Node 12 o Superior. 

### 6.2. Iniciando la Actualización[](11_Update%20Angular%209v%20a%20v21.md)

- Corre este comando: `ng update @angular/core@11 @angular/cli@11`
- Utiliza la version [TypeScript 4.0](https://devblogs.microsoft.com/typescript/announcing-typescript-4-0).
- Los soporte para  IE9, IE10, y IE en mobile  se ha removido.
- En la encapsulación de componentes **ViewEncapsulation** Native fue removido. 
- La directivas **@angular/forms** ya no retorna any[] para los validators y asyncValidators, para el cual si se utilizan se debe colocar los types adecuados. 
- **@angular/platform-webworker** y **@angular/platform-webworker-dynamic** se deprecaron en la **version 8** 
- Si utilizas en FormControl los async validators en tiempo de inicializavion de los FormControl, FormGroup y FormArray, el estado previo ya no se emite al completar el validador.

### 6.3. Después de la actualización[](11_Update%20Angular%209v%20a%20v21.md)

No existes consideraciones después de la actualización 

## 7. Migración de 11 a 12[](11_Update%20Angular%209v%20a%20v21.md)

Para realizar la migración progresiva desde la versión 11 a la 12 realizar los siguientes pasos, y luego de la migración probablemente debemos terminar de configurar las librerías externas de Angular 

### 7.1. Pre-Requisitos[](11_Update%20Angular%209v%20a%20v21.md)

- Node 12 o Superior. 

### 7.2. Iniciando la Actualización[](11_Update%20Angular%209v%20a%20v21.md)

- Corre este comando: `ng update @angular/core@12 @angular/cli@12`
- Utiliza la version  [TypeScript 4.2](https://devblogs.microsoft.com/typescript/announcing-typescript-4-2).
- El soporte a IE11 ha sido descontinuado. Ver mas detalles aqui [RFC for IE11 removal](https://github.com/angular/angular/issues/41840). 
- Para hacer builds para producción utilizar el siguiente comando `ng update @angular/cli@12 --migrate-only production-by-default`
- Si utilizas min y max en `<input type="number">` ya no dispararan lógica de validacion 

### 7.3. Después de la actualización[](11_Update%20Angular%209v%20a%20v21.md)

No existes consideraciones después de la actualización 

## 8. Migración de 12 a 13[](11_Update%20Angular%209v%20a%20v21.md)

Para realizar la migración progresiva desde la versión 12 a la 13 realizar los siguientes pasos, y luego de la migración probablemente debemos terminar de configurar las librerías externas de Angular. 

### 8.1. Pre-Requisitos[](11_Update%20Angular%209v%20a%20v21.md)

- Node 12.20 o Superior. 

### 8.2. Iniciando la Actualización[](11_Update%20Angular%209v%20a%20v21.md)

- Corre este comando: `ng update @angular/core@13 @angular/cli@13`
- Actualizar a TypeScript 4.4.
- Se puede desactivar la navegación con routerLink pasando el valorundefined y  null.
- Ya no es necesario utilizar rutas *lazy-loading* seteando **loadChildren**, se debe utiliza sentencias Dynamic ESM import.

### 8.3. Después de la actualización[](11_Update%20Angular%209v%20a%20v21.md)

No existes consideraciones después de la actualización 

## 9. Migración de 13 a 14[](11_Update%20Angular%209v%20a%20v21.md)

Para realizar la migración progresiva desde la versión 13 a la 14 realizar los siguientes pasos, y luego de la migración probablemente debemos terminar de configurar las librerías externas de Angular. 

### 9.1. Pre-Requisitos[](11_Update%20Angular%209v%20a%20v21.md)

- Nodejs 14.15 o superior.
- TypeScript 4.6

### 9.2. Iniciando la Actualización[](11_Update%20Angular%209v%20a%20v21.md)

- Corre este comando: `ng update @angular/core@14 @angular/cli@14`
- Actualizar a [TypeScript 4.6](https://devblogs.microsoft.com/typescript/announcing-typescript-4-6). 
- Retirar  **aotSummaries** de **TestBed** ya que Angular ya no los necesita en *Ivy*.

### 9.3. Después de la actualización[](11_Update%20Angular%209v%20a%20v21.md)

No existes consideraciones después de la actualización.

## 10. Migración de 14 a 15[](11_Update%20Angular%209v%20a%20v21.md)

Para realizar la migración progresiva desde la versión 14 a la 15 realizar los siguientes pasos, y luego de la migración probablemente debemos terminar de configurar las librerías externas de Angular. 

### 10.1. Pre-Requisitos[](11_Update%20Angular%209v%20a%20v21.md)

- Nodejs 14.20 o superior.
- TypeScript 4.8 o superior.

### 10.2. Iniciando la Actualización[](11_Update%20Angular%209v%20a%20v21.md)

- Actualizar a [TypeScript 4.8](https://devblogs.microsoft.com/typescript/announcing-typescript-4-8).
- Corre este comando: `ng update @angular/core@15 @angular/cli@15`
- En el archivo **tsconfig.json** de su aplicación, elimine **enableIvy**. En v15, Ivy es el único motor de renderizado, por lo que no se requiere **enableIvy**.

### 10.3. Después de la actualización[](11_Update%20Angular%209v%20a%20v21.md)

Después de actualizar su aplicación a v15, revise visualmente su aplicación y sus interacciones para asegurarse de que todo funcione como debería.
No existes consideraciones después de la actualización.

## 11. Migración de 15 a 16[](11_Update%20Angular%209v%20a%20v21.md)

Para realizar la migración progresiva desde la versión 15 a la 16 realizar los siguientes pasos, y luego de la migración probablemente debemos terminar de configurar las librerías externas de Angular. 

### 11.1. Pre-Requisitos[](11_Update%20Angular%209v%20a%20v21.md)

- Nodejs 16 o superior.
- TypeScript 4.9.3 o superior.

### 11.2. Iniciando la Actualización[](11_Update%20Angular%209v%20a%20v21.md)

- Actualizar a [TypeScript 4.9](https://devblogs.microsoft.com/typescript/announcing-typescript-4-9).
- Corre este comando: `ng update @angular/core@16 @angular/cli@16`

### 11.3. Después de la actualización[](11_Update%20Angular%209v%20a%20v21.md)

Después de actualizar su aplicación a v16, revise visualmente su aplicación y sus interacciones para asegurarse de que todo funcione como debería.
No existes consideraciones después de la actualización.

## 12. Migración de 16 a 17[](11_Update%20Angular%209v%20a%20v21.md)

Para realizar la migración progresiva desde la versión 16 a la 17 realizar los siguientes pasos, y luego de la migración probablemente debemos terminar de configurar las librerías externas de Angular. 

### 12.1. Pre-Requisitos[](11_Update%20Angular%209v%20a%20v21.md)

- Nodejs 18 o superior.
- TypeScript 5.2 o superior.

### 12.2. Iniciando la Actualización[](11_Update%20Angular%209v%20a%20v21.md)

- Actualizar a [TypeScript 5.2](https://devblogs.microsoft.com/typescript/announcing-typescript-5-2).
- Corre este comando: `ng update @angular/core@17 @angular/cli@17`
- Angular ahora elimina automáticamente los estilos de los componentes destruidos, Para manternerlo cambiar el valor de la propiedad **REMOVE_STYLES_ON_COMPONENT_DESTROY** a **false**.
- Si deseas que las rutas secundarias de las rutas **loadComponent** hereden datos de su padre, especifica el **paramsInheritanceStrategy** como **always**, ahora se establece en **emptyOnly**.

### 12.3. Después de la actualización[](11_Update%20Angular%209v%20a%20v21.md)

Después de actualizar su aplicación a v16, revise visualmente su aplicación y sus interacciones para asegurarse de que todo funcione como debería.
No existes consideraciones después de la actualización.

## 13. Migración de 17 a 18[](11_Update%20Angular%209v%20a%20v21.md)

Para realizar la migración progresiva desde la versión 17 a la 18 realizar los siguientes pasos, y luego de la migración probablemente debemos terminar de configurar las librerías externas de Angular. 

### 13.1. Pre-Requisitos[](11_Update%20Angular%209v%20a%20v21.md)

- Nodejs 18 o superior.
- TypeScript 5.4 o superior.

### 13.2. Iniciando la Actualización[](11_Update%20Angular%209v%20a%20v21.md)

- Actualizar a [TypeScript 5.4](https://devblogs.microsoft.com/typescript/announcing-typescript-5-4).
- Corre este comando: `ng update @angular/core@18 @angular/cli@18`

### 13.3. Después de la actualización[](11_Update%20Angular%209v%20a%20v21.md)

Después de actualizar su aplicación a v18, revise visualmente su aplicación y sus interacciones para asegurarse de que todo funcione como debería.
No existes consideraciones después de la actualización.

## 14. Migración de 18 a 19[](11_Update%20Angular%209v%20a%20v21.md)

Para realizar la migración progresiva desde la versión 18 a la 19 realizar los siguientes pasos, y luego de la migración probablemente debemos terminar de configurar las librerías externas de Angular.

### 14.1. Pre-Requisitos[](11_Update%20Angular%209v%20a%20v21.md)

- Nodejs 18.19.1, 20.11.1 o 22.0.0 o superior.
- TypeScript 5.5 o superior (compatible con TypeScript 5.5 y 5.6).

### 14.2. Iniciando la Actualización[](11_Update%20Angular%209v%20a%20v21.md)

- Actualizar a [TypeScript 5.6](https://devblogs.microsoft.com/typescript/announcing-typescript-5-6).
- Corre este comando: `ng update @angular/core@19 @angular/cli@19`
- **Componentes Standalone por defecto**: En Angular 19, los componentes, directivas y pipes son standalone por defecto (`standalone: true`). El schematic de migración añade automáticamente `standalone: false` a los componentes existentes basados en `NgModule` para preservar compatibilidad sin romper la compilación.
- **Efectos reactivos (`effect`)**: Se remueve el flag `allowSignalWrites`. Ahora es posible escribir en signals dentro de `effect()` por defecto sin requerir configuración adicional.
- **Nuevas primitivas de reactividad**:

  - `linkedSignal()`: Signal enlazado a un cálculo de origen que permite modificaciones locales.
  - `resource()` y `rxResource()`: APIs declarativas para carga asíncrona de datos integradas con Signals y RxJS.

- **SSR e hidratación**: La repetición de eventos (`eventReplay`) viene habilitada por defecto en aplicaciones con hidratación activa.

### 14.3. Después de la actualización[](11_Update%20Angular%209v%20a%20v21.md)

Después de actualizar su aplicación a v19, revise visualmente su aplicación, valide las pruebas unitarias (`ng test`) y asegúrese de actualizar dependencias de soporte (Angular Material, NgRx, etc.) a la versión 19.

## 15. Migración de 19 a 20[](11_Update%20Angular%209v%20a%20v21.md)

Para realizar la migración progresiva desde la versión 19 a la 20 realizar los siguientes pasos, y luego de la migración probablemente debemos terminar de configurar las librerías externas de Angular.

### 15.1. Pre-Requisitos[](11_Update%20Angular%209v%20a%20v21.md)

- Nodejs 20.19.0, 22.12.0 o 24.0.0 o superior.
- TypeScript 5.8 o superior.

### 15.2. Iniciando la Actualización[](11_Update%20Angular%209v%20a%20v21.md)

- Actualizar a [TypeScript 5.8](https://devblogs.microsoft.com/typescript/announcing-typescript-5-8).
- Corre este comando: `ng update @angular/core@20 @angular/cli@20`
- **Estabilización del ecosistema Signals**: Las APIs reactivas como `effect`, `linkedSignal` y `toSignal` alcanzan estabilidad definitiva para entornos productivos.
- **Zoneless Change Detection**: La arquitectura sin dependencia de `zone.js` (`provideExperimentalZonelessChangeDetection`) alcanza madurez en Developer Preview, permitiendo optimizar el rendimiento y reducir el bundle size.
- **HMR en plantillas por defecto**: Hot Module Replacement activo de manera predeterminada para desarrollo en local (`ng serve`).
- **Angular CLI optimizado**: Los generadores del CLI omiten sufijos redundantes por defecto y aplican verificación de tipos más estricta en tiempo de compilación.

### 15.3. Después de la actualización[](11_Update%20Angular%209v%20a%20v21.md)

Después de actualizar su aplicación a v20, verifique el correcto funcionamiento de las vistas, asegure la ejecución de pruebas unitarias y e2e, y compruebe la compatibilidad de librerías de terceros con Angular 20.

## 16. Migración de 20 a 21[](11_Update%20Angular%209v%20a%20v21.md)

Para realizar la migración progresiva desde la versión 20 a la 21 realizar los siguientes pasos, y luego de la migración probablemente debemos terminar de configurar las librerías externas de Angular.

### 16.1. Pre-Requisitos[](11_Update%20Angular%209v%20a%20v21.md)

- Nodejs 20.19.0, 22.12.0 o 24.0.0 o superior.
- TypeScript 5.8 o superior.

### 16.2. Iniciando la Actualización[](11_Update%20Angular%209v%20a%20v21.md)

- Corre este comando: `ng update @angular/core@21 @angular/cli@21`
- **Zoneless por defecto**: Las nuevas aplicaciones generadas por el CLI se configuran sin `zone.js` de forma predeterminada. Para migrar aplicaciones existentes hacia Zoneless, ejecutar el schematic oficial:
  `ng g @angular/core:zoneless`
- **Vitest como test runner predeterminado**: Angular CLI adopta Vitest de manera nativa en sustitución de Karma y Jasmine, optimizando drásticamente los tiempos de ejecución de pruebas unitarias.
- **Signal Forms**: Soporte nativo para formularios basados en Signals, permitiendo una gestión de estado y validación totalmente reactiva y fuertemente tipada.
- **Angular Aria (`@angular/aria`)**: Adopción de componentes headless accesibles para garantizar estándares de accesibilidad sin imponer estilos predeterminados.
- **Integración con IA y MCP**: Soporte oficial para Model Context Protocol (MCP) que facilita la integración y análisis del proyecto con asistentes de desarrollo asistido por IA.

### 16.3. Después de la actualización[](11_Update%20Angular%209v%20a%20v21.md)

Después de actualizar su aplicación a v21, ejecute la suite de pruebas unitarias bajo Vitest (`ng test`), verifique la ausencia de referencias obsoletas a `zone.js` en los artefactos de compilación para producción y valide el despliegue continuo en Jenkins.

## 17. Cuadro de compatibilidad[](11_Update%20Angular%209v%20a%20v21.md)

| **Angular** | **Nodejs** | **TypeScript** | **RxJS** | **Soporte** |
| --- | --- | --- | --- | --- |
| 21.0.x | ^20.19.0 \|\| ^22.12.0 \|\| ^24.0.0 | >=5.8.0 <6.0.0 | ^6.5.3 \|\| ^7.4.0 \|\| ^8.0.0 | 28/05/2027 |
| 20.0.x | ^20.19.0 \|\| ^22.12.0 \|\| ^24.0.0 | >=5.8.0 <6.0.0 | ^6.5.3 \|\| ^7.4.0 | 28/11/2026 |
| 19.0.x | ^18.19.1 \|\| ^20.11.1 \|\| ^22.0.0 | >=5.5.0 <5.7.0 | ^6.5.3 \|\| ^7.4.0 | 19/05/2026 |
| 18.1.x \|\| 18.2.x | ^18.19.1 \|\| ^20.11.1 \|\| ^22.0.0 | >=5.4.0 <5.6.0 | ^6.5.3 \|\| ^7.4.0 | 19/11/2025 |
| 18.0.x | ^18.19.1 \|\| ^20.11.1 \|\| ^22.0.0 | >=5.4.0 <5.5.0 | ^6.5.3 \|\| ^7.4.0 | 19/11/2025 |
| 17.3.x | ^18.13.0 \|\| ^20.9.0 | >=5.2.0 <5.5.0 | ^6.5.3 \|\| ^7.4.0 | 15/05/2025 |
| 17.1.x \|\| 17.2.x | ^18.13.0 \|\| ^20.9.0 | >=5.2.0 <5.4.0 | ^6.5.3 \|\| ^7.4.0 | 15/05/2025 |
| 17.0.x | ^18.13.0 \|\| ^20.9.0 | >=5.2.0 <5.3.0 | ^6.5.3 \|\| ^7.4.0 | 15/05/2025 |
| 16.1.x \|\| 16.2.x | ^16.14.0 \|\| ^18.10.0 | >=4.9.3 <5.2.0 | ^6.5.3 \|\| ^7.4.0 | 11/11/2024 |
| 16.0.x | ^16.14.0 \|\| ^18.10.0 | >=4.9.3 <5.1.0 | ^6.5.3 \|\| ^7.4.0 | 11/11/2024 |
| 15.1.x \|\| 15.2.x | ^14.20.0 \|\| ^16.13.0 \|\| ^18.10.0 | >=4.8.2 <5.0.0 | ^6.5.3 \|\| ^7.4.0 | 18/05/2024 |
| 15.0.x | ^14.20.0 \|\| ^16.13.0 \|\| ^18.10.0 | ~4.8.2 | ^6.5.3 \|\| ^7.4.0 | 18/05/2024 |
| 14.2.x \|\| 14.3.x | ^14.15.0 \|\| ^16.10.0 | >=4.6.2 <4.9.0 | ^6.5.3 \|\| ^7.4.0 | 18/11/2023 |
| 14.0.x \|\| 14.1.x | ^14.15.0 \|\| ^16.10.0 | >=4.6.2 <4.8.0 | ^6.5.3 \|\| ^7.4.0 | 18/11/2023 |
| 13.3.x \|\| 13.4.x | ^12.20.0 \|\| ^14.15.0 \|\| ^16.10.0 | >=4.4.3 <4.7.0 | ^6.5.3 \|\| ^7.4.0 | 04/05/2023 |
| 13.1.x \|\| 13.2.x | ^12.20.0 \|\| ^14.15.0 \|\| ^16.10.0 | >=4.4.3 <4.6.0 | ^6.5.3 \|\| ^7.4.0 | 04/05/2023 |
| 13.0.x | ^12.20.0 \|\| ^14.15.0 \|\| ^16.10.0 | ~4.4.3 | ^6.5.3 \|\| ^7.4.0 | 04/05/2023 |
| 12.2.x | ^12.14.0 \|\| ^14.15.0 | >=4.2.3 <4.4.0 | ^6.5.3 \|\| ^7.0.0 | 12/11/2022 |
| 12.1.x | ^12.14.0 \|\| ^14.15.0 | >=4.2.3 <4.4.0 | ^6.5.3 | 12/11/2022 |
| 12.0.x | ^12.14.0 \|\| ^14.15.0 | ~4.2.3 | ^6.5.3 | 12/11/2022 |
| 11.2.x | ^10.13.0 \|\| ^12.11.0 | >=4.0.0 <4.2.0 | ^6.5.3 | 11/05/2022 |
| 11.1.x | ^10.13.0 \|\| ^12.11.0 | >=4.0.0 <4.2.0 | ^6.5.3 | 11/05/2022 |
| 11.0.x | ^10.13.0 \|\| ^12.11.0 | ~4.0.0 | ^6.5.3 | 11/05/2022 |
| 10.2.x | ^10.13.0 \|\| ^12.11.0 | >=3.9.0 <4.1.0 | ^6.5.3 | 24/12/2021 |
| 10.1.x | ^10.13.0 \|\| ^12.11.0 | >=3.9.0 <4.1.0 | ^6.5.3 | 24/12/2021 |
| 10.0.x | ^10.13.0 \|\| ^12.11.0 | ~3.9.0 | ^6.5.3 | 24/12/2021 |
| 9.1.x | ^10.13.0 \|\| ^12.11.0 | >=3.6.0 <3.9.0 | ^6.5.3 | 06/08/2021 |
| 9.0.x | ^10.13.0 \|\| ^12.11.0 | >=3.6.0 <3.8.0 | ^6.5.3 | 06/08/2021 |

Fuente: [Angular cuadro de versiones](https://angular.dev/reference/versions)

Ref. : [https://gist.github.com/LayZeeDK/c822cc812f75bb07b7c55d07ba2719b3](https://gist.github.com/LayZeeDK/c822cc812f75bb07b7c55d07ba2719b3)
