---
title: "Plugin y dependencias Parent - Spring"
module: "Integración"
source_html: "_PARENT.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Plugin y dependencias Parent - Spring[](Plugin%20y%20dependencias%20Parent%20-%20Spring.md)

| ArtifactId | GroupId | Location | Version variable | Version Number |
| --- | --- | --- | --- | --- |
|  |  |  | java.version | 21 |
|  |  |  | maven.version | 3.9.9 |
|  |  |  | project.build.sourceEncoding | UTF-8 |
|  |  |  | project.reporting.outputEncoding | UTF-8 |
|  |  |  | enforcer.searchTransitive | true |
|  |  |  | failOnNoGitDirectory | false |
| spring-boot-maven-plugin | org.springframework.boot | build-pluginManagement-plugin | - | 3.3.12 |
| genesis-bom | com.tdp.genesis | dependencyManagement-dependency | genesis.version | 3.3.0 |
|  |  |  | maven-dependency.plugin.version | 3.8.1 |
| maven-compiler-plugin | org.apache.maven.plugins | build-pluginManagement-plugin | maven-compiler.plugin.version | 3.13.0 |
| maven-site-plugin | org.apache.maven.plugins | build-pluginManagement-plugin | maven-site.plugin.version | 4.0.0-M16 |
| maven-jar-plugin | org.apache.maven.plugins | build-pluginManagement-plugin | maven-jar.plugin.version | 3.4.2 |
| maven-enforcer-plugin | org.apache.maven.plugins | build-pluginManagement-plugin | enforcer.plugin.version | 3.5.0 |
| checkstyle | com.puppycrawl.tools | dependency's maven-checkstyle-plugin | checkstyle.version | 10.23.1 |
| maven-checkstyle-plugin | org.apache.maven.plugins | build-pluginManagement-plugin | checkstyle.plugin.version | 3.6.0 |
| maven-pmd-plugin | org.apache.maven.plugins | build-pluginManagement-plugin | maven-pmd.plugin.version | 3.26.0 |
| maven-project-info-reports-plugin | org.apache.maven.plugins | build-pluginManagement-plugin | maven-project-info-reports.plugin.version | 3.9.0 |
| jacoco-maven-plugin | org.jacoco | build-pluginManagement-plugin | jacoco.plugin.version | 0.8.13 |
| spotbugs-maven-plugin | com.github.spotbugs | build-pluginManagement-plugin | spotbugs.plugin.version | 4.9.3.0 |
| git-commit-id-maven-plugin | io.github.git-commit-id | build-pluginManagement-plugin | git-commit-id.plugin.version | 9.0.1 |
|  |  |  | project.build.sourceEncoding | UTF-8 |
