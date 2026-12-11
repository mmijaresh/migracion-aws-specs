---
title: "Troubleshooting BdE"
module: "Integración"
source_html: "40.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Troubleshooting BdE[](40_Troubleshooting%20BdE.md)

## 1. CONTROL DE VERSIONES DEL DOCUMENTO[](40_Troubleshooting%20BdE.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 15/10/2024 | Versión inicial | Alberto Rios |

## 2. Propósito[](40_Troubleshooting%20BdE.md)

Este documento se ha realizado con la finalidad de poder encontrar las causas de error en algún paso de un flujo de bus de eventos o ver el estado general del flujo. Dicha búsqueda podríamos realizarlo como se muestra a continuación.

## 3. Búsqueda por New Relic[](40_Troubleshooting%20BdE.md)

Con el número de la transacción podremos realizar la búsqueda en New Relic para poder observar el estado de los pasos del flujo ejecutado además de los distintos parámetros que viajan por los participantes.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/bde-troubleshooting/Imagen1.png)

*Ejemplo de búsqueda por “tel.numTx”:”1023923”*

## 4. Buscar por trx_id (id de transacción) en la BD[](40_Troubleshooting%20BdE.md)

Por el “orchestrator” para poder visualizar el estado de los pasos del flujo ejecutado

```
```

```
```

| 1 | SELECT MSG_ID, MSG_HEADERS, MSG_PAYLOAD, COD_STATUS, TRX_ID, COD_EVENTFLOW, COD_STEPFLOW, FEC_PUBLISHMSG, FEC_INIPROCESSMSG, FEC_FINPROCESSMSG, FEC_REGIS, LOG_ERROR, NUM_RETRY FROM APP_JAZZIT.TEVENT_ORCHESTRATOR TQ WHERE TQ.TRX_ID = 'NUMERO DE TRANSACCION'; |
| --- | --- |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/bde-troubleshooting/Imagen2.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/bde-troubleshooting/Imagen3.png)

Por el “event receiver” para poder visualizar el estado general del flujo

```
```

```
```

| 1 | SELECT TRX_ID, TRX_PAYLOAD, COD_TYPEEVENTFLOW, COD_STATUS, FEC_INIPROCESS, FEC_FINPROCESS, FEC_REGIS, TRX_BUSINESSID, LOG_ERROR, DES_CAUSEERROR, TRX_ID_PARENT FROM APP_JAZZIT.TEVENT_RECEIVER TR WHERE TR.TRX_ID = '4446'; |
| --- | --- |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/bde-troubleshooting/Imagen4.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/bde-troubleshooting/Imagen5.png)

## 5. Buscar por tópicos kafka[](40_Troubleshooting%20BdE.md)

Buscar en los tópicos los mensajes publicados por el orquestador o los participantes, donde se podrán realizar filtrados por el contenido del mensaje.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/bde-troubleshooting/Imagen6.png)

## 6. Buscar en los mismos logs de cada microservicio[](40_Troubleshooting%20BdE.md)

Por NUM_TX número de la transacción

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/bde-troubleshooting/Imagen7.png)

 

*Imagen de los logs de “eventorchestrator”*

Por MSG_ID

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/bde-troubleshooting/Imagen8.png)

 

*Imagen de los logs de “listenercreateorder”*
