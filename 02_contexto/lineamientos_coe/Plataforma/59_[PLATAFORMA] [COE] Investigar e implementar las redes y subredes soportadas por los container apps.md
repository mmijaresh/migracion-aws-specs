---
title: "[PLATAFORMA] [COE] Investigar e implementar las redes y subredes soportadas por los container apps"
module: "Plataforma"
source_html: "59.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

# **[PLATAFORMA] [COE] Investigar e implementar las redes y subredes soportadas por los container apps**[](59_%5BPLATAFORMA%5D%20%5BCOE%5D%20Investigar%20e%20implementar%20las%20redes%20y%20subredes%20soportadas%20por%20los%20container%20apps.md)

**TEC-4778**

Con el presente documento se investigan las redes y subredes soportadas por los Azure Container Apps de acuerdo a lo establecido en el Container Environment. 

Se verifica en la solucion, no se tiene un parametro por el que controle el outbound_ip_addresses, http_scale_rule, max_replicas y min_replicas. 

```
```

```
```

| 1 | "resources": [ { "mode": "managed", "type": "azurerm_container_app", "name": "app01", "provider": "provider[\"Terraform Registry , "instances": [ { "schema_version": 0, "attributes": { "container_app_environment_id": "/subscriptions/b892494a-44a7-437b-a2f7-bc484f521353/resourceGroups/RG-genesis-dev/providers/Microsoft.App/managedEnvironments/cae-cgonzales1-dev", "custom_domain_verification_id": "F76BE8A38FD1C92FBDB37BD2B4C8815BEC2E4674160C64873F4508374AF4C877", "dapr": [], "id": "/subscriptions/b892494a-44a7-437b-a2f7-bc484f521353/resourceGroups/RG-genesis-dev/providers/Microsoft.App/containerApps/aca-cgonzales1-app01-dev", "identity": [], "ingress": [], "latest_revision_fqdn": "", "latest_revision_name": "aca-cgonzales1-app01-dev--xh80f26", "location": "eastus2", "name": "aca-cgonzales1-app01-dev", "outbound_ip_addresses": [ "20.161.140.211" ], "registry": [], "resource_group_name": "RG-genesis-dev", "revision_mode": "Single", "secret": [], "tags": null, "template": [ { "azure_queue_scale_rule": [], "container": [ { "args": null, "command": null, "cpu": 0.25, "env": [], "ephemeral_storage": "1Gi", "image": "docker.io/hello-world:latest", "liveness_probe": [], "memory": "0.5Gi", "name": "simple-hello-world-container", "readiness_probe": [], "startup_probe": [], "volume_mounts": [] } ], "custom_scale_rule": [], "http_scale_rule": [], "init_container": [], "max_replicas": 10, "min_replicas": 0, "revision_suffix": "", "tcp_scale_rule": [], "volume": [] } ], "timeouts": null, "workload_profile_name": "" }, "sensitive_attributes": [ [ { "type": "get_attr", "value": "custom_domain_verification_id" } ] ], "private": "eyJlMmJmYjczMC1lY2FhLTExZTYtOGY4OC0zNDM2M2JjN2M0YzAiOnsiY3JlYXRlIjoxODAwMDAwMDAwMDAwLCJkZWxldGUiOjE4MDAwMDAwMDAwMDAsInJlYWQiOjMwMDAwMDAwMDAwMCwidXBkYXRlIjoxODAwMDAwMDAwMDAwfX0=", "dependencies": [ "azurerm_container_app_environment.cae", "azurerm_log_analytics_workspace.log", "module.vnet.azurerm_subnet.public_subnet", "module.vnet.azurerm_virtual_network.virtual_network" ] } ] |
| --- | --- |

## **Conclusión:**[](59_%5BPLATAFORMA%5D%20%5BCOE%5D%20Investigar%20e%20implementar%20las%20redes%20y%20subredes%20soportadas%20por%20los%20container%20apps.md)

Se sugiere estos parametros modificarlos en un archivo aparte o en el main.tf
