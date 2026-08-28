# 📚 Repositorio de Historias de Usuario y Especificaciones Funcionales

Este repositorio contiene la arquitectura de requerimientos, glosarios globales y generador automatizado de Historias de Usuario (10 Secciones) para el proyecto de migración a AWS.

---

## 📁 Estructura del Proyecto

```text
historias-usuario/
├── .gemini/skills/generar-historia-usuario/   # Skill de Antigravity para automatización
├── 00_glosario/                               # Fuente única de verdad (Reglas RN y Mensajes MSG)
│   └── glosario-global.md
├── 01_plantillas_para_funcionales/            # Plantillas oficiales de levantamiento
│   ├── template-input-brief.md                # Formulario para el analista
│   └── plantilla-entregable-10-secciones.md   # Estándar corporativo de salida
├── 01_borradores/                             # Borradores e inputs recibidos del equipo
├── 02_assets_capturas/                        # Capturas de pantallas legacy y mockups
└── 03_historias_generadas/                    # Entregables finales procesados por la IA
```

---

## 🚀 Flujo de Trabajo

1. **Levantamiento:** El analista copia `01_plantillas_para_funcionales/template-input-brief.md`, lo completa con su caso y lo guarda en `01_borradores/US-XXX.md`.
2. **Evidencias visuales:** Si existen capturas de la plataforma actual, se guardan en `02_assets_capturas/`.
3. **Generación con Antigravity:**
   ```text
   Genera la historia de usuario para 01_borradores/US-XXX.md
   ```
4. **Entregable Oficial:** El archivo final se genera automáticamente en `03_historias_generadas/US-XXX.md` con 10 secciones, diagramas Mermaid y criterios Gherkin.
