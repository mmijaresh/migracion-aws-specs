# Casuísticas funcionales para la importación masiva de celdas

## 1. Propósito del documento

Este documento consolida las casuísticas de negocio, los campos esperados y los escenarios de error para la importación masiva de celdas. Está orientado a servir como base para la redacción de historias de usuario y requisitos funcionales del proceso.

El flujo comprende cinco tipos principales de operación:

- creación masiva de celdas;
- edición de una celda existente;
- edición por bloques temáticos;
- eliminación masiva;
- creación masiva de rangos de frecuencia por modelo de antena.

---

## 2. Reglas generales aplicables a todas las acciones

### 2.1 Precondiciones del archivo

- El archivo adjunto es obligatorio.
- Debe ser un archivo de Excel válido.
- La primera fila del archivo se interpreta como cabecera.
- El archivo no debe exceder el tamaño permitido.
- Si el archivo no llega, si no se puede leer o si la estructura no es válida, la operación queda rechazada con un error de archivo.

### 2.2 Permisos requeridos

Antes de ejecutar la operación, el sistema valida que el usuario tenga el permiso correspondiente:

- edición de celdas para crear, editar y actualizar grupos de atributos;
- eliminación de celdas para borrar registros masivos;
- creación de frecuencias para registrar rangos de frecuencia por antena.

Si el usuario no posee el permiso, la operación no se ejecuta.

### 2.3 Resultado esperado por fila

Cada fila reporta:

- código relacionado con la celda o modelo;
- estado final de la fila;
- acción ejecutada o no ejecutada;
- indicador de si hubo errores;
- listado de errores por campo, cuando aplica.

### 2.4 Casuísticas generales de error

Se consideran errores comunes:

- dato obligatorio faltante;
- dato con formato incorrecto;
- dato fuera de rango permitido;
- valor no encontrado en el catálogo;
- texto excedido por longitud máxima;
- registro inexistente;
- error de base de datos;
- excepción general del sistema.

---

## 3. Campos esperados para la creación y edición de celdas

Estos son los campos del negocio que el sistema reconoce para una celda.

| Campo | Requerido en alta | Requerido en edición | Observación |
|---|---:|---:|---|
| Código único | Sí | Opcional, si se valida existencia | Debe existir en catálogo/inventario |
| Celda | No aplica | Sí | Se usa para localizar el registro existente |
| Sector físico | Sí | Opcional | Debe ser numérico |
| Sector lógico | Sí para LTE y cuando se envía | Opcional | Debe ser numérico |
| Banda de frecuencia | Sí | Opcional | Debe existir en catálogo |
| Portadora | Sí para UMTS; opcional en otros casos | Opcional | Debe existir en catálogo |
| EUTRAN | Sí para LTE; opcional en otros casos | Opcional | Debe ser numérico |
| CI/SAC | Sí para GSM/UMTS; opcional en otros casos | Opcional | Debe ser numérico |
| Tilt mecánico | Sí | Opcional | Rango aproximado: -999.99 a 999.99 |
| Tilt eléctrico | Sí | Opcional | Rango aproximado: -999.99 a 999.99 |
| Altura de antena | Sí | Opcional | Rango aproximado: -999.99 a 999.99 |
| Azimuth | Sí | Opcional | Rango permitido: 0 a 4294967295 |
| Modelo de jumper | Sí | Opcional | Debe existir en catálogo |
| Longitud de jumper | Sí | Opcional | Rango: 0 a 65535 |
| Pérdida de conector | Sí | Opcional | Rango: -999.99 a 999.99 |
| Estado de servicio | No | Opcional | Debe existir en catálogo |
| Fecha de puesta en servicio | Sí | Opcional | Formato día/mes/año |
| Código de cruce | Opcional | Opcional | Máximo 31 caracteres |
| Modelo de antena | Sí | Opcional | Debe existir en catálogo |
| Nombre del nodo | Sí | Opcional | Máximo 127 caracteres |
| Tecnología | Sí | Opcional | Debe existir en catálogo |
| Controlador | Opcional | Opcional | Si se envía, debe existir en catálogo |
| LAC/TAC | Opcional | Opcional | Rango: -32768 a 32767 |
| EnodeB | Sí para LTE; opcional en otros casos | Opcional | Debe ser numérico |
| Potencia | Sí | Opcional | Rango: -999.99 a 999.99 |
| Modelo del equipo | Sí | Opcional | Debe existir en catálogo |
| ARFCN | Opcional | Opcional | Máximo 200 caracteres |
| Subtipo EBC | Sí | Opcional | Debe existir en catálogo |

