---
title: "Creación de cuenta nueva de aplicación New Relic"
module: "CoE Observabilidad"
source_html: "07.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Observabilidad'?](02_Observabilidad.md)
- [Visión y Mision](03_Visi%C3%B3n%20y%20Mision.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/coe-observability/overview/roadmap/)

---

# **Creación de cuenta nueva de aplicación New Relic**[](07_Creaci%C3%B3n%20de%20cuenta%20nueva%20de%20aplicaci%C3%B3n%20New%20Relic.md)

## 1. Crear Cuenta Nueva[](07_Creaci%C3%B3n%20de%20cuenta%20nueva%20de%20aplicaci%C3%B3n%20New%20Relic.md)

Ingresamos con el usuario full-platform, clic en el nombre de usuario, luego ir a la opción Access Management, luego en el tab “Account” y finalmente en el botón “Create Account”

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-cuenta-NewRelic/01.png)

Ingresar el nombre de la cuenta, “Nombre de Aplicación + Entorno”, el entorno puede ser dev, cert, prev o prod. Y finalmente clic en botón “Create Account”

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-cuenta-NewRelic/02.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-cuenta-NewRelic/03.png)

En el caso de esta aplicación se ha creado 3 cuentas.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-cuenta-NewRelic/04.png)

## 2. Brindar Acceso al grupo[](07_Creaci%C3%B3n%20de%20cuenta%20nueva%20de%20aplicaci%C3%B3n%20New%20Relic.md)

Se crea un nuevo grupo para la aplicación, para eso es necesario dar clic en el tab “Groups” y luego clic en el botón “Create New Group”.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-cuenta-NewRelic/05.png)

Se asigna los usuarios miembros al nuevo grupo creado.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-cuenta-NewRelic/06.png)

Se asigna la nuevas cuentas y rol al grupo creado.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-cuenta-NewRelic/07.png)

Finalmente para el usuario full-platform debemos agregar el rol y cuenta a cualquiera de los grupos a la que tiene acceso como por ejemplo “ASG_OPERACIONES_CLOUD_TDP” y validamos que se pueda visualizar las nuevas cuentas creadas.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-observability/assets/new-relic/creacion-cuenta-NewRelic/08.png)
