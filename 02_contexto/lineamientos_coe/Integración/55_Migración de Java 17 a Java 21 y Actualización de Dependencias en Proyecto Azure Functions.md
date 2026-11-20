---
title: "Migración de Java 17 a Java 21 y Actualización de Dependencias en Proyecto Azure Functions"
module: "Integración"
source_html: "55.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Migración de Java 17 a Java 21 y Actualización de Dependencias en Proyecto Azure Functions[](55_Migraci%C3%B3n%20de%20Java%2017%20a%20Java%2021%20y%20Actualizaci%C3%B3n%20de%20Dependencias%20en%20Proyecto%20Azure%20Functions.md)

## Objetivo[](55_Migraci%C3%B3n%20de%20Java%2017%20a%20Java%2021%20y%20Actualizaci%C3%B3n%20de%20Dependencias%20en%20Proyecto%20Azure%20Functions.md)

Actualizar el entorno del proyecto `afn-genesis-javatest` para alinearse con las versiones más recientes y soportadas por **Azure Functions**, mejorar la compatibilidad, seguridad, rendimiento y mantenimiento del código base, así como eliminar alertas de vulnerabilidades en dependencias clave.

---

## Cambios principales[](55_Migraci%C3%B3n%20de%20Java%2017%20a%20Java%2021%20y%20Actualizaci%C3%B3n%20de%20Dependencias%20en%20Proyecto%20Azure%20Functions.md)

### 1. Migración de Java 17 → Java 21[](55_Migraci%C3%B3n%20de%20Java%2017%20a%20Java%2021%20y%20Actualizaci%C3%B3n%20de%20Dependencias%20en%20Proyecto%20Azure%20Functions.md)

| Configuración | Antes | Ahora |
| --- | --- | --- |
| `<java.version>` | 17 | 21 |
| Azure Runtime | `"~3"` | `"~4"` |
| Maven Enforcer Java rule | 17 | 21 |

#### Justificación:[](55_Migraci%C3%B3n%20de%20Java%2017%20a%20Java%2021%20y%20Actualizaci%C3%B3n%20de%20Dependencias%20en%20Proyecto%20Azure%20Functions.md)

- **Java 21** es **LTS (Long-Term Support)** y recomendado por Microsoft para proyectos nuevos en Azure Functions.
- Permite usar nuevas características del lenguaje (como records, pattern matching, virtual threads).
- Compatible con el runtime `~4` de Azure Functions y herramientas actuales como Maven `3.9.x`.

---

### 2. Actualización de dependencias clave[](55_Migraci%C3%B3n%20de%20Java%2017%20a%20Java%2021%20y%20Actualizaci%C3%B3n%20de%20Dependencias%20en%20Proyecto%20Azure%20Functions.md)

| Dependencia | Versión Anterior | Versión Nueva | Motivo |
| --- | --- | --- | --- |
| `azure-functions-java-library` | 2.0.1 | 3.1.0 | Última estable, mejora integración con Azure y reduce alertas |
| `junit-jupiter` | 5.8.0 | 5.12.2 | Soporte para Java 21, corrección de bugs |
| `mockito-core` | 4.8.0 | 5.17.0 | Mejoras en mockeo y compatibilidad |
| `checkstyle` | 8.45 | 10.23.1 | Mejoras en análisis estático de código |
| `azure-functions-maven-plugin` | 1.8.0 | 1.37.1 | Mejoras en build y deploy de Functions |
| `maven-compiler-plugin` | 3.8.1 | 3.14.0 | Soporte completo para Java 21 |
| `maven-surefire-plugin` | 3.0.0-M7 | 3.2.5 | Mejoras en ejecución de tests con JUnit 5 |
| `maven-clean-plugin` | 3.2.0 | 3.4.1 | Mantenimiento y mejoras internas |
| `jacoco-maven-plugin` | 0.8.8 | 0.8.13 | Reportes de cobertura más precisos y compatibles |
| `spotbugs-maven-plugin` | 4.7.3.0 | 4.9.3.0 | Análisis de bugs actualizado |
| `maven-site-plugin` | 3.12.0 | 3.13.0 | Soporte de nuevas propiedades |

---

### 3. Configuración de entorno `.vscode/settings.json`[](55_Migraci%C3%B3n%20de%20Java%2017%20a%20Java%2021%20y%20Actualizaci%C3%B3n%20de%20Dependencias%20en%20Proyecto%20Azure%20Functions.md)

| Clave | Valor Anterior | Valor Actual |
| --- | --- | --- |
| `azureFunctions.projectRuntime` | `"~3"` | `"~4"` |

#### Justificación:[](55_Migraci%C3%B3n%20de%20Java%2017%20a%20Java%2021%20y%20Actualizaci%C3%B3n%20de%20Dependencias%20en%20Proyecto%20Azure%20Functions.md)

- El runtime `~4` es requerido para el uso de Java 21 en Azure Functions.
- Permite mejoras en ejecución, soporte a extension bundles nuevos y seguridad.

---

### 4. Beneficios en seguridad y mantenibilidad[](55_Migraci%C3%B3n%20de%20Java%2017%20a%20Java%2021%20y%20Actualizaci%C3%B3n%20de%20Dependencias%20en%20Proyecto%20Azure%20Functions.md)

- Se redujeron alertas generadas por OWASP Dependency Check relacionadas con:

  - `azure-functions-java-core-library`
  - versiones antiguas de `mockito`, `junit`, y `checkstyle`.

- Se alinearon versiones de plugins Maven con lo recomendado por la [Apache Maven Plugin Portal](https://maven.apache.org/plugins/).
- Mayor compatibilidad con entornos CI/CD modernos.

---

### 5. Pasos para la migración[](55_Migraci%C3%B3n%20de%20Java%2017%20a%20Java%2021%20y%20Actualizaci%C3%B3n%20de%20Dependencias%20en%20Proyecto%20Azure%20Functions.md)

Se recomienda descargar un nuevo arquetipo y sobreescribir aqui las dependencias y recursos propios de la funcion, para ello

- 

Ingresar al tdp-cli, mediante cmd.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/tdp-cli/httptrigger-functions/Imagen1.png)

- 

Seleccionar la organización del proyecto (Para el ejemplo seleccionamos Genesis)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/tdp-cli/httptrigger-functions/Imagen2.png)

- 

Indicar el nombre de la funcion (para el ejemplo testfn)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/tdp-cli/httptrigger-functions/Imagen3.png)

- 

Verificar la creación del arquetipo de la función

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/tdp-cli/httptrigger-functions/Imagen4.png)

- 

Verificar se cuente con las versiones actualizadas de java y las demás dependencias. Añadir en el pom las dependencias y recursos necesarios  del propio proyecto 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/tdp-cli/httptrigger-functions/Imagen5.png)

- 

Ejecutar el comando `mvn clean package` para limpiar el proyecto y compilar el código fuente correctamente.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/tdp-cli/httptrigger-functions/Imagen6.png)

- 

Ejecutar el comando `mvn azure-functions:run`

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/tdp-cli/httptrigger-functions/Imagen7.png)

- 

Verificar la ejecucion de la funcion.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/tdp-cli/httptrigger-functions/Imagen8.png)

Cualquier consulta o soporte no dude en comunicarse con el area AD. Quedamos a disposición.
