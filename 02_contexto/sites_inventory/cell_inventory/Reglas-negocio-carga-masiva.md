# Reglas de negocio y validaciones de la carga masiva de inventario

## 1. Alcance funcional

La operación masiva está pensada para cargar, validar y ejecutar cambios en registros de celdas desde un archivo de importación. El flujo admite tres tipos de resultado principales:

- validación previa para detectar inconsistencias sin guardar cambios;
- ejecución real cuando los datos cumplen la regla del negocio;
- entrega de un resultado por fila con su estado, acción procesada y errores asociados.

La operación solo puede usarse con los permisos específicos del módulo: edición de celdas, eliminación de celdas y creación de frecuencias. Si el usuario no tiene el permiso requerido, la solicitud no se ejecuta.

## 2. Reglas generales de entrada

- El archivo de importación es obligatorio.
- Debe adjuntarse un archivo válido; si no se adjunta, el sistema rechaza la carga.
- El peso del archivo está limitado a un máximo cercano a 10 MB.
- La estructura del archivo debe incluir una primera fila de cabecera y luego registros de datos.
- La fila de cabecera se usa para ubicar cada dato requerido por la plantilla de importación.
- Cuando una fila contiene campos vacíos o inconsistentes, el sistema la marca como no procesada y la informa con errores específicos por campo.

## 3. Reglas de acceso y permisos

Los permisos embebidos en backend delimitan qué tipos de operación puede ejecutar un usuario:

- edición de celdas: habilita la creación, edición completa y edición por grupos;
- eliminación de celdas: habilita la baja masiva de registros;
- creación de frecuencias: habilita la carga masiva de frecuencias.

Si una acción no corresponde con el perfil del usuario, la solicitud queda sin procesamiento y no se realizan cambios sobre la base de datos.

## 4. Reglas para la identificación del registro

- El código único es obligatorio en toda operación de alta o edición.
- Debe existir en el catálogo o inventario del sistema.
- Si no existe, la fila se marca como inválida.
- Si el valor llega vacío, se considera un dato requerido faltante.

## 5. Reglas de integridad de la celda

La carga exige que los campos básicos de la celda estén completos y con tipos correctos:

- sector físico: requerido y numérico;
- sector lógico: requerido para determinadas tecnologías y siempre numérico cuando se envía;
- banda de frecuencia: requerido y debe coincidir con un catálogo existente;
- tecnología: requerida y debe corresponder con un valor válido del catálogo;
- nombre del nodo: requerido y con longitud máxima permitida;
- modelo de antena: requerido y debe existir en el catálogo;
- modelo del equipo: requerido y debe existir en el catálogo;
- subtipo EBC: requerido y debe existir en el catálogo;
- controlador: opcional, pero si se proporciona debe existir en el catálogo;
- código de cruce: opcional, pero si se incluye debe tener longitud máxima establecida;
- origen de la carga: se establece como “carga masiva” en los registros creados.

## 6. Reglas por tecnología

La lógica del backend aplica requisitos específicos según la tecnología del registro:

### Tecnología LTE

- El sector lógico es obligatorio.
- La banda de frecuencia debe corresponder con el rango esperado para esta tecnología.
- El indicador de EUTRAN es obligatorio.
- El identificador de nodo de la red es obligatorio.
- El bloque de red y el identificador del equipo de radio también deben estar presentes y válidos.

### Tecnología UMTS

- La portadora es obligatoria.
- El campo de CI/SAC es obligatorio.
- La información de la portadora debe existir en el catálogo de portadoras.

### Tecnología GSM

- El campo CI/SAC es obligatorio si la tecnología es GSM o UMTS.
- La validación considera que la ausencia de este valor convierte la fila en inválida.

### Tecnología general

- El campo de portadora es opcional para tecnologías distintas a UMTS.
- El campo EUTRAN es opcional salvo cuando la tecnología es LTE.
- El motivo de exigencia es que ciertos atributos son dependientes del tipo de red.

## 7. Regla de catalogos y valores permitidos

El backend valida que ciertos campos coincidan con registros existentes del sistema antes de persistir la información:

- banda de frecuencia;
- portadora;
- modelo de jumper;
- modelo de antena;
- tecnología;
- controlador;
- modelo del equipo del nodo;
- subtipo EBC.

Si el valor no aparece en el catálogo, la fila se declara inválida y se reporta el valor recibido para facilitar su corrección.

## 8. Reglas de formato y tipo de dato

Los valores numéricos se validan con rangos explícitos para evitar inconsistencias de negocio:

- sector físico y sector lógico: deben ser numéricos;
- tilt mecánico: numérico y dentro del rango aproximado de -999.99 a 999.99;
- tilt eléctrico: numérico y dentro del rango de -999.99 a 999.99;
- altura de la antena: numérico y dentro del rango de -999.99 a 999.99;
- azimuth: numérico y dentro del rango de 0 hasta 4294967295;
- longitud del jumper: numérico y dentro del rango de 0 a 65535;
- pérdida del conector: numérica y dentro del rango de -999.99 a 999.99;
- potencia: numérica y dentro del rango de -999.99 a 999.99;
- LAC/TAC: entero y dentro del rango de -32768 a 32767;
- EUTRAN: numérico;
- CI/SAC: numérico;
- EnodeB: numérico.

Los textos se validan por longitud máxima:

- código de cruce: menor a 32 caracteres;
- nombre del nodo: menor a 128 caracteres;
- ARFCN: máximo 200 caracteres.

