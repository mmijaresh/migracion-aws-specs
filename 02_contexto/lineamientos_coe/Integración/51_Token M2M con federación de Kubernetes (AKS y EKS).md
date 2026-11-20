---
title: "Token M2M con federación de Kubernetes (AKS y EKS)"
module: "Integración"
source_html: "51.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Token M2M con federación de Kubernetes (AKS y EKS)

```
Error : Image not created
```

```
Args : ['mmdc', '-p', '/tmp/tmpxxxenrsh/puppeteer-config.json', '-o', '/tmp/tmpxxxenrsh/out.svg']
```

```
stdout : Generating single mermaid chart
```

```
stderr :
No input file specified, reading from stdin. If you want to specify an input file, please use `-i .` You can use `-i -` to read from stdin and to suppress this warning.

Error: Failed to launch the browser process!
/root/.cache/puppeteer/chrome-headless-shell/linux-131.0.6778.204/chrome-headless-shell-linux64/chrome-headless-shell: error while loading shared libraries: libgbm.so.1: cannot open shared object file: No such file or directory

TROUBLESHOOTING: https://pptr.dev/troubleshooting

    at Interface.onClose (file:///usr/lib/node_modules/@mermaid-js/mermaid-cli/node_modules/@puppeteer/browsers/lib/esm/launch.js:303:24)
    at Interface.emit (node:events:529:35)
    at Interface.close (node:internal/readline/interface:534:10)
    at Socket.onend (node:internal/readline/interface:260:10)
    at Socket.emit (node:events:529:35)
    at endReadableNT (node:internal/streams/readable:1400:12)
    at process.processTicksAndRejections (node:internal/process/task_queues:82:21)

```

```
graph code : sequenceDiagram
    participant K as kubelet / API server (AKS)
    participant P as Pod ms + token-m2m
    participant KC as Keycloak (realm)
    participant API as 3Scale / API de negocio
    K->>P: Proyecta SA token (aud = issuer del realm, exp corto) y lo rota
    P->>KC: POST /token
grant_type=client_credentials
client_assertion = SA token
    KC->>K: Lee JWKS del issuer del clúster (OIDC discovery)
    KC->>KC: Valida firma, iss, aud y sub → ubica el client
    KC-->>P: access_token + expires_in
    P->>API: Authorization: Bearer access_token
```
