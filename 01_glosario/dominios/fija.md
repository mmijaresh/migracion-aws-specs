# Dominio de Negocio: Fija (Red Fija / Plan Obra 2.0)

> **Prefijo Oficial de Reglas:** `RN-FIJ-XXX`  
> **Prefijo Oficial de Mensajes:** `MSG-FIJ-XXX`  
> **Flujos Oficiales de Referencia:** `02_contexto/flujos/fija/`  
> **Catálogo de Reglas Formales:** [`01_glosario/reglas_negocio/fija.md`](../reglas_negocio/fija.md)

---

## 1. Alcance y Contexto del Dominio Fija

El dominio **Fija** administra la planificación, ingeniería, despliegue, mantenimiento, liquidación y certificación de la infraestructura física de telecomunicaciones de red fija, cubriendo los 10 subprocesos del negocio:
1. **Planta Externa (`FLUJO-FIJ-PEXT`):** Red de transporte, postes, ductos y tendido aéreo/subterráneo con diseño y licencias.
2. **Planta Interna (`FLUJO-FIJ-PIN`):** Centrales telefónicas, salas de datos, MDFs y racks.
3. **Rutas (`FLUJO-FIJ-RUTAS`):** Mantenimiento de troncales ópticas con cálculo automático de MO (23109-6) y 12 materiales.
4. **Sisegos (`FLUJO-FIJ-SISEGOS`):** Enlaces corporativos y circuitos B2B integrados con Web SMART y SIROPE.
5. **Emergencias (`FLUJO-FIJ-EMERGENCIAS`):** Reparación inmediata con Vale de Reserva y regularización de OC ex-post.
6. **Mayorista (`FLUJO-FIJ-MAYORISTA`):** Compartición de fibra con imputación obligatoria de PEP/Combinatoria y Grafo.
7. **Cableado de Edificios (`FLUJO-FIJ-EDIFICIOS`):** Verticalización en edificios y condominios con partidas 10001-3 / DC.
8. **Monetización (`FLUJO-FIJ-MONETIZACION`):** Adecuación y monetización de activos de infraestructura fija.
9. **OC Grupal (`FLUJO-FIJ-OC-GRUPAL`):** Agrupación transaccional con doble máquina de estados (Madre consolidada e Hijas de ejecución).
10. **Obra Pública (`FLUJO-FIJ-OBRA-PUBLICA`):** Desacoplamiento presupuestal (Madre financia diseño, Hijos ejecutan obra en tramos).

---

## 2. Glosario de Términos Operativos y Sistemas

### 2.1 Sistemas Integrados y Protocolos
* **`Web SMART`:** Plataforma corporativa externa para el ingreso, cotización y seguimiento de solicitudes de clientes B2B. Interopera con HubLean mediante tramas de datos JSON en el flujo de Sisegos.
* **`SIROPE (Sistema de Redes Ópticas y Planta Externa)`:** Plataforma de inventario y topología de red óptica donde se audita el enlace antes de liquidar: **Estado 3** (enlace físico tendido y empalmado) y **Estado 4** (potencia óptica y reflectometría conforme).
* **`Site Inventory`:** Catálogo centralizado de ubicaciones geográficas, MDFs y centrales telefónicas.
* **`SAP ERP (Módulos MM / FI / PM)`:** Sistema de gestión empresarial donde se atienden las Órdenes de Compra, adendas de edición, Vales de Reserva y códigos de certificación contable.

