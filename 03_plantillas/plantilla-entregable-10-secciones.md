# Estructura de Historia de Usuario (Entregable Final)

## Índice de la Historia

- [Declaración de la Historia](#declaración-de-la-historia)
- [Descripción del Requerimiento](#descripción-del-requerimiento)
  - [Detalle de la necesidad](#detalle-de-la-necesidad)
  - [Solución funcional](#solución-funcional)
- [Consideraciones](#consideraciones)
- [Consideraciones Técnicas](#consideraciones-técnicas)
- [Dependencias](#dependencias)
- [Diagramas, Flujos y/o Mockups](#diagramas-flujos-yo-mockups)
- [Prototipos](#prototipos)
- [Posibles Escenarios](#posibles-escenarios)
- [Criterios de Aceptación](#criterios-de-aceptación)
- [Referencias](#referencias)

---

# USXXX -- [Nombre de la Historia de Usuario]

## 1. Declaración de la Historia

**Como** [Rol o tipo de usuario]  
**Quiero/Necesito** [Funcionalidad o necesidad]  
**Para** [Objetivo, beneficio o valor esperado]

---

## 2. Descripción del Requerimiento

### 2.1 Detalle de la necesidad
[Describir la necesidad que origina la Historia de Usuario, indicando el contexto, el problema o necesidad que se desea resolver, los usuarios involucrados y el objetivo funcional.]

### 2.2 Solución funcional
[Describir el comportamiento funcional esperado del sistema para atender la necesidad.]

La solución deberá contemplar:
- [Funcionalidad o comportamiento principal].
- [Acciones disponibles para el usuario].
- [Información que debe visualizarse].
- [Validaciones].
- [Estados].
- [Mensajes].
- [Restricciones].
- [Comportamientos alternativos].

---

## 3. Consideraciones

- [Regla o condición funcional - Expansión de RN].
- [Restricción].
- [Validación].
- [Límite o parámetro].
- [Comportamiento ante ausencia de información].
- [Mensaje de confirmación o error].
- [Excepción identificada].

---

## 4. Consideraciones Técnicas

> Incluir únicamente información técnica conocida o confirmada. Si la información todavía no está definida, indicar **Pendiente de definición técnica**.

### 4.1 Servicios / API
- **Servicio:** [Nombre / N/A / Pendiente]
- **Operación:** [Operación / N/A / Pendiente]
- **Endpoint:** [Endpoint / N/A / Pendiente]

### 4.2 Parametrización / Base de Datos
- [Parámetro, entidad, tabla o atributo, cuando corresponda.]

### 4.3 Integraciones
- [Sistema, servicio o componente relacionado.]

---

## 5. Dependencias

- **Historias de Usuario:** [USXXX / N/A]
- **Servicios / APIs:** [Servicio / N/A]
- **Configuraciones:** [Configuración requerida / N/A]
- **Sistemas externos:** [Sistema / N/A]
- **Dependencias funcionales:** [Descripción / N/A]
- **Bloqueantes:** [Descripción / Ninguno]

---

## 6. Diagramas, Flujos y/o Mockups

### 6.1 Flujo funcional

```mermaid
flowchart TD
    A[Inicio] --> B[Acción de Usuario]
    B --> C{Validación}
    C -->|Válido| D[Procesamiento]
    C -->|Inválido| E[Mensaje de Error]
    D --> F[Fin Exitoso]
```

1. [Inicio].
2. [Acción del usuario].
3. [Validación del sistema].
4. [Procesamiento].
5. [Resultado].
6. [Fin].

### 6.2 Diagrama / Mockup

#### 6.2.1 Referencia Plataforma Actual (As-Is)
![Referencia Sistema Actual](../02_assets_capturas/legacy_captura.png)
> [!NOTE]
> Comportamiento actual en plataforma origen.

---

## 7. Prototipos

### [Nombre de pantalla / funcionalidad]
![Prototipo To-Be](../02_assets_capturas/mockup_propuesto.png)

Consideraciones de interfaz:
- **Estado inicial:** [Descripción]
- **Estado exitoso:** [Descripción]
- **Estado vacío:** [Descripción]
- **Validaciones en vivo:** [Descripción]
- **Mensajes de confirmación:** [Descripción]
- **Mensajes de error:** [Descripción]
- **Navegación:** [Descripción]

---

## 8. Posibles Escenarios

### Escenario 01 -- [Nombre del Escenario Principal / Happy Path]
[Descripción detallada del camino principal exitoso.]

### Escenario 02 -- [Nombre del Escenario Alternativo]
[Descripción de flujos secundarios o cancelaciones.]

### Escenario 03 -- [Nombre del Escenario de Error / Validación]
[Descripción del comportamiento ante fallos o incumplimiento de reglas.]

---

## 9. Criterios de Aceptación

> Los criterios de aceptación deben ser verificables y servir como base para la elaboración de los casos de prueba.

### Criterio 01 -- [Flujo Principal Exitoso]
**Dado** que [contexto o precondición]  
**Cuando** [acción o evento]  
**Entonces** [resultado esperado con mensaje oficial MSG]

### Criterio 02 -- [Validación de Regla de Negocio]
**Dado** que [contexto previo]  
**Cuando** [se infringe la regla RN-XXX]  
**Entonces** [se bloquea la acción y se muestra MSG-ERR-XXX]

### Criterio 03 -- [Escenario Alternativo / Cancelación]
**Dado** que [contexto alternativo]  
**Cuando** [acción de cancelación]  
**Entonces** [el sistema mantiene el estado original sin cambios]

### Criterio 04 -- [Manejo de Errores Técnicos]
**Dado** que [falla de comunicación con el servicio backend]  
**Cuando** [se procesa la solicitud]  
**Entonces** [se muestra MSG-ERR-001 y se registra en logs]

---

## 10. Referencias

- **Figma / Prototipo:** [Enlace / N/A]
- **Historias relacionadas:** [USXXX / N/A]
- **Servicios relacionados:** [Servicio / N/A]
- **Documento funcional / requerimiento origen:** [RF-XXX / Documento / N/A]
- **Otras referencias:** [Referencia / N/A]
