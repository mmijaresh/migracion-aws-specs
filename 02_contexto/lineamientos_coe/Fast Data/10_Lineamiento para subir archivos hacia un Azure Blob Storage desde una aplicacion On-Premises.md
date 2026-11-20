---
title: "Lineamiento para subir archivos hacia un Azure Blob Storage desde una aplicacion On-Premises"
module: "Fast Data"
source_html: "10.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Fast Data?](https://backstage.genesiswebapps.net/docs/default/component/fast-data/overview/what-is-fastdata/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/fast-data/overview/roadmap/)

---

# Lineamiento para subir archivos hacia un Azure Blob Storage desde una aplicacion On-Premises

**Lineamiento para subir archivos hacia un Azure Blob Storage desde una aplicación On-Premises**

**🔍 Descripción**

Este lineamiento describe el proceso para poder subir archivos desde una aplicación on-premises hacia un blob storage en Azure.

1. **REQUISITOS DE CONECTIVIDAD**

🧱 **Componentes Clave**

1. 

VPN (Site-to-Site o Point-to-Site).

2. 

Azure Virtual Network (VNet) con subred dedicada para los private endpoints.

3. 

Private Endpoint para Blob Storage.

4. 

Azure Blob Storage (Privado).

🛠️ **Solicitudes de Implementación requeridas**