---

## 4. Acción: Crear celdas

### 4.1 Finalidad

Registrar nuevas celdas a partir de una plantilla de carga masiva.

### 4.2 Campos esperados

Se requieren los campos de la sección anterior con la regla de obligatoriedad completa:

- Código único
- Sector físico
- Sector lógico
- Banda de frecuencia
- Portadora (según tecnología)
- EUTRAN (según tecnología)
- CI/SAC (según tecnología)
- Tilt mecánico
- Tilt eléctrico
- Altura de antena
- Azimuth
- Modelo de jumper
- Longitud de jumper
- Pérdida de conector
- Fecha de puesta en servicio
- Código de cruce (opcional)
- Modelo de antena
- Nombre del nodo
- Tecnología
- Controlador (opcional)
- LAC/TAC (opcional)
- EnodeB (según tecnología)
- Potencia
- Modelo del equipo
- ARFCN (opcional)
- Subtipo EBC

### 4.3 Casuísticas de validación

- Si el código único llega vacío, la fila queda invalidada.
- Si el código único no existe, la fila queda invalidada.
- Si un campo requerido llega vacío, la fila se marca como no procesada.
- Si un dato numérico no es numérico, se reporta error de tipo.
- Si el número sale del rango permitido, se reporta error de rango.
- Si el valor no existe en el catálogo, se reporta error de catálogo.
- Si el texto excede la longitud permitida, se reporta error de longitud.
- Si el registro no puede guardarse, se reporta error de base de datos o excepción general.

### 4.4 Regla de negocio adicional

Cuando la carga es válida, el sistema calcula y guarda automáticamente:

- amplitud del haz;
- ganancia de la antena;
- potencia efectiva irradiada.

Estos cálculos se determinan en función de la banda de frecuencia y del modelo de antena.

---

## 5. Acción: Editar celda individual

### 5.1 Finalidad

Actualizar una celda ya existente mediante una plantilla de edición masiva.

### 5.2 Campos esperados

Se requiere:

- identificación de la celda existente;
- uno o varios campos del juego de atributos de la celda.

Los campos que pueden actualizarse son los mismos que forman el registro de celda, pero en edición son opcionales. La regla es: si el valor llega informado, se valida; si es vacío, no se altera.

### 5.3 Casuísticas de validación

- Si la celda indicada no existe, la fila queda en error.
- Si el código del registro llega vacío, la fila queda invalidada.
- Si un valor informado es no numérico, se reporta error de tipo.
- Si un número queda fuera de rango, se reporta error de rango.
- Si un catálogo no existe, se reporta error de catálogo.
- Si una cadena excede el máximo permitido, se reporta error de longitud.
- Si se envía el valor literal “null”, el sistema lo interpreta como vaciado del campo.
- Si ningún campo se modifica en la fila, la operación se considera sin cambios relevantes.

### 5.4 Recalculo derivado en edición

Cuando el cambio afecta campos que alteran la relación entre la frecuencia, la antena y la potencia, el sistema recalcula:

- amplitud del haz;
- ganancia de la antena;
- potencia efectiva irradiada.

Esto ocurre típicamente al modificar:

- pérdida de conector;
- potencia;
- modelo de antena;
- banda de frecuencia.

---

## 6. Acción: Edición por agrupaciones temáticas

Las acciones por grupo permiten actualizar subconjuntos de atributos de una celda. Cada grupo va asociado a un conjunto de campos específicos.

### 6.1 Grupo 1: identificación de sector

Campos esperados:

- sector físico;
- sector lógico.

Casos:

- si una celda no existe, la fila falla;
- si un valor no es numérico, se rechaza;
- si el valor llega como texto “null”, se considera vaciado del campo.

### 6.2 Grupo 2: frecuencia y portadora

Campos esperados:

- banda de frecuencia;
- portadora.

Casos:

- si la banda no existe en catálogo, falla;
- si la portadora no existe en catálogo, falla;
- si la portadora llega como “null”, se convierte en vaciado del campo.

### 6.3 Grupo 3: radio, inclinación y orientación

Campos esperados:

- EUTRAN;
- CI/SAC;
- tilt mecánico;
- tilt eléctrico;
- altura de antena;
- azimuth.

Casos:

- si un valor numérico está fuera de rango, falla;
- si la fecha u otros campos no aplican aquí, no se procesan.

### 6.4 Grupo 4: jumper y longitud de enlace

Campos esperados:

- modelo de jumper;
- longitud de jumper.

Casos:

- si el modelo no existe en catálogo, falla;
- si la longitud sale del rango, falla.

### 6.5 Grupo 5: pérdidas del sistema

Campo esperado:

- pérdida de conector.

Casos:

- si el valor queda fuera del rango, falla;
- si se actualiza este valor, el sistema recalcula la amplitud del haz, la ganancia de la antena y el valor de potencia efectiva irradiada.

### 6.6 Grupo 6: estado y fecha operacional

Campos esperados:

- estado de servicio;
- fecha de puesta en servicio.

Casos:

- si el estado no está en catálogo, falla;
- si la fecha no tiene formato válido, falla;
- si el campo se deja vacío, no se actualiza.

### 6.7 Grupo 7: cruce de código

Campo esperado:

- código de cruce.

Casos:

- si excede la longitud máxima, falla;
- si el valor es válido, se actualiza.

### 6.8 Grupo 8: modelo físico de la antena

Campo esperado:

- modelo de antena.

Casos:

- si no existe en catálogo, falla;
- si cambia el modelo, el sistema recalcula la amplitud del haz y la ganancia de la antena.

### 6.9 Grupo 9: nombre del nodo

Campo esperado:

- nombre del nodo.

Casos:

- si supera la longitud máxima, falla;
- si el valor es válido, se actualiza.

### 6.10 Grupo 10: tecnología y control

Campos esperados:

- tecnología;
- controlador.

Casos:

- si la tecnología no existe en catálogo, falla;
- si el controlador no existe en catálogo, falla.

### 6.11 Grupo 11: identificación de red y potencia

Campos esperados:

- LAC/TAC;
- EnodeB;
- potencia.

Casos:

- si la potencia sale del rango, falla;
- si el valor de LAC/TAC queda fuera del rango, falla;
- si se actualiza la potencia, el sistema recalcula la amplitud del haz, la ganancia y la potencia efectiva irradiada.

### 6.12 Grupo 12: equipo del nodo

Campo esperado:

- modelo del equipo.

Casos:

- si el valor no existe en catálogo, falla;
- si el valor es válido, se actualiza.

### 6.13 Grupo 13: canalización radio

Campo esperado:

- ARFCN.

Casos:

- si supera 200 caracteres, falla;
- si es válido, se actualiza.

### 6.14 Grupo 14: subtipo EBC

Campo esperado:

- subtipo EBC.

Casos:

- si el valor no existe en catálogo, falla;
- si es válido, se actualiza.

---

## 7. Acción: Eliminar celdas

### 7.1 Finalidad

Borrar registros existentes masivamente.

### 7.2 Campos esperados

Se requiere:

- código identificador de la celda.

### 7.3 Casuísticas de validación

- Si la celda está vacía, la fila se marca como error.
- Si la celda no existe, la fila se marca como no encontrada.
- Si la operación está en modo ejecución y la celda existe, se elimina.
- Si ocurre un problema de consulta o de ejecución, la fila queda marcada como error de base de datos o excepción general.

### 7.4 Regla de negocio

La eliminación masiva solo se ejecuta cuando el usuario tiene permiso para eliminar celdas y la fila activa pasa todas las validaciones de existencia.

---

## 8. Acción: Crear frecuencias por modelo de antena

### 8.1 Finalidad

Registrar rangos de frecuencia asociados a un modelo de antena.

### 8.2 Campos esperados

- modelo de antena;
- frecuencia inferior;
- frecuencia superior;
- ancho de haz vertical;
- ancho de haz horizontal;
- ganancia mínima en dBi (opcional);
- ganancia máxima en dBi.

### 8.3 Casuísticas de validación

