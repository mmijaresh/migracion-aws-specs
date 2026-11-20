---
title: "Arquetipo Angular Hexagonal"
module: "FrontEnd"
source_html: "03.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Frontend?](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/what-is-frontend/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/roadmap/)

---

# Arquetipo Angular Hexagonal

## Alcance[](03_Arquetipo%20Angular%20Hexagonal.md)

Plantilla de aplicación frontend Genesis con **Angular 21** y **arquitectura hexagonal (puertos y adaptadores) organizada por features** (vertical slicing). El acople de guía es un **CRUD de tareas** (`tasks`, persistido en IndexedDB) más un flujo de **autenticación** (`auth`, sobre LocalStorage). Sirve para generar y extender aplicaciones Angular que respeten el corte de capas: la UI no entra al dominio y el dominio no conoce Angular, HTTP ni almacenamiento.

UI construida con el **Design System TDP** (`@tdp/st-design-components`) y transversales de `@tdp/ng-commons` (logger, storage, timer de sesión). Artifact npm `ng-genesis-archetype`.

## Limitaciones[](03_Arquetipo%20Angular%20Hexagonal.md)

- El arquetipo usa Angular 21 (standalone APIs: `bootstrapApplication`, `ApplicationConfig`, `provideRouter`, `provideHttpClient`). No hay `NgModule` de aplicación.
- Los componentes del Design System son **web components de Stencil**; no se enlazan con `formControlName`. Hay que escuchar sus eventos (`tdpOnInput`) y usar `CUSTOM_ELEMENTS_SCHEMA`.
- IndexedDB y LocalStorage son solo para la maqueta local. En un acople real se sustituye el **adapter** de infraestructura (p. ej. por HTTP), no el dominio.
- Los módulos legacy de `@tdp/ng-commons` (`forRoot`) se compilaron para Angular ⅞; sus providers se re-proveen a mano en `app.config.ts` con `useFactory`.
- Las cabeceras Unica son obligatorias en cada llamada HTTP (las agrega un interceptor funcional).

## Requisitos[](03_Arquetipo%20Angular%20Hexagonal.md)

| Qué | Dónde | Hoy |
| --- | --- | --- |
| Dependencias npm | registro privado | `genesis-npm-dev` (Azure) |
| Deploy del front | `cfg/devops.properties` | Destino **Azure Blob**: `azure_blob` |
| Node | local | Node 18+ / Angular CLI 21 |
| Cobertura | Vitest + SonarQube | mínimo 90 % (hoy 99.3 %) |

### Cómo leer este lineamiento[](03_Arquetipo%20Angular%20Hexagonal.md)

La maqueta **es** la guía: el CRUD de **Task** (feature `tasks`) y el flujo **Auth** son el molde. El resto del documento explica cómo no romper ese corte.

- Si vas a **levantar** el proyecto → [Cómo usar la maqueta](03_Arquetipo%20Angular%20Hexagonal.md) y [Build y arranque](03_Arquetipo%20Angular%20Hexagonal.md).
- Si vas a **tocar un componente** o caso de uso → [Flujo de una pantalla](03_Arquetipo%20Angular%20Hexagonal.md) y [Ejemplos del flujo](03_Arquetipo%20Angular%20Hexagonal.md).
- Si vas a **crear otro feature** → [Cómo crear otro feature](03_Arquetipo%20Angular%20Hexagonal.md), copiando `tasks`.
- Si usas un **asistente de código** → [Guías para agentes y editores](03_Arquetipo%20Angular%20Hexagonal.md) (`.kiro/skills`, `.github/copilot-instructions.md`, `.rules` y `docs/`).
- Si vas a **construir UI** → usa siempre el [Design System TDP](03_Arquetipo%20Angular%20Hexagonal.md).

---

## 1. Cómo usar la maqueta[](03_Arquetipo%20Angular%20Hexagonal.md)

