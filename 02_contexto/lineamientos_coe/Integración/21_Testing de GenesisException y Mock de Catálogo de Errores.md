---
title: "Testing de GenesisException y Mock de Catálogo de Errores"
module: "Integración"
source_html: "21.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Testing de GenesisException y Mock de Catálogo de Errores[](21_Testing%20de%20GenesisException%20y%20Mock%20de%20Cat%C3%A1logo%20de%20Errores.md)

En el presente documento se describirán los diferentes aspectos y lineamientos a tener en cuenta al elaborar las pruebas unitarias de los controladores cuando se desea evaluar los escenarios de error que devuelven un GenesisException y su respectivo HTTP Status, así como también el mecanismo para hacer el mock al catálogo de errores.

## 1. Control de versiones del documento[](21_Testing%20de%20GenesisException%20y%20Mock%20de%20Cat%C3%A1logo%20de%20Errores.md)

| Versión | Fecha | Descripción del cambio | Realizado por: |
| --- | --- | --- | --- |
| 1.0 | 02/06/2021 | Versión inicial | Arnoldo Gásperi |
|  |  |  |  |

## 2. Overview[](21_Testing%20de%20GenesisException%20y%20Mock%20de%20Cat%C3%A1logo%20de%20Errores.md)

Durante la construcción de los controladores de un microservicio con el framework Génesis puede la necesidad de crear pruebas unitarias en las que se tiene que retornar una valor HTTP Status específico o un contenido en el response de error definido previamente. Para lograrlo es importante tener en cuenta cómo el framework Génesis maneja los errores y el catálogo de errores, por lo tanto, para facilitar la adopción de framework y acelerar los desarrollos que tengan estos escenarios pruebas es que presentamos esta guía.

## 3. Repositorios[](21_Testing%20de%20GenesisException%20y%20Mock%20de%20Cat%C3%A1logo%20de%20Errores.md)

Los fuentes involucrados en esta guía se pueden ubicar en los siguientes repositorios:

- [Microservicio base con las pruebas del controlador](https://github.com/GenesisAD/ms-genesis-mavenbase/tree/feature/testing_genesisexception)
- [Framework Génesis](https://github.com/GenesisAD/fr-genesis-framework)

## 4. Framework Génesis[](21_Testing%20de%20GenesisException%20y%20Mock%20de%20Cat%C3%A1logo%20de%20Errores.md)

Antes de iniciar es importante describir algunas características del framework Génesis que necesitamos conocer para elaborar las pruebas. La primera de ellas es que, si durante los test queremos crear una instancia de GenesisException framework intenta obtener de los properties la información necesaria para completar los atributos de la excepción, para ello necesita tener una instancia válida del PropertyResolver, por lo tanto, va a ser necesario manejar un mock de esta clase. Ej.

```
```

```
```

| 1 2 3 4 | PropertyResolver resolver = Mockito.mock(PropertyResolver.class); Mockito.when(resolver.getProperty("application.genesis.error-code.unexpected.userMessage"))         .thenReturn(DEFAULT_DESCRIPTION); PropertyUtils.setResolver(resolver); |
| --- | --- |

Adicionalmente, es importante recordad que el framework Génesis siempre intenta llamar al API del catálogo de errores para completar la información definitiva que se va a agregar al response de error que no es más que un GenesisException. Como nuestro objetivo no es elaborar una prueba integral que abarque el uso del catálogo de errores sino una prueba unitaria, entonces procederemos a realizar un mock de la llamada al proceso que obtiene los datos del catálogo de errores. Este llamada se ubica en la clase ErrorControllerAdvice en el método privado getCatalog, el cual tiene el siguiente contenido al momento de elaborar esta guía (Génesis versión 1.4.1):

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 | private Mono<GenesisException> getCatalog(GenesisException genesisException) {   return catalogClient.getCatalog(genesisException.getExceptionId() != null       ?       genesisException.getExceptionId()       : ErrorCategory.UNEXPECTED.getExceptionId())       .map(ge -> {        GenesisExceptionBuilder builder = genesisException.mutate();        if (ge != null) {         builder.exceptionId(ge.getExceptionId());         builder.userMessage(ge.getUserMessage());         builder.exceptionText(ge.getExceptionText());         builder.moreInfo(ge.getMoreInfo());         builder.httpStatus(ge.getHttpStatus());        }        return builder.build();       });  } |
| --- | --- |

Siendo la llamada al método `catalogClient.getCatalog`  el  proceso encargado de obtener la información del catálogo de errores y por lo tanto el método candidato para aplicarle un mock.

Teniendo todo esto en cuenta, procedamos a elaborar nuestro test.

## 5. Lanzar la Excepción[](21_Testing%20de%20GenesisException%20y%20Mock%20de%20Cat%C3%A1logo%20de%20Errores.md)

En nuestro caso lanzaremos el error desde la capa de servicio.

```
```

```
```

| 1 2 3 4 5 6 7 8 9 | @Service public class MavenbaseServiceImpl implements MavenbaseService {   @Override   public MavenbaseResponse get() {     throw GenesisException.builder()         .exceptionId("SVR1006")         .build();   } } |
| --- | --- |

Y nuestro controlador sería:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 | @RestController @RequestMapping("/mavenbase/v1/greeting") public class MavenbaseController {    @Autowired   private MavenbaseService mavenbaseService;    @GetMapping   public Mono<MavenbaseResponse> indexGet() {     return Mono.justOrEmpty(this.mavenbaseService.get());   } } |
| --- | --- |

*¡Importante!* Cuando se elaboran pruebas unitarias estas deben abarcar solo la capa que se desea probar, pero para efectos demostrativos usaremos un test integral.

## 6. El Test[](21_Testing%20de%20GenesisException%20y%20Mock%20de%20Cat%C3%A1logo%20de%20Errores.md)

Ahora sí, procedamos a construir nuestro test.

Para evitar repetirse a una mismo procedemos a crear unas constantes con la información que requeriremos en los test:

```
```

```
```

| 1 2 3 4 5 6 7 | private static final String GENESIS = "genesis";   private static final String UUID = "550e8400-e29b-41d4-a716-446655440000";   private static final String DEFAULT_DESCRIPTION = "Sin descripcion configurada.";   private static final String SVC1003 = "SVC1003";   private static final String SVC1003_USERMESSAGE = "Invalid Requested Operation";   private static final String SVC1003_EXCEPTIONTEXT = "Requested HTTP Method Operation does not exist";   private static final String SVC1003_MOREINFO = "Requested Operation does not exist"; |
| --- | --- |

Creamos un MockBean para nuestra clase encargada de consultar el catálogo de errores:

```
```

```
```

| 1 2 | @MockBean     private CatalogSender catalogSender; |
| --- | --- |

En nuestro método de inicialización de test creamos el mock del PropertyResolver e inicializamos nuestra clase PropertyUtils:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 | @BeforeAll     public static void setUp() {         PropertyResolver resolver = Mockito.mock(PropertyResolver.class);         Mockito.when(resolver.getProperty("application.genesis.error-code.unexpected.userMessage"))                 .thenReturn(DEFAULT_DESCRIPTION);         Mockito.when(resolver.getProperty("application.genesis.error-code.unexpected.exceptionText"))                 .thenReturn(DEFAULT_DESCRIPTION);         Mockito.when(resolver.getProperty("application.genesis.error-code.unexpected.moreInfo"))                 .thenReturn(DEFAULT_DESCRIPTION);         PropertyUtils.setResolver(resolver);          mavenbaseResponseMap.put(SVC1003, GenesisException.builder()                 .exceptionId(SVC1003)                 .userMessage(SVC1003_USERMESSAGE)                 .exceptionText(SVC1003_EXCEPTIONTEXT)                 .moreInfo(SVC1003_MOREINFO)                 .httpStatus(HttpStatus.METHOD_NOT_ALLOWED.value())                 .addDetail(true)                 .setComponent("unknown")                 .push()                 .markAsResolved()                 .build());     } |
| --- | --- |

Es importante observar que el método markAsResolved() debe ser llamado después de agregar todos los detalles de la excepción.

Ya con esto tenemos todo lo necesario para realizar el test:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 | @Test     public void indexPostTest() {         Mockito.when(catalogSender.getCatalog(SVC1003))                 .thenReturn(Mono.just(GenesisException.builder()                         .exceptionId(SVC1003)                         .userMessage(SVC1003_USERMESSAGE)                         .exceptionText(SVC1003_EXCEPTIONTEXT)                         .moreInfo(SVC1003_MOREINFO)                         .httpStatus(HttpStatus.METHOD_NOT_ALLOWED.value())                         .build()));         this.webClient.post()             .uri("/mavenbase/v1/greeting")             .accept(MediaType.APPLICATION_JSON)             .header(HttpHeadersKey.UNICA_SERVICE_ID,UUID)             .header(HttpHeadersKey.UNICA_APPLICATION,GENESIS)             .header(HttpHeadersKey.UNICA_PID,UUID)             .header(HttpHeadersKey.UNICA_USER,GENESIS)             .body(BodyInserters.fromValue(mavenbaseRequestMap.get(POST)))             .exchange()             .expectStatus().isEqualTo(HttpStatus.METHOD_NOT_ALLOWED)             .expectBody(GenesisException.class)             .isEqualTo(mavenbaseResponseMap.get(SVC1003));         Mockito.verify(catalogSender, Mockito.times(1)).getCatalog(SVC1003);     } |
| --- | --- |

Lo primero que observamos en este test es que se crea el mock del método `catalogSender.getCatalog(SVC1003)` con el valor esperado y se retorna una instancia de GenesisException con los valores que deben estar configurados según se han definido en los lineamientos de integración (Ver. [Tabla de errores](https://ad-tdp.azurewebsites.net/lineamientos/integracion/lineamiento##8-3-3-tabla-de-errores)).

En la sentencia de evaluación `.expectStatus().isEqualTo(HttpStatus.METHOD_NOT_ALLOWED)` ya podemos encontrar el valor HTTP Status esperado y no solo los valores por defecto: 400 (para errores de clientes) y 500 (para errores de servidor).  En aquellos casos que en los test solo se desee verificar el HTTP Status es posible evitar el proceso de crear el mock para el PropertyResolver.

A continuación, si nuestro objetivo es evaluar todos los atributos devueltos en el GenesisException usaremos el método de evaluación `.isEqualTo(mavenbaseResponseMap.get(SVC1003))`, donde `mavenbaseResponseMap.get(SVC1003)` retorna una instancia GenesisException con los valores esperados a comparar.

Finalmente, como revisión final se verifica que la llamada al método que realiza el proceso del catálogo de errores se ejecuta solo una vez (`Mockito.verify(catalogSender, Mockito.times(1)).getCatalog(SVC1003)`).

## 7. Consideraciones finales[](21_Testing%20de%20GenesisException%20y%20Mock%20de%20Cat%C3%A1logo%20de%20Errores.md)

Aunque el proceso descrito corresponde a una prueba integral de un controlador reactivo con una petición GET, los mecanismos aquí expuestos pueden ser aplicados a otros tipos de peticiones como POST o PUT. También a controladores no reactivos, a pruebas unitarias de cualquier capa como servicio, controladora u otra. Incluso, puede limitar el test ya sea solo a evaluar el HTTP Status o solo GenesisException.