- Si el modelo de antena no existe, la fila queda invalidada.
- Si la frecuencia inferior llega vacía, la fila se rechaza.
- Si la frecuencia superior llega vacía, la fila se rechaza.
- Si la frecuencia no es numérica, se reporta error de tipo.
- Si la frecuencia queda fuera del rango permitido, se reporta error de rango.
- Si el ancho de haz vertical no es numérico o queda fuera del rango, falla.
- Si el ancho de haz horizontal no es numérico o queda fuera del rango, falla.
- Si la ganancia mínima se envía y no es numérica o queda fuera del rango, falla.
- Si la ganancia máxima llega vacía, la fila se rechaza.
- Si la ganancia máxima no es numérica o queda fuera del rango, falla.

### 8.4 Regla de negocio

La creación masiva de rangos de frecuencia está asociada a un modelo de antena y define qué valores de ancho de haz y ganancia se consideran válidos para cada banda de servicio.

---

## 9. Reglas por tecnología

### 9.1 LTE

- El sector lógico es requerido.
- El EUTRAN es requerido.
- EnodeB es requerido.
- La banda y la tecnología deben ser consistentes con la configuración del sistema.

### 9.2 UMTS

- La portadora es requerida.
- El CI/SAC es requerido.

### 9.3 GSM

- El CI/SAC es requerido.

### 9.4 General

- Los campos dependientes de tecnología se validan únicamente cuando la tecnología requiere su uso.
- Si la tecnología no coincide con el tipo de valor proporcionado, se considera inconsistencia funcional.

---

## 10. Reglas de catálogo

Los siguientes atributos deben corresponder con registros existentes en el sistema:

- banda de frecuencia;
- portadora;
- modelo de jumper;
- modelo de antena;
- tecnología;
- controlador;
- modelo del equipo;
- subtipo EBC;
- estado de servicio.

Si un valor no existe en el catálogo del sistema, la fila se interpreta como inválida.

---

## 11. Reglas de longitud y rango

### 11.1 Longitudes máximas

- código de cruce: 31 caracteres;
- nombre del nodo: 127 caracteres;
- ARFCN: 200 caracteres.

### 11.2 Rangos de números

- tilt mecánico: -999.99 a 999.99;
- tilt eléctrico: -999.99 a 999.99;
- altura de antena: -999.99 a 999.99;
- azimuth: 0 a 4294967295;
- longitud del jumper: 0 a 65535;
- pérdida de conector: -999.99 a 999.99;
- potencia: -999.99 a 999.99;
- LAC/TAC: -32768 a 32767;
- frecuencia inferior/superior: -9999.99 a 9999.99;
- ancho de haz vertical/horizontal: -9999.99 a 9999.99;
- ganancia mínima/máxima dBi: -9999.99 a 9999.99.

---

## 12. Casuística operativa para validación previa vs. ejecución real

### Validación previa

- Se revisa la fila sin guardar cambios.
- Se informa qué campos fallan y por qué.
- El sistema no altera la base de datos.

### Ejecución real

- Se ejecuta solo cuando la fila cumple las reglas del negocio.
- Se guarda el registro o se elimina según la acción.
- Si hay fallos de persistencia, la fila se marca como error final.

---

## 13. Resultado mínimo esperado para la historia de usuario

La historia funcional debe contemplar que, para cada fila del archivo:

- el sistema valide cada campo requerido;
- el sistema valide los valores por tecnología y catálogo;
- el sistema devuelva un resultado individual por fila;
- el sistema evite guardar registros con inconsistencias;
- el sistema permita ejecución masiva sólo cuando el usuario cuenta con el permiso correcto;
- el sistema registre el resultado final con detalle de errores por campo.

---

## 14. Resumen de casuísticas clave

La funcionalidad debe cubrir estos escenarios principales:

- archivo faltante o no válido;
- fila con cabecera incorrecta;
- fila con campos vacíos;
- dato con tipo erróneo;
- dato fuera de rango;
- dato con catálogo inexistente;
- fila que no existe para edición o eliminación;
- fila con tecnología y campos dependientes inconsistentes;
- fila con texto excedido;
- fila que requiere recalculo de parámetros derivados;
- fila con falla de ejecución en base de datos;
- fila validada y procesada correctamente.