1. **Obtenerla.** Clona el repositorio del arquetipo Angular. La CLI de TdP (`tdp`) ya ofrece la opción de frontend Angular. Para las credenciales de npm/Artifactory y la instalación de la CLI, revisa los lineamientos de herramientas del frente de Integración (Generación de Token Artifactory y TdP CLI).
2. **Configurar npm.** Autentica el registro `genesis-npm-dev` para resolver `@tdp/ng-commons` y `@tdp/st-design-components`. Node 18+.
3. **Arrancar.** Desde la raíz del proyecto:

```
```

```
```

| 1 2 | npm install npm start |
| --- | --- |

Abre `http://localhost:4200/`. Primera pantalla: `/login`. Tras autenticar entras al área interna (`/home`, `/tasks`). Detalle: [Build y arranque](03_Arquetipo%20Angular%20Hexagonal.md).
4. **Guiarse con `tasks` y `auth`.** No borres el CRUD ni el login para "empezar vacío". Cada feature nuevo copia ese corte (model, port, use case, adapter, componente, tests).
5. **Qué no tocar** al añadir un feature: `app.config.ts` (providers de `@tdp/ng-commons`, interceptores, bindings de puertos — sí añade el binding nuevo), el interceptor de cabeceras Unica y las fronteras de capas del `eslint.config.js`.
6. **Cuando ya corre.** Sustituye IndexedDB/LocalStorage por el adapter real (p. ej. HTTP contra el API). El dominio y los casos de uso no cambian.

---

## 2. Cómo guiarse (hexágono por feature)[](03_Arquetipo%20Angular%20Hexagonal.md)

```
```

```
```

| 1 2 3 4 5 6 | Usuario → ui/<componente>        (evento → DTO de dominio)         → application/<accion>-<entidad>.usecase   (caso de uso)         → domain/ports/<entidad>-repository.port    (puerto de salida)         → infrastructure/adapters/<tec>-<entidad>.repository  (IndexedDB / HTTP / LocalStorage)         → vuelve el modelo de dominio         → ui/<componente>        (modelo → render con componentes TDP) |
| --- | --- |

**Regla de oro:** las dependencias apuntan **hacia el dominio**.

```
```

```
```

| 1 2 3 | ui ──► application ──► domain ◄── infrastructure                             ▲                          (núcleo) |
| --- | --- |

Para un feature nuevo (`orders`): copiar este mismo corte. Anotar los casos de uso y adapters con `@Injectable({ providedIn: 'root' })` y registrar el puerto en `app.config.ts`.

### Prohibido[](03_Arquetipo%20Angular%20Hexagonal.md)

- Importar `infrastructure/` desde `ui/` o `application/`
- Importar `application/`, `infrastructure/` o `ui/` desde `domain/`
- Importar entre features distintos (`features/a` → `features/b`); lo común va en `shared/`. Única excepción: el feature `shell` (composition root)
- Poner un layout que inyecta casos de uso en `shared/`
- Instanciar repositorios con `new` en componentes; usa DI contra el **puerto**
- Poner lógica de negocio en componentes (va en `application/`)
- Introducir librerías de UI de terceros en lugar del Design System TDP

---

## 3. Estructura de paquetes[](03_Arquetipo%20Angular%20Hexagonal.md)

El corte de referencia es el feature **tasks** (y **auth**). Al crear un acople, sustituye `task` / `tasks` por el recurso nuevo.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 | src/app/ ├── app.config.ts            # composition root: providers, interceptores, binding de puertos ├── app.routes.ts            # orquestador de rutas (compone las rutas de cada feature) ├── features/ │   └── <feature>/           # p. ej. auth, tasks, home, shell │       ├── <feature>.routes.ts │       ├── domain/ │       │   ├── models/      # <entidad>.model.ts  (interfaces + DTOs) │       │   └── ports/       # <entidad>-repository.port.ts  (abstract class ...Port) │       ├── application/     # <accion>-<entidad>.usecase.ts  (clase ...UseCase) │       ├── infrastructure/ │       │   └── adapters/    # <tec>-<entidad>.repository.ts  (implements ...Port) │       └── ui/              # <componente>.component.ts, guards/, layout/ └── shared/                  # transversal: services/, interceptors/, ui/ |
| --- | --- |

