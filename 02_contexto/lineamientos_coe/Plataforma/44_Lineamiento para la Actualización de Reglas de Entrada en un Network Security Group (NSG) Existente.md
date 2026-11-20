---
title: "Lineamiento para la Actualización de Reglas de Entrada en un Network Security Group (NSG) Existente"
module: "Plataforma"
source_html: "44.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

# Lineamiento para la Actualización de Reglas de Entrada en un Network Security Group (NSG) Existente[](43_Lineamiento%20para%20la%20Actualizaci%C3%B3n%20de%20Reglas%20de%20Entrada%20en%20un%20Network%20Security%20Group%20%28NSG%29%20Existente.md)

---

| **Autor** | **Fecha** | **Versión** |
| --- | --- | --- |
| Mayron Curay | 26 de noviembre de 2024 | 1.0 |

## Objetivo:[](43_Lineamiento%20para%20la%20Actualizaci%C3%B3n%20de%20Reglas%20de%20Entrada%20en%20un%20Network%20Security%20Group%20%28NSG%29%20Existente.md)

Actualizar las reglas de entrada de un **Network Security Group (NSG)** existente para garantizar la seguridad de la red, controlando el tráfico entrante según las mejores prácticas y necesidades específicas de la infraestructura.

# Listado de Network Security Groups (NSG) en la Suscripción **Genesis**[](43_Lineamiento%20para%20la%20Actualizaci%C3%B3n%20de%20Reglas%20de%20Entrada%20en%20un%20Network%20Security%20Group%20%28NSG%29%20Existente.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/infraestructure-ad/apim/apim-appgw-main-nsg-1.jpg)

## Requisitos Previos:[](43_Lineamiento%20para%20la%20Actualizaci%C3%B3n%20de%20Reglas%20de%20Entrada%20en%20un%20Network%20Security%20Group%20%28NSG%29%20Existente.md)

1. **Permisos**: Asegurar de contar con permisos de **Administrador** o **Colaborador** en la suscripción de Azure donde se encuentra el NSG.
2. **Conocimiento de la Infraestructura**: Conoce las aplicaciones y servicios que se ejecutan en la red, así como las IPs y rangos de puertos que deben ser accesibles.
3. **Evaluación de Seguridad**: Realiza un análisis de seguridad para verificar las configuraciones actuales y definir los cambios necesarios.
4. **Backup**: Antes de realizar cambios, realiza una exportación de las reglas existentes del NSG.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/infraestructure-ad/apim/apim-appgw-main-nsg-2.jpg)

## Pasos para la Actualización de Reglas de Entrada:[](43_Lineamiento%20para%20la%20Actualizaci%C3%B3n%20de%20Reglas%20de%20Entrada%20en%20un%20Network%20Security%20Group%20%28NSG%29%20Existente.md)

### 1. **Acceso al NSG**[](43_Lineamiento%20para%20la%20Actualizaci%C3%B3n%20de%20Reglas%20de%20Entrada%20en%20un%20Network%20Security%20Group%20%28NSG%29%20Existente.md)

- Accede al **Portal de Azure** y navega a **Network Security Groups**.
- Selecciona el NSG que deseas actualizar.

### 2. **Evaluación de Reglas Existentes**[](43_Lineamiento%20para%20la%20Actualizaci%C3%B3n%20de%20Reglas%20de%20Entrada%20en%20un%20Network%20Security%20Group%20%28NSG%29%20Existente.md)

- Revisa las reglas de entrada actuales en el NSG.
- Identifica las reglas obsoletas, innecesarias o demasiado permisivas que deben ser eliminadas o modificadas.
- Identifica nuevas reglas que deban ser agregadas según los requerimientos de seguridad o cambios en la infraestructura.

### 3. **Modificar o Agregar Reglas de Entrada**[](43_Lineamiento%20para%20la%20Actualizaci%C3%B3n%20de%20Reglas%20de%20Entrada%20en%20un%20Network%20Security%20Group%20%28NSG%29%20Existente.md)

