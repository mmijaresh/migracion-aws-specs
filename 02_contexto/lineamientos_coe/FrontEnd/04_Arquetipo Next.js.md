---
title: "Arquetipo Next.js"
module: "FrontEnd"
source_html: "04.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Frontend?](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/what-is-frontend/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/roadmap/)

---

# Arquetipo Next.js

## 1. Control de versiones del documento[](04_Arquetipo%20Next.js.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 14/10/2026 | Versión inicial: estructura, ejecución, flujo y skills | Arquitectura Frontend |

## 2. Crear el proyecto con TdP-CLI[](04_Arquetipo%20Next.js.md)

**Nota:** Si no cuneta con el TDP CLI puede orientarse en esta documentación: [https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/tdp-cli/](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/tdp-cli/)

Para crear un proyecto con Next.js, por favor inicie su terminal y siga los pasos de esta guia:

El comando `tdp webapp` clona el arquetipo. En el menú de framework hay que elegir **Next.js**.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/nx-genesis-archetype/webapp.png)

Escribimos:

```
```

```
```

| 1 | tdp webapp |
| --- | --- |

Para asignarle el nombre un su proyeto, siga este **patron**: `nx-team-nombreDelProyecto`, por ejemplo: **nx-genesis-ecommerce**

Seleccionamos el framework de preferencian, en este caso: **Next.js**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/nx-genesis-archetype/frame.png)

Al proceder, TDP CLI nos dice que el proyecto se clono exitosamente.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/nx-genesis-archetype/clonado.png)

El CLI pregunta el nombre del proyecto (solo letras y guiones) y el framework. Con Next.js hace esto:

1. Clona `https://bitbucket.org/integratelperu/nx-genesis-archetype.git` en la rama `main`.
2. Quita el remote de Git del clon.
3. Sustituye `"name": "norna-ecommerce-hexagonal"` en `package.json` por el nombre elegido.
4. Borra la carpeta `.git` para dejar un proyecto nuevo.

La ayuda del comando está en `tdp webapp --help`.

## 3. Cómo se corre[](04_Arquetipo%20Next.js.md)

Requisitos: Node.js 24 y npm.

```
```

```
```

| 1 2 | npm install npm run dev |
| --- | --- |

`npm install` también ejecuta `prepare`, que apunta Git a `.githooks` y copia el hook `pre-push`.

