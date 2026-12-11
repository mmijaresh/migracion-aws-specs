---
title: "Dependencias Genesis Audit"
module: "Integración"
source_html: "_AUDIT.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Dependencias Genesis Audit[](Dependencias%20Genesis%20Audit.md)

| ArtifactId | GroupId | Location | Version variable | Version Number |
| --- | --- | --- | --- | --- |
| genesis | com.tdp.genesis | parent |  | 3.3.0 |
| genesis-bom | com.tdp.genesis | dependencyManagement-dependency-pom |  | 3.3.0 |
| jackson-databind | com.fasterxml.jackson.core | dependency |  | 2.8.13 |
| genesis-core | com.tdp.genesis | dependency | project.version | 3.3.0 |
| lombok | org.projectlombok | dependency |  | 1.18.20 |
| junit-jupiter | org.junit.jupiter | dependency |  | 5.11.4 |
| git-commit-id-maven-plugin | io.github.git-commit-id | build-plugin |  | 9.0.1 |
| maven-jar-plugin | org.apache.maven.plugins | build-plugin |  | 3.4.2 |
