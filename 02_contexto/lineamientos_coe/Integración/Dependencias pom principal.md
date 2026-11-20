---
title: "Dependencias pom principal"
module: "Integración"
source_html: "_POM.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Dependencias pom principal[](Dependencias%20pom%20principal.md)

| ArtifactId | GroupId | Location | Version variable | Version Number |
| --- | --- | --- | --- | --- |
|  |  |  | project.build.sourceEncoding | UTF-8 |
|  |  |  | maven.compiler.source | 21 |
|  |  |  | maven.compiler.target | 21 |
| Genesis |  |  | genesis.version | 3.3.0 |
| genesis-bom | com.tdp.genesis | dependencyManagement-dependency | genesis.version | 3.3.0 |
| checkstyle | com.puppycrawl.tools | dependency's maven-checkstyle-plugin | checkstyle.version | 10.23.1 |
| maven-checkstyle-plugin |  | build - pluginManagement - plugin | checkstyle.plugin.version | 3.6.0 |
| flatten-maven-plugin | org.codehaus.mojo | build - pluginManagement - plugin | flatten.plugin.version | 1.7.0 |
| jacoco-maven-plugin | org.jacoco | build - pluginManagement - plugin | jacoco.plugin.version | 0.8.13 |
| maven-jxr-plugin | org.apache.maven.plugins | reporting-plugin | maven.jxr.plugin.version | 3.6.0 |
| maven-clean-plugin | org.apache.maven.plugins | build - pluginManagement - plugin | maven-clean.plugin.version | 3.4.1 |
| maven-compiler-plugin | org.apache.maven.plugins | build - pluginManagement - plugin | maven-compiler.plugin.version | 3.13.0 |
| maven-dependency-plugin | org.apache.maven.plugins | build - pluginManagement - plugin | maven-dependency.plugin.version | 3.8.1 |
| maven-deploy-plugin | org.apache.maven.plugins | build - pluginManagement - plugin | maven-deploy.plugin.version | 3.1.4 |
| maven-install-plugin | org.apache.maven.plugins | build - pluginManagement - plugin | maven-install.plugin.version | 3.1.4 |
| maven-javadoc-plugin | org.apache.maven.plugins | build - pluginManagement - plugin | maven-javadoc.plugin.version | 3.11.2 |
| maven-jxr-plugin | org.apache.maven.plugins | build - pluginManagement - plugin | maven-jxr.plugin.version | 3.6.0 |
| maven-project-info-reports-plugin | org.apache.maven.plugins | build - pluginManagement - plugin | maven-project-info-reports.plugin.version | 3.9.0 |
| maven-resources-plugin | org.apache.maven.plugins | build - pluginManagement - plugin | maven-resources.plugin.version | 3.3.1 |
| maven-site-plugin | org.apache.maven.plugins | build - pluginManagement - plugin | maven-site.plugin.version | 4.0.0-M16 |
| maven-source-plugin | org.apache.maven.plugins | build - pluginManagement - plugin | maven-source.plugin.version | 3.3.1 |
| maven-surefire-plugin | org.apache.maven.plugins | build - pluginManagement - plugin | maven-surefire.plugin.version | 3.5.3 |
| git-commit-id-maven-plugin | io.github.git-commit-id | build - pluginManagement - plugin | git-commit-id.plugin.version | 9.0.1 |
| maven-jar-plugin | org.apache.maven.plugins | build - pluginManagement - plugin | maven-jar.plugin.version | 3.4.2 |
| maven-checkstyle-plugin |  | plugins-plugin |  | 3.6.0 |
| flatten-maven-plugin | org.codehaus.mojo | plugins-plugin |  | 1.7.0 |
| jacoco-maven-plugin | org.jacoco | plugins-plugin |  | 0.8.13 |