Para agregar o modificar reglas de entrada en el NSG:

- **Regla de Entrada para HTTP/HTTPS**:

  - **Origen**: `Direcciones IP`
  - **Dirección de IP Origen/Rango CIDR**: `Dirección IP o Rango de Direcciones IP`
  - **Rango de Puertos Origen**: `*`
  - **Destino**: `Any`
  - **Servicio**: `HTTPS`
  - **Rangos de puerto destino**: `443`
  - **Protocolo**: `TCP`
  - **Acción**: `Permitir`
  - **Prioridad**: (de acuerdo a la secuencia)
  - **Nombre**: (de acuerdo a la secuencia)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/infraestructure-ad/apim/apim-appgw-main-nsg-3.jpg)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/infraestructure-ad/apim/apim-appgw-main-nsg-4.jpg)

### 4. **Validar las Reglas**[](43_Lineamiento%20para%20la%20Actualizaci%C3%B3n%20de%20Reglas%20de%20Entrada%20en%20un%20Network%20Security%20Group%20%28NSG%29%20Existente.md)

- Asegurar que las reglas agregadas no interfieran con los servicios críticos.
- **Prueba de Conectividad**: Realiza pruebas de conectividad desde direcciones IP específicas para asegurarte de que las reglas de entrada se han implementado correctamente.

### 5. **Monitoreo y Registro**[](43_Lineamiento%20para%20la%20Actualizaci%C3%B3n%20de%20Reglas%20de%20Entrada%20en%20un%20Network%20Security%20Group%20%28NSG%29%20Existente.md)

- Activa el **Monitoreo de NSG** para registrar el tráfico entrante y las denegaciones de acceso. Esto se puede hacer mediante **Azure Monitor** y **Network Watcher**.
- Configura alertas para notificarte en caso de cambios en las reglas o intentos de acceso no autorizado.

### 6. **Documentación**[](43_Lineamiento%20para%20la%20Actualizaci%C3%B3n%20de%20Reglas%20de%20Entrada%20en%20un%20Network%20Security%20Group%20%28NSG%29%20Existente.md)

- Documente las nuevas reglas y las justificaciones de seguridad para cada una de ellas.
- Guarda una copia de las reglas previas y las modificaciones realizadas.

## Recomendaciones de Seguridad:[](43_Lineamiento%20para%20la%20Actualizaci%C3%B3n%20de%20Reglas%20de%20Entrada%20en%20un%20Network%20Security%20Group%20%28NSG%29%20Existente.md)

- **Principio de Menor Privilegio**: Limita el acceso a los puertos solo a las direcciones IP necesarias.
- **Control de Acceso por Red**: Utiliza la segmentación de red (subredes) para restringir el acceso solo a las partes necesarias de la red.
- **Monitoreo Continuo**: Revisa regularmente las reglas y ajusta según sea necesario a medida que cambian los requisitos de seguridad.
- **Revisión Periódica**: Establece un calendario para revisar las reglas de NSG y asegurarte de que siguen cumpliendo con los requisitos de seguridad.

## Resumen:[](43_Lineamiento%20para%20la%20Actualizaci%C3%B3n%20de%20Reglas%20de%20Entrada%20en%20un%20Network%20Security%20Group%20%28NSG%29%20Existente.md)

Este lineamiento establece los pasos para actualizar reglas de entrada en un **Network Security Group (NSG)**, garantizando seguridad y accesibilidad. Requiere permisos adecuados, conocimiento de la red, y un análisis previo para identificar reglas obsoletas o necesidades nuevas. El proceso incluye: acceder al NSG en el Portal de Azure, evaluar y modificar reglas (como permitir HTTPS en el puerto 443), validar con pruebas de conectividad, y documentar los cambios realizados. Además, se recomienda activar el monitoreo con **Azure Monitor**, aplicar el principio de menor privilegio, segmentar redes con subredes, y realizar revisiones periódicas para mantener la seguridad alineada con los cambios en la infraestructura.