El cableado (inversión de dependencias) vive en `app.config.ts`:

```
```

```
```

| 1 2 | { provide: TaskRepositoryPort, useClass: IndexedDbTaskRepository }, { provide: AuthRepositoryPort, useClass: LocalStorageAuthRepository }, |
| --- | --- |

**Feature `shell`**: composition root de la UI. Es la **única** excepción a "no imports entre features": puede usar casos de uso (`application`) y tipos (`domain`) de otros features, pero **nunca** su `infrastructure`.

### Qué hace / qué no hace[](03_Arquetipo%20Angular%20Hexagonal.md)

| Pieza | Hace | No hace |
| --- | --- | --- |
| `*.component.ts` (ui) | Render con TDP, eventos, formularios, navegación | Lógica de negocio, SQL/IndexedDB, instanciar repos |
| `*.guard.ts` (ui) | Proteger rutas (auth/guest) | Reglas de negocio |
| `*.usecase.ts` (application) | Orquestar el dominio, un caso de uso por archivo | Conocer Angular HTTP, IndexedDB o el DOM |
| `*-repository.port.ts` (domain) | Contrato de persistencia que el dominio necesita | Implementación |
| `*.model.ts` (domain) | Interfaces/tipos de negocio y DTOs | Dependencias de framework |
| `*.repository.ts` (infrastructure) | Implementar el puerto (IndexedDB/HTTP/LocalStorage) | UI, casos de uso |
| `shared/services`, `shared/ui` | Transversal reutilizable | Depender de `features/` |
| interceptor Unica (shared) | Añadir cabeceras Unica a cada request | Lógica de feature |

### Cableado (DI)[](03_Arquetipo%20Angular%20Hexagonal.md)

- `*UseCase` → `@Injectable({ providedIn: 'root' })`
- `*Repository` (adapter) → `@Injectable({ providedIn: 'root' })` + `implements ...Port`
- Binding puerto→adapter → `app.config.ts` (`{ provide: ...Port, useClass: ...Repository }`)
- Componentes standalone con `imports: [...]`; web components TDP exigen `CUSTOM_ELEMENTS_SCHEMA`

---

## 4. Flujo de una pantalla[](03_Arquetipo%20Angular%20Hexagonal.md)

Copia este checklist y márcalo al crear o tocar una pantalla/feature:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 | Feature Progress: - [ ] 1. Modelo de dominio (<entidad>.model.ts) + DTOs - [ ] 2. Puerto de salida (<entidad>-repository.port.ts, abstract class ...Port) - [ ] 3. Caso(s) de uso en application; inyecta el ...Port; sin Angular HTTP ni IndexedDB - [ ] 4. Adapter en infrastructure que implementa el puerto - [ ] 5. Binding en app.config.ts (provide ...Port, useClass ...Repository) - [ ] 6. Componente(s) ui con Design System TDP; inyecta UseCase, nunca el repo - [ ] 7. Rutas del feature en <feature>.routes.ts y compuestas en app.routes.ts - [ ] 8. Tests espejo (usecase / componente / adapter) - [ ] 9. npm run lint (fronteras de capa) · npm test · npm run build |
| --- | --- |

**Aviso:** el corte de capas lo valida **ESLint** (`eslint.config.js`, reglas `no-restricted-imports` por capa). Si importas `infrastructure` desde `ui`, o `application` desde `domain`, o cruzas features, `npm run lint` falla.

Probar las fronteras de arquitectura:

```
```

```
```

| 1 | npm run lint |
| --- | --- |

Tests + cobertura (objetivo ≥ 90 %, hoy 99.3 %):

```
```

```
```

| 1 | npm test |
| --- | --- |

### 4.1 Entrada: tres puertas[](03_Arquetipo%20Angular%20Hexagonal.md)

**Puerta A — Formulario / evento (ui)**

