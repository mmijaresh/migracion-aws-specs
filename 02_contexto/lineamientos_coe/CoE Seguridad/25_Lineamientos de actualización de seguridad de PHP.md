---
title: "Lineamientos de actualización de seguridad de PHP"
module: "CoE Seguridad"
source_html: "25.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es CoE Seguridad?](02_%C2%BFQu%C3%A9%20es%20CoE%20Seguridad.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/coe-security/overview/roadmap/)

---

# Lineamientos de actualización de seguridad de PHP[](25_Lineamientos%20de%20actualizaci%C3%B3n%20de%20seguridad%20de%20PHP.md)

## Introducción:[](25_Lineamientos%20de%20actualizaci%C3%B3n%20de%20seguridad%20de%20PHP.md)

El 21 de octubre de 2026 el equipo de PHP publicó actualizaciones de emergencia para dos vulnerabilidades críticas del propio intérprete, conocidas como PHP2Shell: **CVE-2026-109618** y **CVE-2026-109619**. Ambas tienen una puntuación de 9.2 en CVSS v4.0 y permiten ejecutar código de forma remota (RCE) en un servidor web sin que el atacante se autentique.

Estas son las razones por las que se exige una actualización de emergencia y un procedimiento estándar:

- **El fallo está en el runtime, no en una aplicación.** Afecta a toda instalación de PHP que sirva peticiones web, desde la versión 5.4 hasta la 8.5, ya sea con PHP-FPM, Apache con mod_php, php-cgi, FrankenPHP o LiteSpeed. Actualizar un plugin, un tema o un framework no corrige el problema; hay que actualizar PHP.
- **Los detalles se filtraron antes de que existiera el parche.** La información circuló el 20 de octubre, antes de la divulgación coordinada, y se han reportado un exploit demostrado y una reproducción de laboratorio. Cloudflare informó tráfico de ataque dirigido a estas vulnerabilidades, y CISA pidió parchear de inmediato. La ventana entre la divulgación y los ataques es muy corta.
- **El impacto es total.** Una explotación exitosa ejecuta código con los privilegios del proceso PHP y, además, puede exponer memoria de los workers, donde pueden estar contraseñas, tokens y claves de API.
- **Hay muchas instalaciones sin soporte.** Según Qualys, alrededor del 71% de las instalaciones de PHP con versión conocida corre ramas sin soporte (de 5.4 a 8.1), que no recibirán una versión corregida regular.
- **Un parche instalado no basta.** Los procesos de PHP en ejecución conservan el código vulnerable en memoria hasta que se reinician, por lo que el reinicio y la verificación forman parte de la corrección.

Un procedimiento único evita que cada equipo actualice de forma distinta, asegura que no queden servidores a medias y deja evidencia verificable del cierre.

## 1. Propósito y alcance[](25_Lineamientos%20de%20actualizaci%C3%B3n%20de%20seguridad%20de%20PHP.md)

Este lineamiento establece el proceso estándar para la actualización de emergencia de PHP, con el fin de corregir las vulnerabilidades de ejecución remota de código CVE-2026-109618 y CVE-2026-109619 (CVSS 9.2). Aplica a todos los servidores, contenedores y productos de terceros que ejecuten el entorno de ejecución PHP dentro de la organización y atiendan peticiones web.

## 2. Versiones objetivo obligatorias[](25_Lineamientos%20de%20actualizaci%C3%B3n%20de%20seguridad%20de%20PHP.md)

Todas las instancias de PHP deben actualizarse a las siguientes versiones corregidas o superiores.

| Rama de PHP | Versión mínima segura |
| --- | --- |
| PHP 8.5 | 8.5.12 |
| PHP 8.4 | 8.4.27 |
| PHP 8.3 | 8.3.36 |
| PHP 8.2 | 8.2.35 |

Las ramas 8.1 y anteriores están fuera de soporte y no tienen versión corregida regular. PHP solo ofreció retroportes limitados de código fuente para 7.4, 8.0 y 8.1. Estas instalaciones deben migrarse a una rama soportada o, mientras tanto, usar un build corregido del proveedor de la distribución, junto con la mitigación temporal de la sección 4.

La rama 8.2 se acepta como mínimo, pero su soporte de seguridad termina cerca de diciembre de 2026 (verificar en php.net); cuando sea posible, se prefiere 8.3 u 8.4 como destino.

## 3. Procedimiento de ejecución[](25_Lineamientos%20de%20actualizaci%C3%B3n%20de%20seguridad%20de%20PHP.md)

### Paso 1: Inventario y verificación previa[](25_Lineamientos%20de%20actualizaci%C3%B3n%20de%20seguridad%20de%20PHP.md)

