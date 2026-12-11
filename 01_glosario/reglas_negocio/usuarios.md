# Catálogo Central: Reglas de Negocio del Dominio Usuarios (RN-USR)

> Archivo centralizado con reglas de negocio del dominio de Identidad, Usuarios, Seguridad RBAC y Parametrización de Permisos.

---

### `RN-USR-001`: Validación de Documentos de Identidad Nacional (Perú)
* **Descripción:** El registro y actualización de usuarios debe validar estrictamente el número de documento de identidad según el tipo seleccionado:
  * `DNI`: Exactamente 8 dígitos numéricos (regex: `^[0-9]{8}$`).
  * `CARNET DE EXTRANJERÍA`: Entre 9 y 12 caracteres alfanuméricos (regex: `^[a-zA-Z0-9]{9,12}$`).
  * `PASAPORTE`: Entre 6 y 12 caracteres alfanuméricos (regex: `^[a-zA-Z0-9]{6,12}$`).
  No se permiten espacios ni caracteres especiales. El número de documento debe ser único en el sistema para usuarios activos.
* **Tipo / Severidad:** Integridad de Identidad / Bloqueante.

### `RN-USR-002`: Complejidad de Contraseñas y Notificación Asíncrona (CoE Seguridad)
* **Descripción:** Toda contraseña definida o reseteada debe cumplir con la política de seguridad corporativa:
  * Longitud mínima de 8 caracteres y máxima de 64 caracteres.
  * Al menos 1 letra mayúscula (`A-Z`).
  * Al menos 1 letra minúscula (`a-z`).
  * Al menos 1 dígito numérico (`0-9`).
  * Al menos 1 carácter especial del conjunto (`@$!%*?&#._-`).
  * Hashing obligatorio mediante algoritmo seguro (BCrypt con factor de costo $\ge 12$ o Argon2id).
  * Notificación asíncrona inmediata mediante correo electrónico al usuario informando la actualización de clave, con fecha, hora (UTC/PET) y dirección IP de origen de la solicitud.
* **Tipo / Severidad:** Seguridad / Cumplimiento CoE Obligatorio.

### `RN-USR-003`: Credencial Temporal "Establecer como DNI" y Forzado de Cambio
* **Descripción:** La funcionalidad de reseteo rápido "Establecer como DNI" asigna temporalmente el número de documento del usuario como contraseña de acceso. Al ejecutar esta acción:
  * El sistema marca automáticamente la bandera `mustChangePassword = true` en el registro del usuario.
  * En el siguiente inicio de sesión, el sistema intercepta el flujo de autenticación y obliga al usuario a definir una nueva contraseña que cumpla con `RN-USR-002` antes de conceder acceso a cualquier módulo o funcionalidad.
* **Tipo / Severidad:** Seguridad / Transición Obligatoria.

### `RN-USR-004`: Verificación Obligatoria de Casilla de Correo Electrónico
* **Descripción:** La dirección de correo electrónico institucional o corporativo es obligatoria y debe cumplir con el estándar RFC 5322. Al registrar un nuevo usuario o modificar su correo:
  * El sistema envía un código de verificación / token OTP temporal de 6 dígitos numéricos con validez de 15 minutos.
  * El estado de verificación del correo se mantiene como `PENDIENTE_VERIFICACION` hasta que el usuario confirme el token.
* **Tipo / Severidad:** Integridad de Contacto / Funcional.

### `RN-USR-005`: Especificaciones y Repositorio de Firma Gráfica Digital
* **Descripción:** La firma gráfica cargada para el usuario debe cumplir estrictamente con los siguientes requisitos técnicos:
  * Formatos permitidos: PNG con transparencia de fondo recomendada (`.png`) o JPG (`.jpg`, `.jpeg`).
  * Tamaño máximo de archivo: **2 MB** (2,097,152 bytes).
  * Resolución recomendada mínima: $300 \times 150$ píxeles.
  * Almacenamiento seguro en bucket S3 privado con cifrado en reposo (SSE-S3 / SSE-KMS).
  * Uso funcional: Estampado gráfico digital en las Actas de Certificación de obra de Fija y Más Despliegue según el nivel jerárquico asignado.
* **Tipo / Severidad:** Almacenamiento y Certificación / Calidad Técnica.

### `RN-USR-006`: Regla de Integridad de Pertenencia Única a Empresa Colaboradora (EECC)
* **Descripción:** Todo usuario registrado en el sistema solo puede estar asociado a **una única Empresa Colaboradora (EECC)** o a Telefónica del Perú (TDP interno). Un usuario puede contar con múltiples roles, permisos por dominio (Fija, Más Despliegue) y subproyectos asignados, pero la entidad contratista empleadora es estrictamente unitaria e indivisible.
* **Tipo / Severidad:** Integridad Organizacional / Bloqueante.

### `RN-USR-007`: Matriz de Validación Presupuestal Escalonada Fija
* **Descripción:** El control y aprobación presupuestal para obras del dominio Fija se configura mediante una matriz multidimensional por usuario compuesta por la tupla:
  $$\langle \text{Proyecto}, \text{Jefatura Territorial}, \text{Nivel de Validación} \rangle$$
  Donde:
  * `Proyecto`: Catálogo de proyectos activos de Fija.
  * `Jefatura Territorial`: Una o varias de las 17 jefaturas a nivel nacional.
  * `Nivel de Validación`: Valor cerrado entre `Ninguno`, `Nivel 1` (revisión y validación inicial de presupuesto) y `Nivel 2` (aprobación final / dictamen de autorización de gasto).
* **Tipo / Severidad:** Control Financiero / Gobernanza Presupuestal.

### `RN-USR-008`: Parametrización y Roles de Firma Digital (Fija y Más Despliegue)
* **Descripción:** La capacidad de un usuario para firmar digitalmente actas de certificación se rige por la asignación explícita de:
  * **Rol de Firma Institucional:**
    * `Rol 1`: Gerente TDP
    * `Rol 2`: Jefe TDP
    * `Rol 3`: Jefe EECC
    * `Rol 4`: Supervisor Integratel
  * **Catálogo de Obras Asignadas:**
    * Para Fija: Selección múltiple de subproyectos autorizados para firma.
    * Para Más Despliegue: Selección múltiple de proyectos (Móvil, Transporte FO, Adecuaciones) y subproyectos específicos.
  * Toda firma ejecutada por un usuario con rol de EECC queda circunscrita obligatoriamente a las obras de su única empresa colaboradora asignada (`RN-USR-006`).
* **Tipo / Severidad:** Gobernanza de Aprobaciones / Bloqueante.
