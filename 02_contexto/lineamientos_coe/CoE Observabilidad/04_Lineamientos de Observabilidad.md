---
title: "Lineamientos de Observabilidad"
module: "CoE Observabilidad"
source_html: "04.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Observabilidad'?](02_Observabilidad.md)
- [Visión y Mision](03_Visi%C3%B3n%20y%20Mision.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/coe-observability/overview/roadmap/)

---

# **Lineamientos de Observabilidad**[](04_Lineamientos%20de%20Observabilidad.md)

La clasificación de las aplicaciones en Críticas, Importantes y Secundarias fue definida siguiendo un enfoque estratégico basado en estándares internacionales de observabilidad, requisitos regulatorios, y necesidades específicas del negocio. Esta segmentación se fundamenta en las mejores prácticas de la industria, como el marco Site Reliability Engineering (SRE) de Google y los principios de ITIL, los cuales recomiendan priorizar recursos en función del impacto en el negocio, la criticidad operativa y los acuerdos de nivel de servicio (SLA). Asimismo, se consideraron normativas como PCI-DSS y GDPR, que exigen un monitoreo riguroso de aplicaciones que gestionan datos sensibles o transacciones críticas. Internamente, la decisión también se sustenta en el análisis del stack tecnológico existente, donde herramientas como New Relic y Datadog permiten personalizar el monitoreo según las características y el comportamiento de cada tipo de aplicación, maximizando la eficiencia operativa. Además, la adopción de métricas clave como MTTR (Mean Time to Repair), Golden Signals y políticas de retención de logs asegura la trazabilidad completa y una respuesta ágil frente a incidentes. Esta clasificación refleja un balance preciso entre las necesidades operativas y los objetivos estratégicos del negocio, facilitando la priorización de mejoras, la alineación con la estrategia organizacional y el cumplimiento de estándares internacionales de calidad y confiabilidad.

## Tipos de aplicaciones[](04_Lineamientos%20de%20Observabilidad.md)

| Aplicaciones Críticas | Aplicaciones Importantes | Aplicaciones Secundarias |
| --- | --- | --- |
| - Alto volumen transaccional   - Impacto directo en negocio   - SLAs estrictos   - Dependencia de procesos internos y externos   - Riesgo de impacto financiero significativo   - Altos costos de recuperación   - Crucial para la experiencia del usuario final   - Regulaciones y cumplimiento (ejemplo: PCI-DSS, GDPR) | - Impacto moderado en procesos internos   - SLAs flexibles   - Dependencia parcial de otros sistemas   - Impacto limitado en el cliente final | - Bajo impacto operativo   - Dependencia baja de otros sistemas   - No impacta al cliente final   - Uso limitado a horarios laborales |
| **New Relic** , **Datadog** | **Grafana**, **Zabbix**, **OpenSearch** | **Grafana**, **Zabbix**, **OpenSearch** |

---

## Comparativa de Lineamientos de Observabilidad[](04_Lineamientos%20de%20Observabilidad.md)

| Características | Aplicaciones Críticas | Aplicaciones Importantes | Aplicaciones Secundarias |
| --- | --- | --- | --- |
| Disponibilidad Objetivo | 99.99% (52.56 min/año) | 99.9% (8.76 horas/año) | 99.5% (43.8 horas/año) |
| Cobertura de Monitoreo | 24x7x365 con NOC dedicado | 24x7 con monitoreo automatizado | 8x5 (horario laboral) |
| Retención de Datos | Métricas: 13 meses   Registros: 90 días   Trazabilidad: 30 días   Eventos: 12 meses | Métricas: 6 meses   Registros: 45 días   Trazabilidad: 15 días   Eventos: 6 meses | Métricas: 3 meses   Registros: 30 días   Trazabilidad: 7 días   Eventos: 3 meses |
| Herramientas Sugeridas | - New Relic (APM + Infra)   - Dynatrace   - Datadog   - Grafana Cloud Pro   - ThousandEyes | - New Relic   - Grafana Cloud Pro   - Prometheus   - Elastic Stack | - Grafana OSS   - Prometheus   - OpenSearch   - FluentBit |
| Tiempo de Respuesta | P1: ≤ 5 minutos   P2: ≤ 15 minutos   P3: ≤ 30 minutos | P1: ≤ 15 minutos   P2: ≤ 30 minutos   P3: ≤ 60 minutos | P1: ≤ 2 horas   P2: ≤ 4 horas   P3: Siguiente día hábil |
| Sistema de Alertas | - Alertas predictivas   - Detección de anomalías con IA   - Auto-remediación   - Alertas multicanal   - Correlación de alertas | - Alertas por umbrales   - Detección básica de anomalías   - Alertas por correo y SMS | - Alertas básicas por umbrales   - Notificaciones por correo |