La fecha de puesta en servicio debe ingresar con formato de día/mes/año y debe ser legible por el sistema; si no se puede interpretar, se considera un error de tipo en la fecha.

## 9. Reglas de actualización y creación

### Para la creación de registros

- se debe comprobar que el código único exista;
- se valida cada campo requerido y cada catálogo asociado;
- si ninguna validación falla, se crea el registro con el estado de servicio correspondiente a la nueva celda;
- se registra el origen como carga masiva;
- se calculan valores derivados con base en la banda y el modelo de antena.

### Para la edición de registros

- se verifica que el registro base exista antes de aplicar cambios;
- se validan cada uno de los campos que serán actualizados;
- la edición puede realizarse campo por campo o en bloques temáticos definidos por el sistema;
- si el usuario intenta editar un bloque sin permisos, la operación no procede.

### Para la eliminación masiva

- se requiere permiso de eliminación;
- la fila se valida para confirmar que el registro o el código base existe antes de eliminarlo;
- si no existe, la fila queda en error.

### Para la creación masiva de frecuencias

- se exige el permiso de creación de frecuencias;
- el archivo se procesa según la plantilla de frecuencias y cada fila se valida de manera independiente;
- las filas inválidas quedan registradas con errores puntuales.

## 10. Cálculos derivados del backend

Cuando la carga es válida, el sistema genera valores calculados automáticamente para respaldar la operación de la celda:
La lógica de negocio establece que cada modelo de antena tiene una tabla de rangos de frecuencia con sus parámetros asociados. A partir de esa relación, el sistema calcula dos indicadores distintos, pero con la misma base de decisión:

- la amplitud beam representa el ancho del lóbulo de radiación de la antena para la frecuencia de servicio;
- la ganancia de la antena representa la máxima capacidad de amplificación útil que corresponde a esa misma frecuencia y modelo.

Si la frecuencia del registro cae dentro de uno de esos rangos, el sistema toma el valor de amplitud de haz y el valor de ganancia asociados a ese rango para producir resultados coherentes con la configuración física de la antena. Ambos valores se calculan sobre la misma referencia de frecuencia-modelo, pero corresponden a propiedades distintas del equipo.

Si no existe una coincidencia exacta dentro del rango, el sistema admite una aproximación por cercanía entre la frecuencia solicitada y los límites del rango para seleccionar el valor más apropiado. Si aún así no logra asociar una coincidencia, devuelve un valor nulo equivalente para evitar un cálculo falso y exige revisión del catálogo o del dato de entrada.

En consecuencia, la relación entre la frecuencia de servicio y el modelo de antena no es solo un ajuste técnico: es una regla de negocio del inventario, porque define tanto el ancho de haz como la ganancia que se consideran válidos para la celda seleccionada.

- amplitud del haz, basada en la banda de frecuencia y en el modelo de antena;
- ganancia de la antena, calculada con la misma referencia de banda y modelo;
- potencia efectiva irradiada, derivada de la potencia aplicada, la ganancia esperada y la pérdida del conector.

Si el sistema no encuentra una coincidencia directa en el catálogo de rangos, intenta aproximarse al valor más cercano dentro de los límites de frecuencia definidos para el modelo de antena. Esto sirve para mantener un cálculo consistente aunque los rangos no coincidan exactamente.

## 11. Casuísticas de error detectadas por el backend

El sistema captura errores de varios tipos y los devuelve agrupados por fila:

### Error de dato requerido

Se presenta cuando un campo obligatorio llega vacío o nulo.

### Error de tipo inválido

Se presenta cuando el dato llega con un formato incorrecto para su naturaleza, por ejemplo texto donde se espera número, fecha no válida o entrada no numérica donde se exige valor cuantitativo.

### Error de valor fuera de rango

Se presenta cuando el número se interpreta, pero queda por fuera de los límites permitidos por la regla del negocio.

### Error de catálogo no encontrado

Se presenta cuando el valor no existe en la tabla de referencia del sistema, por ejemplo una banda, una portadora, una tecnología o un modelo no registrado.

### Error de longitud excedida

Se presenta cuando un texto o código supera la longitud máxima permitida.

### Error de código inexistente

Se presenta cuando la clave principal del registro no está registrada en la base de datos.

### Error de persistencia

Se presenta cuando la operación de almacenamiento falla por un problema de base de datos o una excepción general en la ejecución.

### Error de archivo

Se presenta cuando el archivo no se adjunta o cuando la lectura del archivo falla durante la importación.

## 12. Resultado esperado por fila

Cada fila se devuelve con un estado resumido que puede indicar:

- fila válida y procesada con éxito;
- fila con errores de validación;
- fila no procesada por no cumplir una regla de negocio;
- fila con error de persistencia o excepción no controlada.

En conjunto, la respuesta del backend entrega:

- código asociado a la fila;
- estado final de la operación;
- acción ejecutada o detenida;
- indicador de si hubo errores;
- lista detallada de errores por campo.

## 13. Política de ejecución

El proceso siempre intenta reportar el máximo detalle posible al usuario sin comprometer la seguridad ni la integridad del sistema. En una validación previa, el flujo anuncia los desajustes; si la ejecución va en modo real, se intenta guardar sólo cuando todos los requisitos de negocio se cumplen. En cualquier caso, las filas inválidas quedan identificadas y no generan cambios en inventario.