1. Segmento de red en caso el Proyecto no tenga asignado alguno. Responsable: Area de Operaciones/Networking
2. Establecimiento de peering connection o emparejamiento de subredes entre virtual networks (del Proyecto y de la VPN). Responsable: Area de Ingeniería.
3. Reglas de firewall (segmento de red origen hacia destino IP y Puerto). Responsable: Gerencia de Seguridad/Seguridad Perimetral
4. Enrutamiento de red virtual origen a subnet o red LAN origen hacia la red destino (Cloud). Responsable: Area de Operaciones/Networking
5. Permisos en el firewall del servidor de Daas para obtener comunicacion con el dominio [https://login.microsoftonline.com/](https://urldefense.com/v3/__https:/login.microsoftonline.com/__;!!EJ3n55FBLexp1rhr!7v-e64YdMw1PtAqB3wVXgK2OOUXnBinKsJTgI0DtKYGE4GqkGjW2utTaelS4VWIZhcdKzrfLqEOHW4GcAeW2FAPk-yTkPxi0L29C0xkD-g$). Responsable: Gerencia de Seguridad/Seguridad Perimetral
6. Validaciones. Responsable: Area de Ingenieria

💡 **Notas**

Es el Líder Técnico quien deberá realizar las solicitudes especificadas a los responsables de cada área. Una vez completado los requisitos de conectividad, el entregable por los responsables deberá ser la dirección IP privada del blob storage con el nombre para realizar las respectivas pruebas. Cabe señalar que el punto 5 ya se encuentra habilitado permamentemente pero en caso se tuviera problemas de conectividad validarlo nuevamente.

1. **AUTENTICACION POR SERVICE PRINCIPAL**

**🔑 Prerrequisitos**

1. Tener un **Azure Blob Storage** creado.
2. Crear un **Service Principal (Aplicación de Azure AD)** en el directorio deseado.

**📂 Creación del Service Principal**

**✅ 1. Crear el Service Principal (App Registration)**

1. Ir al portal de Azure: [portal.azure.com](https://portal.azure.com/).
2. Dirigirse a **Azure Active Directory** > **Registros de aplicaciones (App registrations)** > **Nuevo registro (New registration)**.
3. La nomenclatura a considerar sería la siguiente ->  **SP-{aplicación}-to-blobstorage-{entorno}**. Ejemplo: **SP-daas-to-blobstorage-dev**.
4. Dejar el tipo de cuenta como **Cuentas en este directorio organizacional solamente (Single tenant)** si no se necesita acceso fuera del tenant.
5. Dar click en **Registrar**.

**✅ 2. Obtener credenciales del Service Principal**

1. Ir a la aplicación recién creada y navega a **Certificados y secretos (Certificates & secrets)**.
2. Hacer clic en **Nuevo secreto de cliente (New client secret)**.
3. Asignar una descripción y una duración. Luego, dar clic en **Agregar**.
4. **Copiar el valor del secreto** inmediatamente, ya que no se podrá ver nuevamente.

**✅ 3. Asignar permisos al Blob Storage con el rol Storage Blob Data Contributor**

1. Ir al recurso de tu **Blob Storage** en el portal de Azure.
2. Elegir un contenedor específico para el permiso.
3. Dirigirse a **Control de acceso (IAM)** > **Agregar asignación de roles (Add role assignment)**.
4. 

Elegir el rol:

- Storage Blob Data Contributor.

5. 

Hacer clic en **Siguiente** y luego en **Seleccionar miembros (Select members)**.

6. Buscar el nombre del **Service Principal** (el nombre según la nomenclatura especificada) y seleccionar.
7. En la pestaña **Condiciones**, hacer clic en **Agregar condición**.
8. Hacer clic en **Agregar acción** y luego seleccionar todas excepto Eliminar un blob. Finalmente, dar clic en Seleccionar.
9. 

Hacer clic en **Compilar expresión**, seleccionar lo siguiente:

- Origen de atributo: **Recurso**.

- Atributo: **Nombre del Contenedor**.

- Operador: **StringEquals**.

- Seleccionar opción: **Valor**.

- Valor: **Nombre del Blob**.

10. 

Clic en Guardar.

**📐 Arquitectura General**

(

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/guideline-blob-onpremise/Imagen1.jpg)

)

**📂 Proceso de renovación y actualización del Client Secret**

**✅ 1. Definición**

Procedimiento estándar para la renovación y actualización del Client Secret de un Service Principal en Azure, para asegurar la continuidad operativa y el cumplimiento de las políticas de seguridad.

**✅ 2. Alcance**

Este proceso aplica a todos los Service Principals de aplicaciones on-premise que desean autenticarse y autorizarse en un blob storage de Azure.

**✅ 3. Funciones y Responsabilidades**

1. Generar y renovar el Client Secret según las políticas de seguridad establecidas, teniendo como responsables:

- Desarrollo y Certificación: **Ingeniería**
- Producción: **Operaciones (Cloud)**

1. Hay que asegurar que los Client Secret expirados sean revocados y eliminados (duración del Service principal de un año).

**✅ 4. Procedimiento de Renovación**

**4.1 Generación del Nuevo Client Secret**

1. Iniciar sesión en **Azure Portal** o **Azure CLI**.
2. Identificar el Service Principal que requiere renovación.
3. Generar un nuevo Client Secret con una vigencia según las políticas internas:

```
```

```
```

| 1 | az ad sp credential reset --name "service-principal-name" --end-date "YYYY-MM-DD" |
| --- | --- |

**4.2 Comunicación y Distribución**

1. Notificar a los equipos responsables sobre la renovación.

- Desarrollo y Certificación: **Owner de la Aplicación (Project Leader)**. Ejemplo: Project Leader de DAAS para el caso de DAAS Streaming**.**
- Producción: **Operaciones (Cloud)**

1. Instrucciones para transferir el nuevo Client Secret.
    1. Envío al responsable por correo electrónico el archivo con el Client Secret comprimido con contraseña segura.
    2. Envío al responsable a través de la mensajería de Microsoft Teams la contraseña del archivo comprimido.

**4.3 Actualización en Aplicaciones**

1. Modificar la configuración de las aplicaciones o pipelines afectados para utilizar el nuevo Client Secret. La modificación se debe realizar en un solo archivo de configuración para todos los proyectos para un mejor tiempo de ejecución del cambio de secreto.
2. Desplegar y validar la actualización en entornos de prueba antes de producción.
3. Confirmar la correcta autenticación en todos los servicios dependientes.

**4.4 Revocación del Client Secret Anterior**

1. Hay que confirmar que todas las aplicaciones han sido actualizadas con el nuevo Client Secret.
2. Revocar y eliminar el Client Secret anterior:

```
```

```
```

| 1 | az ad sp credential delete --id "credential-id" --name "service-principal-name" |
| --- | --- |

1. **DEPURACIÓN DEL BLOB STORAGE**

**🔑** Para realizar un auto borrado de archivos en un Blob Storage de Azure, lo más sencillo y recomendado es usar Azure Lifecycle Management.

**📂 Pasos para la depuración de archivos**

1. Ir al Storage Account en Azure.
2. En el panel izquierdo, selecciona "Data Management" > "Lifecycle Management".
3. Haz clic en "Add a rule".
4. Configurar la regla de esta manera:
    - Scope: "Limit blobs with filters" (si se quiere limitar a un contenedor o prefijo).
    - Blob Type: Block blobs (generalmente).
    - Rule actions:
        - Delete blob si el blob tiene más de X días desde su última modificación.
        - Ingresar la cantidad de días establecidos según lo requiera el proyecto. Responsable: Líder Técnico.
5. Guardar la regla.