### 2.2 Conceptos Transaccionales y Estructuras Jerárquicas
* **`Itemplan`:** Código único correlativo asignado a toda obra de red fija (ej: `26-3510900001`).
* **`Itemplan Grupal (Madre)`:** Contenedor económico que agrupa múltiples obras individuales para tramitar una única Cesta y OC en SAP.
* **`Itemplan Individual (Hija)`:** Registro hijo vinculado a la OC Grupal que mantiene ejecución física y liquidación técnica propia.
* **`Itemplan Madre / Hijo (Obra Pública)`:** Estructura donde la Madre tramita exclusivamente el expediente de diseño de alta ingeniería (`11000-0`, `11001-9`, `11002-7`) y los Hijos ejecutan las obras físicas por tramos de interferencia vial.
* **`PEP / Combinatoria y Grafo`:** Elementos de la estructura de control de proyectos en SAP necesarios para imputar costos en obras de tipo Mayorista.
* **`VR (Vale de Reserva)`:** Mecanismo formal de reserva y retiro de materiales de los almacenes centrales para su uso en campo.
* **`Código CL (Carta de Liquidación)`:** Identificador correlativo emitido al validar la cotización en Sisegos, necesario para la facturación a clientes corporativos.
* **`Baremo`:** Catálogo maestro de precios unitarios contractuales acordados entre TDP y las Empresas Colaboradoras (EECC).
* **`Acta de Certificación Consolidada`:** Documento digital formal que contiene las 4 firmas jerárquicas requeridas para autorizar el pago a la contratista.

---

## 3. Catálogo Oficial de Mensajes del Sistema (`MSG-FIJ`)

| Código | Tipo | Texto Oficial del Mensaje | Regla Asociada | Contexto de Aplicación |
| :--- | :---: | :--- | :---: | :--- |
| `MSG-FIJ-001` | Error | `El Ítem Plan no existe o no se encuentra en el estado requerido para ejecutar esta acción.` | `RN-FIJ-001` | Transiciones de estado |
| `MSG-FIJ-002` | Error | `La cotización no ha sido aprobada por el gestor de Integratel; no se puede generar la solicitud de OC.` | `RN-FIJ-002` | Validación de cotización |
| `MSG-FIJ-003` | Info | `Se ha generado una Solicitud de EDICIÓN OC por diferencia entre el monto liquidado y el monto de la OC inicial.` | `RN-FIJ-003` | Liquidación vs Cotización |
| `MSG-FIJ-010` | Error | `Para Planta Externa es obligatorio contar con Diseño Aprobado, Licencias y Vale de Reserva antes de ejecutar obra.` | `RN-FIJ-010` | Hitos PEXT |
| `MSG-FIJ-012` | Info | `Se calculó automáticamente la partida MO 23109-6 y el paquete de 12 materiales según la Cantidad de Rutas ingresada.` | `RN-FIJ-012` | Alta de Rutas |
| `MSG-FIJ-013` | Error | `No se puede liquidar el Sisego; se requiere la validación conforme de los Estados 3 y 4 en SIROPE y Código CL.` | `RN-FIJ-013` | Liquidación Sisegos |
| `MSG-FIJ-014` | Alerta | `Obra de Emergencia iniciada con VR Express. Se generará la solicitud de Creación de OC en fase de regularización.` | `RN-FIJ-014` | Declaración de Emergencia |
| `MSG-FIJ-015` | Error | `Debe ingresar el código PEP / Combinatoria y el Grafo de imputación contable para validar la cotización Mayorista.` | `RN-FIJ-015` | Cotización Mayorista |
| `MSG-FIJ-016` | Error | `Debe adjuntar el formato masivo CV y parametrizar la PO de diseño con partidas 10001-3 / DC.` | `RN-FIJ-016` | Cableado de Edificios |
| `MSG-FIJ-017` | Alerta | `La OC Grupal Madre no puede certificarse hasta que el 100% de las obras hijas asociadas estén validadas.` | `RN-FIJ-017` | Cierre OC Grupal |
| `MSG-FIJ-018` | Info | `El Itemplan Madre financia el expediente de diseño; las obras físicas se ejecutarán en los Itemplans Hijos por tramo.` | `RN-FIJ-018` | Obra Pública |
| `MSG-FIJ-019` | Error | `Liquidación incompleta: debe conciliar POs, evidencias As-Built, Vales de Reserva y montos antes de terminar la obra.` | `RN-FIJ-019` | Puntos de control liquidación |
| `MSG-FIJ-020` | Error | `Secuencia de firmas inválida. Se requiere la firma previa del firmante de nivel anterior.` | `RN-FIJ-020` | Bandeja de Firmas Digitales |
