---
id: HU-USR-003
title: "Especificación Funcional: Formulario Base de Identidad (Perú), Contacto Verificado, EECC y Firma Gráfica"
domain: usuarios
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-USR-003 -- Especificación Funcional: Formulario Base de Identidad (Perú), Contacto Verificado, EECC y Firma Gráfica

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Analistas QA.  
> **Dominio de Negocio:** `usuarios` (Administración de Datos Generales e Identidad)  
> **Módulo:** Registro y Gestión de Usuarios / Datos Generales (`HL-134`)  
> **Estado:** Listo para Refinamiento y Planificación de Sprint (DoR Cumplido)  
> **Última Actualización:** 2026-09-17  

---

## Índice del Documento

- [1. Declaración de la Historia](#1-declaración-de-la-historia)
- [2. Descripción del Requerimiento](#2-descripción-del-requerimiento)
  - [2.1 Detalle de la necesidad de negocio](#21-detalle-de-la-necesidad-de-negocio)
  - [2.2 Solución funcional y matriz de controles de pantalla](#22-solución-funcional-y-matriz-de-controles-de-pantalla)
  - [2.3 Delimitación estricta de alcance](#23-delimitación-estricta-de-alcance)
- [3. Matriz de Reglas de Negocio y Validaciones](#3-matriz-de-reglas-de-negocio-y-validaciones)
- [4. Flujo Operativo y Proceso End-to-End](#4-flujo-operativo-y-proceso-end-to-end)
- [5. Prototipos y Estados Visuales (To-Be)](#5-prototipos-y-estados-visuales-to-be)
- [6. Posibles Escenarios Operativos](#6-posibles-escenarios-operativos)
- [7. Criterios de Aceptación (Gherkin BDD para QA)](#7-criterios-de-aceptación-gherkin-bdd-para-qa)
- [8. Evidencias Visuales y Referencias As-Is](#8-evidencias-visuales-y-referencias-as-is)
- [9. Dependencias Funcionales](#9-dependencias-funcionales)
- [10. Quality Gates y Criterios de Listo (DoR / DoD Funcional)](#10-quality-gates-y-criterios-de-listo-dor--dod-funcional)

---

## 1. Declaración de la Historia

**Como** Administrador de Seguridad / Gestor Integratel  
**Quiero** Registrar y modificar los datos civiles de filiación e identidad de usuarios conforme a la normativa peruana, verificar su correo corporativo mediante código OTP, asociarlos a su única Empresa Colaboradora empleadora y custodiar su archivo de firma gráfica digitalizada en repositorio seguro  
**Para** Garantizar la autenticidad civil de las cuentas, mantener la imputación unívoca de responsabilidades contractuales con las contratas y habilitar el estampado automático de rúbricas en las Actas de Certificación de obra.

---

## 2. Descripción del Requerimiento

### 2.1 Detalle de la necesidad de negocio
Toda persona natural que interviene en el ciclo de vida de obras de infraestructura de telecomunicaciones debe contar con una ficha de identidad auditada y vinculada formalmente a la empresa para la cual presta servicios.

Para garantizar la rigurosidad y validez legal:
1. El sistema exige la captura de documentos peruanos o de extranjería (DNI de 8 dígitos, Carnet de Extranjería o Pasaporte), verificando en tiempo real que no existan cuentas duplicadas con el mismo número de identidad.
2. Cada colaborador debe pertenecer **a una única Empresa Colaboradora (EECC)** o a Telefónica del Perú (TDP), garantizando que sus actuaciones contractuales, visados de obra y firmas se imputen exclusivamente a su empleador legal.
3. Se requiere registrar un correo electrónico institucional o corporativo válido, el cual entra en estado preliminar de verificación mediante el despacho de un código OTP temporal.
4. Se habilita un componente uploader para almacenar la rúbrica manuscrita digitalizada del colaborador (PNG con transparencia o JPG, máx. 2 MB) con previsualización interactiva en pantalla, la cual será utilizada automáticamente en los flujos de certificación de obra.

---

### 2.2 Solución funcional y matriz de controles de pantalla

#### Pestaña / Formulario: "DATOS GENERALES DEL USUARIO"
| Control / Campo en Pantalla | Tipo de Control UI | ¿Obligatorio? | Comportamiento y Validaciones |
| :--- | :--- | :---: | :--- |
| **Tipo de Documento** | Dropdown Select | **Sí** | Opciones: `DNI` (Perú), `Carnet de Extranjería`, `Pasaporte`. Por defecto: `DNI`. Ajusta la máscara y longitud del número. |
| **Número de Documento** | Input numérico / texto | **Sí** | DNI: 8 dígitos exactos (`^[0-9]{8}$`). Carnet: 9-12 alfanuméricos. Pasaporte: 6-12 alfanuméricos. Validación de unicidad inmediata. |
| **Nombres** | Input texto | **Sí** | Nombres del colaborador (soporta simples y compuestos con tildes y eñes, máx. 100 caracteres). |
| **Apellido Paterno** | Input texto | **Sí** | Primer apellido del usuario (máx. 50 caracteres). |
| **Apellido Materno** | Input texto | **Sí** | Segundo apellido del usuario (máx. 50 caracteres). |
| **Número de Celular** | Input con máscara | No | Formato Perú: 9 dígitos comenzando en 9 (`^9[0-9]{8}$`). Bloques visuales `9XX XXX XXX`. |
| **Correo Electrónico** | Input email | **Sí** | Formato RFC 5322. Despacha token OTP de 6 dígitos con validez de 15 minutos para verificación. |
| **Empresa Colaboradora (EECC)** | Dropdown Select | **Sí** | Selector unitario estricto (`RN-USR-006`). Despliega empresas colaboradoras activas (ej: `Cobra`, `Comfica`, `Telefónica`). |
| **Firma Digital Gráfica** | Uploader con preview | No | Formato PNG (fondo transparente) o JPG. Tamaño máx: **2 MB**. Botón para previsualizar, reemplazar o eliminar rúbrica. |
| **Botón Guardar Datos** | Botón Primario (Submit) | **Sí** | Habilitado al completar los campos obligatorios. Persiste los datos y notifica éxito con `MSG-SUC-003`. |

---

### 2.3 Delimitación estricta de alcance

> 🚫 **FUERA DE ALCANCE PARA ESTA HISTORIA:**  
> - La parametrización de permisos y jefaturas de Fija pertenece a `HU-USR-004`.
> - La asignación de perfiles de Más Despliegue pertenece a `HU-USR-005`.
> - El reseteo de claves se gestiona en `HU-USR-002`.

---

## 3. Matriz de Reglas de Negocio y Validaciones

| Código Regla | Nombre de la Regla | Tipo / Severidad | Comportamiento Funcional | Mensaje Asociado |
| :--- | :--- | :---: | :--- | :--- |
| **`RN-GLO-002`** | **Autenticación y Rol Activo** | **Bloqueante** | Solo administradores con rol `ROLE_ADMIN_SEGURIDAD` o `ROLE_GESTOR_INTEGRATEL` acceden al formulario. | `MSG-ERR-001` |
| **`RN-USR-001`** | **Validación de Identidad Nacional** | **Bloqueante** | DNI exacto de 8 dígitos, Carnet 9-12 caracteres. Validación obligatoria de número único no duplicado en el sistema. | `MSG-ERR-005` / `MSG-ERR-006` |
| **`RN-USR-004`** | **Verificación de Correo Electrónico** | **Funcional** | Formato válido RFC 5322 y flujo de token OTP de 6 dígitos con validez de 15 minutos. | `MSG-ERR-008` |
| **`RN-USR-005`** | **Especificaciones de Firma Gráfica** | **Validación** | Formato rasterizado PNG/JPG, peso máx. 2 MB. Almacenamiento seguro en nube con visualización previa. | `MSG-ERR-007` |
| **`RN-USR-006`** | **Unicidad de Contrata (EECC)** | **Bloqueante** | Restricción estricta de pertenencia a una sola Empresa Colaboradora empleadora. | N/A (UI Dropdown unitario) |

### Catálogo Oficial de Mensajes
* **`MSG-SUC-003`:** *"Los datos generales del usuario {username} han sido guardados correctamente."* (Toast verde).
* **`MSG-ERR-005`:** *"El número de DNI ingresado no es válido. Debe contener exactamente 8 dígitos numéricos."* (Error inline).
* **`MSG-ERR-006`:** *"Ya existe un usuario activo registrado con el documento de identidad {numero_documento}."* (Alerta bloqueo).
* **`MSG-ERR-007`:** *"La imagen de la firma supera el tamaño máximo permitido de 2 MB o no corresponde a un formato PNG/JPG válido."* (Toast error).
* **`MSG-ERR-008`:** *"El formato del correo electrónico es inválido."* (Error inline).

---

## 4. Flujo Operativo y Proceso End-to-End

```mermaid
flowchart TD
    A(["🟢 Inicio: Administrador pulsa 'Nuevo Usuario' o 'Editar'"]) --> B["Abre formulario de Datos Generales"]
    B --> C["Selecciona Tipo de Documento e ingresa Número"]
    C --> D{"¿Documento válido y único?"}
    D -- "No" --> E["Muestra MSG-ERR-005 o MSG-ERR-006 y detiene proceso"]
    E --> C
    D -- "Sí" --> F["Ingresa Nombres, Apellidos, Celular y Correo"]
    F --> G{"¿Correo cumple RFC 5322?"}
    G -- "No" --> H["Muestra MSG-ERR-008"]
    H --> F
    G -- "Sí" --> I["Selecciona Empresa Colaboradora unitaria"]
    I --> J{"¿Desea adjuntar firma gráfica?"}
    J -- "Sí" --> K["Carga imagen PNG o JPG"]
    K --> L{"¿Archivo cumple formato y máx 2MB?"}
    L -- "No" --> M["Muestra alerta MSG-ERR-007"]
    M --> K
    L -- "Sí" --> N["Muestra previsualización de la firma en pantalla"]
    N --> O["Presiona 'Guardar Datos'"]
    J -- "No" --> O
    O --> P["Persiste datos del usuario y genera username corporativo"]
    P --> Q["Emite mensaje de éxito MSG-SUC-003"]
    Q --> R(["🔴 Fin: Datos de identidad registrados"])
```

---

## 5. Prototipos y Estados Visuales (To-Be)

* **Estructura Formulario Tabulado:** Cabecera con pestañas operativas: `[1. Datos Generales (Activa)]` | `[2. Perfil Fija]` | `[3. Perfil Más Despliegue]`.
* **Componente Uploader de Firma:** Caja delimitada con borde punteado que soporta Drag & Drop o selección manual de imagen. Si se carga archivo, renderiza una tarjeta con la imagen, dimensiones, peso en KB y botón rojo *"Eliminar Firma"*.
* **Feedback Reactivo de DNI:** Icono de check verde instantáneo al digitar 8 dígitos únicos, o spinner de verificación contra la base de usuarios.

---

## 6. Posibles Escenarios Operativos

1. **Alta de Nuevo Supervisor de Contrata:** El administrador ingresa DNI de 8 dígitos, selecciona `"COBRA PERÚ S.A."`, adjunta la firma escaneada con fondo transparente y guarda. El sistema autogenera el username corporativo (ej: `msalas_cobra`).
2. **Actualización de Rúbrica Digital:** Un jefe de área cambia su rúbrica; el gestor abre su ficha en modo edición, reemplaza la imagen anterior por la nueva y guarda. Las actas futuras utilizarán la nueva rúbrica sin alterar las pasadas.

---

## 7. Criterios de Aceptación (Gherkin BDD para QA)

```gherkin
# language: es
@dominio_usuarios @administracion_usuarios @HU-USR-003
Característica: Formulario Base de Identidad, Datos de Contacto, EECC y Firma Gráfica

  @smoke @happy_path
  Escenario: Registro exitoso de usuario con firma manuscrita válida
    Dado que el administrador accede al formulario de alta de usuario
    Cuando ingresa el DNI "72145896", nombres "Marco Antonio", apellido paterno "Salas" y materno "Vargas"
    And selecciona la EECC "COBRA PERÚ S.A." y registra el correo "msalas@cobra.com.pe"
    And adjunta el archivo de firma manuscrita "firma_msalas.png" de 450 KB
    And presiona el botón "Guardar Datos"
    Then el sistema valida la unicidad del DNI y persiste la información
    And almacena la firma en el repositorio seguro
    And emite la notificación de éxito "MSG-SUC-003"

  @negative @validation
  Escenario: Bloqueo de registro por DNI duplicado
    Dado que existe un usuario activo con DNI "45879632"
    When el administrador ingresa "45879632" en el campo número de documento
    Then el sistema detecta la duplicidad en tiempo real
    And presenta la alerta de error "MSG-ERR-006"
    And el botón "Guardar Datos" permanece deshabilitado

  @negative @validation
  Escenario: Rechazo de imagen de firma que supera 2 MB
    Dado el formulario de alta de usuario abierto
    When intenta adjuntar un archivo "firma_pesada.png" de 3.5 MB
    Then el sistema detiene la carga
    And muestra el mensaje de error "MSG-ERR-007"
```

---

## 8. Evidencias Visuales y Referencias As-Is

* **Referencia Legacy:** Formulario documentado en `assets/formulario_datos_generales_usuario.png`.
* **Mejoras Incorporadas:** Previsualización inmediata de firma gráfica, validación reactiva de duplicidad de DNI y máscara telefónica automática para celulares del Perú.

---

## 9. Dependencias Funcionales

* **Prerrequisito:** `HU-USR-001` (Bandeja DataTable de Usuarios).
* **Historias Subsiguientes:** `HU-USR-004` (Parametrización Fija), `HU-USR-005` (Parametrización Móvil).

---

## 10. Quality Gates (DoR / DoD Funcional)

* **DoR:** Reglas `RN-USR-001`, `RN-USR-004`, `RN-USR-005`, `RN-USR-006` en SSOT, flujo Mermaid y BDD estructurados.
* **DoD:** Formulario Angular 17+ validado, carga y preview de imagen funcional, pruebas de aceptación aprobadas por QA.
