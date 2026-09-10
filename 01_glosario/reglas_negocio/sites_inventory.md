# Reglas de Negocio: Sites Inventory (RN-SIT)

> Reglas específicas del dominio SitesInventory / Sites Inventory

---

### `RN-SIT-001`: Validación de generación de código único
* **Descripción:** El `Código Único` del sitio se genera automaticamente en base a un prefijo de dos letras que indica el departamento donde se encuentra ubicado el sitio (ex: LI(LIMA), TU(TUMBES), LL(LA LIIBERTAD), MD(MADRE DE DIOS), etc) y seguido de numero correlativo consecutivo sin espacio (ej: `LI00001`).  El codigo no se genera si no se envia como parametro de entrada el departamento o este no exista en el catalogo maestro de departamentos, en ese caso devuelve el mensaje `MSG-SIT-ERR-001`.
* **Tipo:** Validacion backend.

### `RN-SIT-002`: Situacion de un código único
* **Descripción:** Un codigo unico tiene el campo `Estado Global` que puede ser `Activo` o `Inactivo` y tambien el campo `Operatividad Global` que puede ser `Operativo` o `Inoperativo`. Un código único puede estar `Activo` e `Inoperativo` lo que indica que la instalación física existe o existen equipos presentes, pero el servicio no está activo en ese momento.  Un código único puede estar  `Activo` e `Operativo` lo que indica que la instalación física existe y el servicio está operativo en ese momento.  Un código único puede estar  `Inactivo` e `Inoperativo` lo que indica que la instalación física no existe y el servicio no está activo en ese momento es decir que se a retirado el sitio por completo. 
* **Tipo:** Validación.

### `RN-SIT-003`: Sustento Técnico Obligatorio para Reubicación
* **Descripción:** Al solicitar la baja bajo la casuística de reubicación, la carga del archivo de sustento técnico es estrictamente obligatoria. Si no carga el archivo devolvera el mensaje `MSG-ERR-012`.
  * Formatos permitidos: `.pdf, .doc, .docx, .xls, .xlsx`.
  * Tamaño máximo: **10 MB** (10,485,760 bytes).
* **Tipo:** Validación obligatoria de formulario y backend.

### `RN-SIT-004`: Inoperatividad Automática por Reubicación
* **Descripción:** Al activar la casilla o switch de "Reubicación", la *Operatividad Global* del sitio pasa automáticamente a `INOPERATIVO` en la solicitud y en el registro resultante.
* **Tipo:** Regla de transición de estado automática.

### `RN-SIT-005`: Permisos de Acceso, Segregación y Confidencialidad del Inventario por Empresa
* **Descripción:** El usuario debe contar con un rol activo con permisos de lectura sobre el inventario de sitios (`Sites Inventory`). Asimismo, el acceso a la información de los sitios está delimitado por la pertenencia del usuario: los gestores de Integratel con atribuciones globales pueden consultar la totalidad del inventario, mientras que las empresas colaboradoras, contratistas y proveedores externos únicamente pueden visualizar la información de aquellos sitios cuya empresa esté asociada al campo de propietario de infraestructura.
* **Tipo:** Seguridad y Autorización RBAC / Bloqueante.

### `RN-SIT-006`: Identificación Unívoca de Nombre de Estación
* **Descripción:** Todo sitio registrado en el inventario debe estar asociada a un Código Único y nombre de estación irrepetible bajo la nomenclatura corporativa oficial.

### `RN-SIT-007`: Independencia entre Estado Administrativo y Operatividad
* **Descripción:** La condición administrativa del sitio (`Estado Global`) es independiente de su disponibilidad técnica (`Operatividad Global`). Un sitio formalmente constituido o activo administrativamente puede encontrarse en condición inoperativa debido a mantenimiento, desmontaje en curso, siniestro o suspensión de operaciones.

### `RN-SIT-008`: Hitos Operativos de Puesta en Servicio y Tráfico
* **Descripción:** Un sitio en etapas previas (búsqueda, saneamiento o construcción) puede existir en el inventario antes de entrar en servicio o cursar tráfico. El inventario reconoce válidamente sitios que aún no cuentan con fecha de tráfico o fecha de puesta en servicio (P.E.S.).

### `RN-SIT-009`: Validación de Existencia de Código Único en Consulta
* **Descripción:** Si el parámetro de ruta en la URL (ej: `/uniquecodes/{codigo_unico}`) no existe en la base de datos de Sites Inventory o no se encuentra disponible, el sistema debe impedir la carga de la ficha de detalle, retornar un mensaje de error controlado `MSG-SIT-ERR-004` ("Sitio no encontrado") y proveer navegación de retorno hacia la grilla general de Códigos Únicos.
* **Tipo:** Validación backend / Excepción controlada de consulta.

### `RN-SIT-010`: Navegación Reactiva y Persistencia de Contexto por Pestañas
* **Descripción:** El cambio entre pestañas (Información Básica, Torre, Propietario / Infraestructura, Actividades) debe realizarse de forma reactiva y asíncrona sin recargar la página completa (SPA/Microfrontend). El contexto del sitio consultado (código único y atributos maestros cargados en memoria) debe persistir durante la navegación activa del usuario.
* **Tipo:** Comportamiento funcional frontend / Persistencia de estado en sesión.

### `RN-SIT-011`: Auditoría de Acceso y Consulta de Ficha Técnica
* **Descripción:** Todo acceso y visualización de la ficha técnica de un sitio debe quedar registrado en los logs de auditoría interna de la plataforma, capturando identificador de usuario, timestamp, dirección IP, código único consultado y secciones visitadas para fines de trazabilidad operativa y seguridad.
* **Tipo:** Auditoría y trazabilidad / Seguridad.