- Formularios reactivos (`ReactiveFormsModule`) con `Validators`
- Los `tdp-textfield` son web components: escucha `tdpOnInput`/blur y actualiza el `FormControl` a mano (ver [Login](03_Arquetipo%20Angular%20Hexagonal.md))
- `Enter` en campos TDP no dispara `submit` nativo: maneja `onEnter()`
- El componente valida (`markAllAsTouched`) **antes** de llamar al caso de uso

**Puerta B — DTO hacia el caso de uso (application)**

- El componente construye un DTO de dominio (`CreateTaskDTO`, `AuthCredentials`) y llama al `UseCase`
- Nunca pasa el `FormGroup` ni un evento del DOM al caso de uso

**Puerta C — Caso de uso (application)**

- Normaliza y arma la entidad de dominio (`Task`), aplica reglas de caso de uso
- Delega la persistencia en el **puerto** (`...RepositoryPort`), nunca en el adapter concreto

### 4.2 Componente (driving adapter)[](03_Arquetipo%20Angular%20Hexagonal.md)

Solo presentación y orquestación de UI:

1. `standalone: true`, `imports: [...]`, `schemas: [CUSTOM_ELEMENTS_SCHEMA]` si usa `tdp-*`
2. Inyecta los `UseCase` (`inject(...)` o por constructor), nunca el repositorio
3. Convierte eventos de UI → DTO de dominio
4. Suscribe el `Observable` del caso de uso y refleja estado con `signal(...)`
5. Navega con `Router`

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 | @Component({   selector: 'app-login',   standalone: true,   imports: [CommonModule, ReactiveFormsModule],   templateUrl: './login.component.html',   schemas: [CUSTOM_ELEMENTS_SCHEMA], }) export class LoginComponent {   constructor(private loginUseCase: LoginUseCase, private router: Router) {}   onSubmit(): void {     this.loginUseCase.execute({ user, password }).subscribe({ /* ... */ });   } } |
| --- | --- |

### 4.3 Salida: solo el contrato de dominio[](03_Arquetipo%20Angular%20Hexagonal.md)

- El componente renderiza modelos de dominio (`Task`, `Session`), nunca entidades crudas de infraestructura
- La UI usa componentes TDP; no reescribe a mano lo que el Design System ya provee
- Errores: refléjalos como estado (`errorMessage = signal(...)`) y muéstralos con notificaciones TDP

### 4.4 Application, domain e infraestructura[](03_Arquetipo%20Angular%20Hexagonal.md)

- `*UseCase`: orquesta; firma con tipos de **dominio**; depende del `...Port`
- `*RepositoryPort`: puerto en `domain`; `abstract class` con los métodos que el dominio necesita (devuelven `Observable`)
- `*Repository`: adapter en `infrastructure` que `implements` el puerto (IndexedDB, LocalStorage, HTTP…)
- El modelo de dominio no sale a la UI vía infraestructura; la inversión se resuelve en `app.config.ts`

---

## 5. Contrato de los acoples de referencia[](03_Arquetipo%20Angular%20Hexagonal.md)

### Feature `tasks` (CRUD, IndexedDB)[](03_Arquetipo%20Angular%20Hexagonal.md)

| Operación | Caso de uso | Puerto |
| --- | --- | --- |
| Listar por usuario | `GetTasksUseCase` | `getByUserId(userId)` |
| Crear | `CreateTaskUseCase` | `create(task)` |
| Actualizar | `UpdateTaskUseCase` | `update(task)` |
| Borrar | `DeleteTaskUseCase` | `delete(id)` |
| Borrar varios | `DeleteTasksUseCase` | `deleteMany(ids)` |

Modelo `Task` (`id`, `userId`, `title`, `description`, `status`, `priority`, `createdAt`, `updatedAt`) + DTOs `CreateTaskDTO` / `UpdateTaskDTO`. Adapter: `IndexedDbTaskRepository`.

### Feature `auth` (LocalStorage)[](03_Arquetipo%20Angular%20Hexagonal.md)

