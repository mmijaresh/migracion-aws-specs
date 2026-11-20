---
title: "Pipeline Continuous Testing QAN Android"
module: "CoE Devops"
source_html: "A30.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline Continuous Testing QAN Android[](A30_Pipeline%20Continuous%20Testing%20QAN%20Android.md)

Fecha: 03-04-2024 22:27

[](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/assets/guideline/testing-continuo/pipeline-cont-test-qan/qan.jpg)

En el presente documento se detalla los lineamientos para la configuración de las capabilities de los pipeline de QAN en Android.

# CONTROL DE VERSIONES DEL DOCUMENTO[](A30_Pipeline%20Continuous%20Testing%20QAN%20Android.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 03/04/2024 | Versión inicial | Katherine Gamboa |

# Propósito[](A30_Pipeline%20Continuous%20Testing%20QAN%20Android.md)

Establecer un lineamiento para la configuración de las capabilities de saucelabs en los proyectos de testing.

## 1. Uso de Appium 2.0[](A30_Pipeline%20Continuous%20Testing%20QAN%20Android.md)

- Para las ejecuciones en Android se va usar la versión de Appium 2.0
                     **"appiumVersion", "2.0.0"**

## 2. Configuración de Capabilities[](A30_Pipeline%20Continuous%20Testing%20QAN%20Android.md)

Se deberá considerar la siguiente estructura de configuración para las capabilities del archivo YAML de su proyecto:

### Ejemplo:[](A30_Pipeline%20Continuous%20Testing%20QAN%20Android.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/pipeline-cont-test-qan/capabilities.png)

Los siguientes parámetros **NO** se deben modificar para no impactar en la configuración establecida del pipeline:

- **appiumVersion: "2.0.0"**
- **automationName: UIAutomator2**
- **platformName: Android**
- **appium:platformVersion: "14.0"**

El parámetro **"appium:app": "storage: ID_APK"**, no es necesario modificarlo cuando se ejecuta a través del pipeline, ya que tomará por defecto el ID de la cuenta  configurada, cuando se ejecute localmente, se le debe colacar la URL de prueba.

## ¡IMPORTANTE![](A30_Pipeline%20Continuous%20Testing%20QAN%20Android.md)

Recodar que las ejecuciones unicamente están soportando la versión 14 de Android, los dispositivos aceptados para las ejecuciones son las que se encuentran en el **punto 3**, el cual deberá ser reemplazado en el parámetro **"appium:deviceName"**

## 3. Emuladores y versiones disponibles Saucelabs:[](A30_Pipeline%20Continuous%20Testing%20QAN%20Android.md)

Actualmente solo tenemos disponibles los siguientes dispositivos y versiones:

**Versión:  Android 14**

**Emuladores:**

- Google Pixel 7 Pro GoogleAPI Emulator
- Google Pixel 4 GoogleAPI Emulator
- Google Pixel 4a (5G) GoogleAPI Emulator
- Google Pixel 4 XL GoogleAPI Emulator
- Google Pixel 5a GoogleAPI Emulator
- Google Pixel 6 GoogleAPI Emulator
- Google Pixel 7 GoogleAPI Emulator
- Google Pixel 4a GoogleAPI Emulator
- Google Pixel 5 GoogleAPI Emulator
- Google Pixel 6 Pro GoogleAPI Emulator
- Google Pixel 6a GoogleAPI Emulator
- Google Pixel 7a GoogleAPI Emulator
- Google Pixel 8 GoogleAPI Emulator
- Google Pixel 8 Pro GoogleAPI Emulator
