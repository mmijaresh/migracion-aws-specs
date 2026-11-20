---
title: "AZURE SIGNAL R"
module: "FrontEnd"
source_html: "15.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Frontend?](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/what-is-frontend/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/roadmap/)

---

# AZURE SIGNAL R[](15_AZURE%20SIGNAL%20R.md)

En el presente documento se describirán los diferentes lineamientos y activos de arquitectura para la implementación de Signal-R

# 1. CONTROL DE VERSIONES DEL DOCUMENTO[](15_AZURE%20SIGNAL%20R.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 23/06/2021 | Proyecto de ejemplo para el uso de **@microsoft/signalr** | Jimy Huacho Dolores |
| # ChatUi |  |  |  |

Este proyecto tiene la finalidad de demostrar el uso de la librería **@microsoft/signalr**.
Link del repositorio
[https://bitbucket.org/telefonica-peru/ng-genesis-example-signar](https://bitbucket.org/telefonica-peru/ng-genesis-example-signar)

🚧🛑🛑🛑🛑🛑🛑🛑

**OJO**!

Al momento de realizar este proyecto se uso Angular 10 ya que la versión 11 y 12 tenian problemas con la librería **@microsoft/signalr** y la versión de webpack 5.

🛑🛑🛑🛑🛑🛑

## Configuración de proxy en Angular[](15_AZURE%20SIGNAL%20R.md)

Debido a que los navegadores tienen la política de CORS y además estamos intentando golpear un servicio desde un dominio diferente, tenemos que crear un proxy para poder tunear la petición y de esa manera realizar nuestras pruebas en local, OJO esto solo es para la etapa de desarrollo, no se debe de usar en un despliegue a producción .

### Archivo proxy.conf.json[](15_AZURE%20SIGNAL%20R.md)

```
```

```
```

| 1 2 3 4 5 6 7 8 | {   "/genesis/api/v1/notifications/*": {     "target": "https://aks-genesis-ingress-dev.eastus2.cloudapp.azure.com",     "secure": false,     "logLevel": "debug",     "changeOrigin": true   } } |
| --- | --- |

### Agregar el archivo proxy dentro del angular.json[](15_AZURE%20SIGNAL%20R.md)

Debe de agregar la ruta en el atributo **proxyConfig**

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 | "serve": {           "builder": "@angular-devkit/build-angular:dev-server",           "options": {             "browserTarget": "chat-ui:build",             "proxyConfig": "proxy.conf.json"           },           "configurations": {             "production": {               "browserTarget": "chat-ui:build:production"             }           }         }, |
| --- | --- |

## Metodo Connect[](15_AZURE%20SIGNAL%20R.md)

Este metodo init se encargara de iniciar la conexión con el Hub del SignalR, se debe de pasar un identificador para que pueda ser registrado en el Hub y con esto poder enviar mensajes a usuarios especificos, en este ejemplo lo ponemos de manera obligatoria para cumplir con los fines demostrativos, pero debe tener en cuenta que es opcional a nivel de API, es decir lo deben de controlar desde un API Rest, para más información lean [https://github.com/Azure/azure-signalr/blob/dev/docs/rest-api.md](https://github.com/Azure/azure-signalr/blob/dev/docs/rest-api.md)

```
```

```
```

| 1 2 3 | public connect = (idUser: string) => {     this.startConnection(idUser);   }; |
| --- | --- |

Dentro del metodo se invocara a la función **getConnection** donde se prepara el builder haciendo uso de la librería **@microsoft/signalr**.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 | private getConnection(idUser: string): HubConnection {     const url = this.connectionUrlHub + idUser;     return new HubConnectionBuilder()       .withUrl(url)       .configureLogging(LogLevel.Debug)       .build();   }    private startConnection(idUser: string) {     this.hubConnection = this.getConnection(idUser);      this.hubConnection       .start()       .then(() => console.log('connection started: '))       .catch((err) =>         console.log('error while establishing signalr connection: ' + err)       );   } |
| --- | --- |

Algo que deben tener en cuenta dentro de la función **getConnection** es que al retornar un **HubConnectionBuilder** pasamos una URL en el método **withUrl**, esa URL debe ser la que inicie el **"negotiate"** con SignalR, a nivel de Java el código se ve asi:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 | @PostMapping("/signalr/negotiate")    @ApiOperation(produces = MediaType.APPLICATION_JSON_VALUE,             value = "Crea una session SignalR",             notes = "se crea una session por salesId",             response = SignalrResponse.class)     @ApiResponses(value = {     @ApiResponse(code = 200, message = "Conexion realizada correctamente", response = SignalrResponse.class),     @ApiResponse(code = 500, message = "Error inesperado del sistema revisar CORS o anotaciones del nginx")})     public SignalrResponse negotiate(@RequestParam(value = "id", required = false) String id) {         String hubUrl = signalRServiceBaseEndpoint + "/client/?hub=" + hubName;         String accessKey = generateJwt(hubUrl, id);         return new SignalrResponse(hubUrl, accessKey);     } |
| --- | --- |

El endpoint **/signalr/negotiate** lo tenemos definido en la variable **connectionUrlHub**

```
```

```
```

| 1 | private connectionUrlHub = 'genesis/api/v1/notifications/signalr/?id='; |
| --- | --- |

Pero notaran que no tiene el **"/negotiate"**, esto es porque la librería **@microsoft/signalr** es quien lo agrega, nosotros solo agregamos el parámetro, tengan en cuenta eso.

## Recepción y envió de mensajes[](15_AZURE%20SIGNAL%20R.md)

El método **sendMessageToApi** se encargara de enviar los datos al endpoint **genesis/api/v1/notifications/messages*.

```
```

```
```

| 1 2 3 4 5 6 7 | sendMessageToApi(message: chatMesage) {     return this.http       .post(this.apiUrl, message)       .pipe(         tap((_) => console.log('message sucessfully sent to api controller'))       );   } |
| --- | --- |

La función **newMessages** se encargara de recepcionar los mensajes enviados, para ello usamos el metodo **"on"** del **hubConnection**

```
```

```
```

| 1 2 3 4 5 | newMessages = new Observable<chatMesage>((observer) => {   this.hubConnection.on("newMessage", (data: chatMesage) => {     observer.next(data);   }); }); |
| --- | --- |

Dentro del método **"on"** deben de colocar el nombre del método que este definido en el backEnd para este ejemplo se llama **newMessages**.

Aqui se deja un extracto del código Java, dentro de **.body** definimos el método.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 | @PostMapping("/messages")     @ApiOperation(produces = MediaType.APPLICATION_JSON_VALUE,             value = "Endpoint que recibe los mensajes de cualquier subcriptor a la session creada",             notes = "se identifica a la session por salesId")     public void sendMessage(@RequestBody SignalrRequest message) {         String userId = message.getToId();         String hubUrl = signalRServiceBaseEndpoint + "/api/v1/hubs/" + hubName + (userId != null ? "/users/" + userId : "");         String accessKey = generateJwt(hubUrl, userId);          Unirest.post(hubUrl)                 .header("Content-Type", "application/json")                 .header("Authorization", "Bearer " + accessKey)                 .body(new SignalRMessage("newMessage", new Object[]{message}))                 .asEmpty();     } |
| --- | --- |