| Operación | Caso de uso | Puerto |
| --- | --- | --- |
| Login | `LoginUseCase` | `login(credentials)` |
| Logout | `LogoutUseCase` | `logout()` |
| Sesión actual | `GetSessionUseCase` | `getSession()` |

Modelos `AuthCredentials`, `Session`. Adapter: `LocalStorageAuthRepository`. Guards: `authGuard`, `guestGuard`.

### Cabeceras Unica[](03_Arquetipo%20Angular%20Hexagonal.md)

Las agrega el interceptor funcional `unicaHeadersInterceptor` a **toda** request HTTP:

- `UNICA-ServiceId` → UUID por petición (`crypto.randomUUID()`)
- `UNICA-Application` → `environment.unicaApplication`
- `UNICA-User` → `environment.unicaUser`
- `UNICA-PID` → UUID persistido tras el login (`UnicaPidService`)

Un feature nuevo que haga HTTP no cambia esto.

---

## 6. Errores y estado[](03_Arquetipo%20Angular%20Hexagonal.md)

El dominio y los casos de uso **no** conocen el DOM. El componente traduce:

| Origen | UI |
| --- | --- |
| Formulario inválido | `markAllAsTouched()`, no se llama al caso de uso |
| Error del `UseCase` (observable `error`) | `errorMessage.set(...)` + notificación TDP |
| Carga en curso | `isLoading = signal(true)` → deshabilita acciones / muestra spinner |
| Inactividad | `TDPTimerSessionService` + `sessionTimerInterceptor` → auto-logout |

---

## 7. Ejemplos del flujo[](03_Arquetipo%20Angular%20Hexagonal.md)

### Task create[](03_Arquetipo%20Angular%20Hexagonal.md)

1. El componente valida el formulario reactivo; si es inválido, `markAllAsTouched()` y no llama al caso de uso
2. Construye `CreateTaskDTO` desde el formulario
3. `CreateTaskUseCase.execute(userId, dto)` arma la entidad `Task` (id, timestamps) y aplica reglas
4. El caso de uso llama a `taskRepository.create(task)` (puerto)
5. `IndexedDbTaskRepository` persiste en IndexedDB y devuelve `Observable<Task>`
6. El componente recibe el `Task`, actualiza su `signal` de estado y re-renderiza con componentes TDP

La UI nunca instancia `IndexedDbTaskRepository`: inyecta `CreateTaskUseCase`.

### Login[](03_Arquetipo%20Angular%20Hexagonal.md)

- `tdp-textfield` emite `tdpOnInput`; `onFieldInput()` actualiza el `FormControl`
- `Enter` → `onEnter()` → `onSubmit()`
- `LoginUseCase.execute({ user, password })` → `AuthRepositoryPort.login(...)`
- Éxito → se registra el PID Unica, `router.navigate(['/home'])`
- Error → `errorMessage.set(err.message)`

### Sustituir el adapter (IndexedDB → HTTP)[](03_Arquetipo%20Angular%20Hexagonal.md)

- Crea `HttpTaskRepository implements TaskRepositoryPort` en `infrastructure/adapters`
- Usa `HttpClient` (las cabeceras Unica se añaden solas por el interceptor)
- Cambia **solo** el binding en `app.config.ts`: `{ provide: TaskRepositoryPort, useClass: HttpTaskRepository }`
- Dominio, casos de uso y UI no se tocan

---

## 8. Cómo crear otro feature[](03_Arquetipo%20Angular%20Hexagonal.md)

### Mismo feature (otra operación sobre Task)[](03_Arquetipo%20Angular%20Hexagonal.md)

1. ¿Nuevo modelo/DTO? → añádelo en `domain/models`
2. ¿Nuevo método de persistencia? → añádelo al puerto `TaskRepositoryPort` y al adapter
3. Nuevo `*.usecase.ts` en `application` que inyecta el puerto
4. Consúmelo desde el componente (inyecta el `UseCase`)
5. Tests en las capas que tocaste