La aplicación queda en [http://127.0.0.1:43127](http://127.0.0.1:43127/). Un clic en una pieza abre `/productos/[slug]`.

| Comando | Qué hace |
| --- | --- |
| `npm run dev` | Next en el puerto `43127`, hostname `0.0.0.0` |
| `npm run build` | Build de producción |
| `npm start` | Sirve el build en el mismo puerto |
| `npm test` | Vitest, una pasada |
| `npm run lint` | ESLint |
| `npm run typecheck` | `tsc --noEmit` |

Stack: Next.js 16, React 19, TypeScript, Tailwind CSS 4 y Vitest. El alias `@/*` apunta a `src/*`. `@test/*` apunta a `test/*`.

## 4. Cómo funciona[](04_Arquetipo%20Next.js.md)

La página pide un caso de uso. El caso de uso habla con un puerto. El componente solo pinta. `domain/` y `application/` no importan Next.js. El único sitio que hace `new` de un adapter es `composition.ts`.

![Cómo funciona: datos y UI](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/nx-genesis-archetype/layer-flow.jpg)

![Listado y ficha](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/nx-genesis-archetype/catalog-flows.jpg)

### Listado (`/`)[](04_Arquetipo%20Next.js.md)

La página no conoce el repositorio. `ProductCard` no busca datos: recibe el `Product` y arma el href en `ProductCardModel` (`/productos/${slug}`). El precio se guarda en céntimos (`priceCents`) y `formatPriceEur` lo muestra en euros.

### Ficha (`/productos/[slug]`)[](04_Arquetipo%20Next.js.md)

Si el slug no existe, `page.tsx` llama a `notFound()` y `not-found.tsx` pinta `ProductNotFoundModel` con el mismo botón. `page.tsx`, `layout.tsx` y `not-found.tsx` conservan esos nombres: son convención de Next.js.

Hoy el almacén es memoria (`InMemoryProductRepository` + `seed-products.ts`). Cambiar la fuente implica otro adapter que implemente `ProductRepository` y registrarlo en `composition.ts`. Las páginas y los casos de uso no se tocan.

## 5. Estructura de carpetas[](04_Arquetipo%20Next.js.md)

![Estructura de carpetas](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/nx-genesis-archetype/folder-structure.jpg)

Cada pieza de UI vive en su carpeta, con la vista y el modelo juntos.

## 6. Cómo se organizan los archivos[](04_Arquetipo%20Next.js.md)

| Capa | Responsabilidad | Qué no hace |
| --- | --- | --- |
| `domain/` | Entidad `Product`, precio y el puerto `ProductRepository` | No importa Next.js ni conoce el repositorio concreto |
| `application/` | `ListProducts` y `GetProductBySlug`. Reciben el puerto por constructor | No hace `new` de un adapter |
| `adapters/<funcionalidad>/` | Implementa el puerto. `composition.ts` es el único `new` | La página no importa el repositorio |
| `*.model.ts` | Textos, precios, href, metadatos y estado de la vista | No hace fetch ni llama puertos |
| `*.tsx` | Pinta. Tailwind va en el `className` | No crea un CSS por componente |
| `components/target` | Botón y tarjeta, lo que se reutiliza | Catálogo y shell importan desde aquí |
| `components/shell` | Cabecera y pie, montados en `layout.tsx` |  |
| `components/catalog` | Listado, tarjeta de producto y ficha |  |

Convenciones:

- Un puerto, un archivo. El caso de uso depende de la interfaz.
- Una funcionalidad, un `composition.ts`. La página importa `@/adapters/<funcionalidad>/composition`.
- La clase de vista va en `*.model.ts` y el componente en `*.tsx`. Next resuelve el mismo nombre base al `.tsx`, por eso la clase no se llama igual que el componente (`ProductCardModel` junto a `ProductCard`).
- `page.tsx` y `not-found.tsx` llevan la clase al lado: `page.model.ts`, `not-found.model.ts`.

Queda fuera de este corte:

- Importar Next.js desde `domain/` o `application/`.
- Llamar un repositorio concreto desde la página o desde un componente.
- Hacer `new` de un adapter fuera de `composition.ts`.
- Poner fetch o puertos en `*.model.ts` o en `*.tsx`.
- Crear un archivo CSS por componente.
- Renombrar `page.tsx`, `layout.tsx` o `not-found.tsx`.

## 7. Skills para agentes[](04_Arquetipo%20Next.js.md)

La entrada de cualquier editor o agente es [AGENTS.md](https://bitbucket.org/integratelperu/nx-genesis-archetype/src/main/AGENTS.md). Desde ahí se llega a `skills/catalog/`. Esa carpeta es del repositorio: no vive en `.cursor/skills`, que solo ve Cursor.

| Archivo | Qué es |
| --- | --- |
| `skills/catalog/SKILL.md` | Arquitectura, flujo y convenciones |
| `skills/catalog/examples.md` | Listado, ficha y receta de una funcionalidad nueva |
| `skills/catalog/layout.md` | Rutas de carpetas y comandos |

El manual para personas es el `README.md` del arquetipo. Las skills son el manual para quien modifica páginas, puertos o componentes.

Antes de escribir código, el agente lee `SKILL.md` y sigue este orden:

1. Entidad y puerto en `domain/<funcionalidad>`.
2. Caso de uso en `application/<funcionalidad>` que recibe el puerto.
3. Adapter en `adapters/<funcionalidad>` que implementa el puerto.
4. `composition.ts` de esa funcionalidad: único sitio que hace `new`.
5. `page.tsx` fino: composition y después el componente.
6. Componente: `*.model.ts` y `*.tsx`.
7. Pieza reutilizable importada desde `components/target`.
8. Test en `test/` con la misma ruta.

## 8. Funcionalidad nueva[](04_Arquetipo%20Next.js.md)

Una funcionalidad nueva copia el corte de capas y no mueve el catálogo. El ejemplo de nombre es `checkout`:

```
```

```
```

| 1 2 3 4 5 6 | src/domain/checkout/<puerto>.ts src/application/checkout/<caso-de-uso>.ts src/adapters/checkout/composition.ts src/adapters/checkout/<adapter>.ts src/app/components/checkout/<pieza>/<pieza>.model.ts src/app/components/checkout/<pieza>/<pieza>.tsx |
| --- | --- |

La página nueva llama solo a `adapters/checkout/composition`. Si necesita un botón o una tarjeta, importa `components/target`.

## 9. Tests[](04_Arquetipo%20Next.js.md)

Vitest corre los archivos `test/**/*.test.ts` en entorno Node. La carpeta `test/` repite la ruta de `src/`:

```
```

```
```

| 1 2 3 4 5 6 7 | test/domain/catalog/product.test.ts test/application/catalog/list-products.test.ts test/application/catalog/get-product.test.ts test/adapters/catalog/in-memory-product-repository.test.ts test/adapters/catalog/composition.test.ts test/app/components/catalog/product-card/product-card.model.test.ts test/app/productos/[slug]/page.model.test.ts |
| --- | --- |

Los casos de uso se prueban con un puerto falso. El repositorio en memoria, `composition` y los modelos de vista tienen su propio test. El fixture compartido está en `test/product-fixture.ts`.

```
```

```
```

| 1 | npm test |
| --- | --- |

## 10. Git pre-push[](04_Arquetipo%20Next.js.md)

`npm install` deja `core.hooksPath=.githooks` y copia `.githooks/pre-push` a `.git/hooks/pre-push`. El script es `scripts/git-hooks/install-git-hooks.mjs`.

El siguiente `git push` corre, en este orden:

```
```

```
```

| 1 2 3 | npm test npm run lint npm run typecheck |
| --- | --- |

Si uno falla, el push se bloquea.