- Ejecutar `php -v` (versión de la línea de comandos) y `php-fpm -v` (versión del binario del servidor web). Pueden diferir, y la que importa es la que atiende la web. Si hay varias ramas de PHP instaladas, revisarlas todas.
- Confirmar la fuente del paquete PHP (repositorio oficial de la distribución, PPA de Ondřej Surý o repositorio de Remi), para asegurar que se obtiene el paquete parcheado correcto.
- En paquetes de distribución, la corrección puede estar retroportada y conservar el número de versión anterior. En ese caso, validar con el changelog del paquete y el aviso del proveedor.

### Paso 2: Actualización[](25_Lineamientos%20de%20actualizaci%C3%B3n%20de%20seguridad%20de%20PHP.md)

Usar el gestor de paquetes de la distribución. Ejemplo en Debian o Ubuntu:

```
```

```
```

| 1 | sudo apt update && sudo apt install --only-upgrade 'php8.x*' |
| --- | --- |

Reemplazar `8.x` por la rama correspondiente. Ejemplo en RHEL, Rocky o Fedora:

```
```

```
```

| 1 | sudo dnf upgrade 'php*' |
| --- | --- |

### Paso 3: Reinicio (crítico)[](25_Lineamientos%20de%20actualizaci%C3%B3n%20de%20seguridad%20de%20PHP.md)

No recargar (`reload`): reiniciar (`restart`). Los workers antiguos de PHP-FPM pueden seguir ejecutando código viejo en memoria.

```
```

```
```

| 1 | sudo systemctl restart php8.x-fpm |
| --- | --- |

Si se usa Apache en modo mod_php, reiniciar Apache. Reiniciar también cualquier otro servicio que cargue PHP.

### Paso 4: Verificación[](25_Lineamientos%20de%20actualizaci%C3%B3n%20de%20seguridad%20de%20PHP.md)

- Confirmar con `php-fpm -v` la versión del binario instalado.
- Confirmar que el servicio fue reiniciado después de la actualización, revisando la hora de inicio:
  

```
```

```
```

| 1 | systemctl status php8.x-fpm |
| --- | --- |

- Revisar los registros de errores de PHP en busca de nuevas advertencias de obsolescencia (deprecation) o errores fatales.

## 4. Mitigación temporal (solo cuando no se pueda actualizar de inmediato)[](25_Lineamientos%20de%20actualizaci%C3%B3n%20de%20seguridad%20de%20PHP.md)

Si por restricciones del negocio no es posible actualizar de inmediato, se puede aplicar una contención temporal. No es una solución definitiva y no hace segura una instalación sin parchear.

- En `php.ini` (o en el pool de PHP-FPM o la configuración del servidor), establecer `session.upload_progress.enabled=0`. No se debe definir con `ini_set()` ni con `.user.ini`.
- Reiniciar el servicio para que el cambio tome efecto.
- En PHP 8.5, establecer también `fatal_error_backtraces=0` de forma administrativa.
- Consultar el aviso de seguridad de PHP para las medidas adicionales aplicables a CVE-2026-109618 (límites de memoria y de peticiones multipart).

Cada servidor con mitigación temporal debe tener un responsable y una fecha límite para aplicar la actualización.

## 5. Pruebas de regresión y confirmación[](25_Lineamientos%20de%20actualizaci%C3%B3n%20de%20seguridad%20de%20PHP.md)

Tras la actualización, es obligatorio verificar:

- El inicio de sesión en los paneles de administración de las aplicaciones y sus funciones principales (por ejemplo, pagos y carga de archivos) funcionan correctamente.
- Los registros de errores de PHP no contienen nuevos errores fatales.
- Los módulos de extensiones de terceros (por ejemplo, controladores de bases de datos y extensiones de caché) cargan correctamente.

Si alguna verificación falla, se registra el resultado como fallo o reversa y se escala al equipo de Desarrollo antes de reabrir el servicio. Mientras el servidor permanezca en una versión vulnerable, debe mantenerse la mitigación temporal de la sección 4.

## 6. Registro y reporte[](25_Lineamientos%20de%20actualizaci%C3%B3n%20de%20seguridad%20de%20PHP.md)

Registrar la siguiente información para cada servidor y completar el reporte de cierre:

| Campo | Detalle |
| --- | --- |
| Servidor o IP |  |
| Versión de PHP antes de la actualización |  |
| Versión de PHP después de la actualización |  |
| Hora de finalización |  |
| Operador |  |
| Resultado de la verificación | Éxito, fallo o reversa |

## 7. Responsabilidades[](25_Lineamientos%20de%20actualizaci%C3%B3n%20de%20seguridad%20de%20PHP.md)

- **Equipo de Operaciones:** ejecutar la actualización, el reinicio y la verificación.
- **Equipo de Desarrollo y Aplicaciones:** confirmar la compatibilidad de la aplicación con la versión objetivo y participar en las pruebas de regresión.
- **Equipo de Seguridad:** confirmar la vulnerabilidad, supervisar el avance de la actualización y realizar la verificación final.