### Feature nuevo (otro recurso, ej. `orders`)[](03_Arquetipo%20Angular%20Hexagonal.md)

Copia el **mismo corte** de `tasks`. Orden de implementación (la receta de `docs/architecture/ARQUITECTURA.md`):

1. **domain/models** — `order.model.ts` con la interfaz `Order` y sus DTOs
2. **domain/ports** — `order-repository.port.ts` → `abstract class OrderRepositoryPort`
3. **application** — `create-order.usecase.ts`, etc. (`@Injectable`, inyecta el puerto)
4. **infrastructure/adapters** — `<tec>-order.repository.ts` → `implements OrderRepositoryPort`
5. **ui** — componente(s) con Design System TDP; inyecta los `UseCase`
6. **app.config.ts** — `{ provide: OrderRepositoryPort, useClass: <Tec>OrderRepository }`
7. **routes** — `orders.routes.ts` y composición en `app.routes.ts` (lazy `loadChildren`)
8. **Tests espejo** + `npm run lint`, `npm test`, `npm run build`

```
```

```
```

| 1 2 3 4 5 6 | features/orders/domain/models/order.model.ts features/orders/domain/ports/order-repository.port.ts features/orders/application/create-order.usecase.ts features/orders/infrastructure/adapters/http-order.repository.ts features/orders/ui/order-list/order-list.component.ts features/orders/orders.routes.ts |
| --- | --- |

Señal de que el flujo se rompió:

- El componente importa un `*.repository.ts` de `infrastructure`
- El caso de uso importa `HttpClient`, `indexedDB` o algo de `ui`
- `domain` importa de `application`/`infrastructure`/`ui`
- Dos features se importan entre sí (salvo `shell`)
- Falta el binding en `app.config.ts` y la DI del puerto no resuelve

---

## 9. Tests (espejo de src)[](03_Arquetipo%20Angular%20Hexagonal.md)

Cada capa testeable tiene su `*.spec.ts` junto al archivo. Runner **Vitest** (`ng test`).

```
```

```
```

| 1 2 3 4 5 6 | features/tasks/application/create-task.usecase.spec.ts        mock TaskRepositoryPort features/tasks/infrastructure/adapters/indexeddb-task.repository.spec.ts features/tasks/ui/task-manager/task-manager.component.spec.ts  mock UseCase features/auth/application/login.usecase.spec.ts features/auth/ui/guards/auth.guard.spec.ts shared/interceptors/unica-headers.interceptor.spec.ts |
| --- | --- |

| Capa | Qué mockea |
| --- | --- |
| application (`*UseCaseSpec`) | el `...RepositoryPort` |
| ui (`*ComponentSpec`) | los `UseCase` |
| infrastructure (`*RepositorySpec`) | el almacenamiento (IndexedDB/LocalStorage) o `HttpClient` |
| guards / interceptors | dependencias inyectadas |

Cobertura con SonarQube (`npm run sonar:scan`), objetivo ≥ 90 % (hoy 99.3 %). Reporte LCOV en `coverage/ng-genesis-archetype/lcov.info`.

---

## 10. Design System TDP y estilo[](03_Arquetipo%20Angular%20Hexagonal.md)

- **UI siempre con TDP.** Usa los web components `<tdp-*>` (`tdp-button`, `tdp-card`, `tdp-modal`, `tdp-table`, `tdp-textfield`, `tdp-tabs`, `tdp-accordion`…). No introduzcas librerías de UI de terceros.
- **Fuente de verdad:** `docs/design-system/COMPONENTES.md` (atributos, eventos, grilla, colores, tipografía, iconos).
- **Layout:** grid de 12 columnas (`.tdp-container`, `.tdp-row`, `.tdp-col`, `.tdp-col-{n}`, `.tdp-col-{bp}-{n}`).
- **Estilos:** clases utilitarias `.tdp-color-*`, `.tdp-typo-*`, `.tdp-shadow-*` y variables CSS `--tdp-color-*`. Evita valores hardcodeados.
- **Iconos:** `<tdp-icon icon="{nombre}_{tipo}_{tamaño}">` (ej. `home_heavy_20`).
- **Angular:** al ser web components (Stencil), respeta `CUSTOM_ELEMENTS_SCHEMA` y `defineCustomElements(window)`.
- **Transversales:** reutiliza `@tdp/ng-commons` (logger, storage, timer de sesión, directivas); no reimplementes a mano lo que la librería provee. Catálogo en `docs/ng-commons/MODULOS.md`.
- Lint y formato: ESLint (`eslint.config.js`) + Prettier (`.prettierrc`). Archivos en kebab-case, clases en PascalCase.

---

## 11. Build y arranque[](03_Arquetipo%20Angular%20Hexagonal.md)

```
```

```
```

| 1 2 3 | npm install npm start            # ng serve → http://localhost:4200/ npm run build        # build de producción en dist/ |
| --- | --- |

Builds por entorno: `npm run build:dev`, `build:cert`, `build:prod`.
Verificación completa antes de subir cambios:

```
```

```
```

| 1 2 3 | npm run lint npm test npm run build |
| --- | --- |

---

## 12. Despliegue[](03_Arquetipo%20Angular%20Hexagonal.md)

El arquetipo publica el frontend estático en **Azure Blob Storage** vía Jenkins. En `cfg/devops.properties` el delivery es `azure_blob`:

```
```

```
```

| 1 2 3 4 5 | dev.flow=prepare,secretssearch,setsecrets,token,build,delivery dev.stages.build.command=npm run build:dev dev.stages.delivery.type=azure_blob dev.stages.delivery.source=dist/browser dev.stages.delivery.blobstorage=scgenesiswebdev |
| --- | --- |

Para cert/prod se usan `build:cert` / `build:prod` y su `blobstorage` correspondiente. El pipeline corre `prepare` (npm install sobre `genesis-npm-dev`), `scan` (SonarQube con `cfg/sonar.properties`) y `build` antes del `delivery`.

Para desplegar en Backstage (documentación), seguir el pipeline del repositorio de guidelines: Jenkins → `backstage` → `DEPLOY_ACTION = guidelines` → seleccionar el frente.

---

## 13. Guías para agentes y editores (skills del repo)[](03_Arquetipo%20Angular%20Hexagonal.md)

La maqueta incluye documentación **portable** para asistentes de código y desarrolladores. Úsala al tocar features, componentes o transversales.

| Archivo / carpeta | Rol |
| --- | --- |
| `.rules` (raíz) | Reglas rápidas del proyecto (Zed AI): UI con TDP + arquitectura |
| `.github/copilot-instructions.md` | Instrucciones equivalentes para Copilot |
| `docs/architecture/ARQUITECTURA.md` | Fuente de verdad: capas, reglas de dependencia, convenciones y receta de feature |
| `docs/design-system/COMPONENTES.md` | Catálogo del Design System TDP |
| `docs/ng-commons/MODULOS.md` | Catálogo de `@tdp/ng-commons` |
| `.kiro/skills/tdp-arquitectura/SKILL.md` | Generar features bajo la arquitectura hexagonal |
| `.kiro/skills/tdp-ui/SKILL.md` | Crear UI con el Design System TDP |
| `.kiro/skills/tdp-modules/SKILL.md` | Integrar módulos de `@tdp/ng-commons` |
| `.kiro/steering/*.md` | Steering files de Kiro (arquitectura, ng-commons, design-system) |

### Cómo acceder[](03_Arquetipo%20Angular%20Hexagonal.md)

1. Abre el repositorio del arquetipo Angular.
2. Lee `.rules` y `docs/architecture/ARQUITECTURA.md` (puntos de entrada).
3. Según la tarea, carga la skill o el catálogo correspondiente (`docs/design-system`, `docs/ng-commons`).
4. Pásale la ruta a tu agente/editor de código para entender cómo se crea un feature o una pantalla respetando las fronteras de capa (validadas por `npm run lint`).
