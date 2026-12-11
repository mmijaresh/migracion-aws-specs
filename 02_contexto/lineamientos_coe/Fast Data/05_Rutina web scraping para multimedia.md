---
title: "Rutina web scraping para multimedia"
module: "Fast Data"
source_html: "05.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Fast Data?](https://backstage.genesiswebapps.net/docs/default/component/fast-data/overview/what-is-fastdata/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/fast-data/overview/roadmap/)

---

# Rutina web scraping para multimedia[](05_Rutina%20web%20scraping%20para%20multimedia.md)

Fecha: 11-06-2024 12:00

# Marco teórico[](05_Rutina%20web%20scraping%20para%20multimedia.md)

El data scraping es una técnica que consiste en extraer datos como texto, audio y video de páginas web y, almacenarlos de forma local en un ordenador o servidor. Por lo cual, permite acceder a información relevante de forma rápida y sencilla, convirtiéndose en una herramienta esencial para empresas.

Hoy existen varias aplicaciones prácticas, interfaces web y APIS para realizar la técnica de scraping. En este caso, se hará uso de la herramienta de desarrollo web Selenium de código abierto, que es utilizada para la automatización de las funciones de navegación web. Desarrollada en el año 2004, cuando su uso principal fue probar de forma automática sitios web, ahora, es una de las herramientas más usadas para el web scraping. Selenium cuenta con la propiedad de poderse usar con diferentes lenguajes de programación como: Python, Java y C#.

# Web Scraping con Python y Selenium[](05_Rutina%20web%20scraping%20para%20multimedia.md)

En la actualidad Python es un lenguaje de programación popular, el cual contiene bibliotecas y frameworks que facilitan su uso, implementación y soporte, y es uno de los lenguajes más usados para el web scraping, facilitando la extracción de datos de los sitios web con las bibliotecas disponibles de Selenium.
Su uso genera las siguientes ventajas:
* Sitios web dinámicos: los sitios web dinámicos se crean usando generalmente JavaScript. Selenium puede interactuar con estos elementos por lo cual es una característica poderosa a la hora de extraer datos de una web dinámica.
* Interacciones de usuario: Selenium puede simular interacciones de usuario como clics y envíos de formularios.
* Depuración: Selenium se puede ejecutar en modo de depuración. Esto permite ver el paso a paso de raspado web que realiza.

# Arquitectura:[](05_Rutina%20web%20scraping%20para%20multimedia.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/web-scrapping-rout/Selenium-WebDriverArquitectura.png)

# Requisitos:[](05_Rutina%20web%20scraping%20para%20multimedia.md)

- Python 3 está instalado en su sistema.
- Instalar la biblioteca selenium
- Instalar la biblioteca requests
- Instalar la biblioteca pytube

# Procedimiento:[](05_Rutina%20web%20scraping%20para%20multimedia.md)

Ingrese a la herramienta Visual Studio Code y en el menú: File Opción: New Text File

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/web-scrapping-rout/VisualStudioCode.png)

A continuación, escriba el siguiente código:

Reemplace los valores de:
- base_url: URL del sitio web que queremos obtener la información de imagen y multimedia.
- download_folder: Ruta y nombre de la carpeta donde se realizará la descarga del contenido del sitio web.

import os

import time

import requests

from requests.adapters import HTTPAdapter

from urllib3.util import Retry

from selenium import webdriver

from selenium.webdriver.common.by import By

from selenium.webdriver.chrome.service import Service

from selenium.webdriver.chrome.options import Options

from webdriver_manager.chrome import ChromeDriverManager

from pytube import YouTube

''' Configuración de Selenium con Chrome '''

chrome_options = Options()

chrome_options.add_argument('--headless')  # Ejecutar en modo headless

chrome_options.add_argument('--disable-gpu')

chrome_options.add_argument('--no-sandbox')

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

''' Función para descargar archivos '''

def download_file(url, save_path):

''' Configurar sesión con reintentos '''

session = requests.Session()

retries = Retry(total=5, backoff_factor=1, status_forcelist=[429, 500, 502, 503, 504])

session.mount('http://', HTTPAdapter(max_retries=retries))

session.mount('https://', HTTPAdapter(max_retries=retries))

headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
    }

response = session.get(url, stream=True, headers=headers)

with open(save_path, 'wb') as file:

for chunk in response.iter_content(chunk_size=1024):

if chunk:

file.write(chunk)

''' Función para descargar videos de YouTube '''
def download_youtube_video(url, download_folder):

yt = YouTube(url)

video = yt.streams.get_highest_resolution()

save_path = os.path.join(download_folder, f'{yt.title}.mp4')

print(f'Descargando {yt.title} a {save_path}')

video.download(output_path=download_folder, filename=f'{yt.title}.mp4')

print(f'Descarga completada en {download_folder}')

''' Función para manejar diferentes tipos de videos embebidos '''

def download_embedded_video(driver, download_folder):

''' Intentar encontrar y descargar videos embebidos directamente '''

try:

video_elements = driver.find_elements(By.TAG_NAME, 'video')

if video_elements:

for idx, video_element in enumerate(video_elements):

video_url = video_element.get_attribute('src')

if video_url:

save_path = os.path.join(download_folder, f'video_{idx + 1}.mp4')

print(f'Descargando {video_url} a {save_path}')

download_file(video_url, save_path)

else:

print("No se encontró un video directamente en la página.")

except Exception as e:

print(f'Error al intentar encontrar o descargar el video: {e}')

''' Descargar videos de iframes (posiblemente YouTube) '''

iframes = driver.find_elements(By.TAG_NAME, 'iframe')

for idx, iframe in enumerate(iframes):

driver.switch_to.frame(iframe)

download_embedded_video(driver, download_folder)

driver.switch_to.default_content()

''' Función para hacer scraping y descargar archivos multimedia '''

def scrape_and_download(base_url, download_folder):

driver.get(base_url)

time.sleep(5)  # Esperar a que la página se cargue completamente

''' Crear la carpeta de descarga si no existe '''

if not os.path.exists(download_folder):

os.makedirs(download_folder)

''' Descargar imágenes '''

images = driver.find_elements(By.TAG_NAME, 'img')

for idx, img in enumerate(images):

image_url = img.get_attribute('src')

if image_url:

save_path = os.path.join(download_folder, f'image_{idx + 1}.jpg')

print(f'Descargando {image_url} a {save_path}')

try:

download_file(image_url, save_path)

except Exception as e:

print(f'Error descargando {image_url}: {e}')

''' Descargar videos embebidos '''

download_embedded_video(driver, download_folder)

print(f'Todo el contenido multimedia ha sido descargado en {download_folder}')

''' URL del sitio web que deseas hacer scraping '''

base_url = ''

''' Carpeta donde se guardarán los archivos descargados '''

download_folder = ''

scrape_and_download(base_url, download_folder)

''' Cerrar el navegador '''

driver.quit()

El código anterior realiza web scraping a la página parametriza y toma toda la información referente a imagen y video, incluyendo la página de youtube, a su vez, almacenado la información en la ruta parametrizada del ordenador local, en caso que la carpeta no exista el automaticamente la crea.

# Prueba de Concepto:[](05_Rutina%20web%20scraping%20para%20multimedia.md)

Se parametriza:

URL: [https://www.amazon.com/-/es/Fossil-Neutra-cron%C3%B3grafo-inoxidable-aut%C3%A9ntico/dp/B074ZHN54C/ref=sr_1_6?__mk_es_US=%C3%85M%C3%85%C5%BD%C3%95%C3%91&crid=3AMPD2P696TTJ&dib=eyJ2IjoiMSJ9.d2ytm2kDaTcBPUJNout8WWxMTt3fDBAJpcdlPibtGfOPnBL0EbgoqjTvSudPOZBG3PfUXSUXT6-plbzvryeZIxvBuFUXa6CBhNcJmHWkgqimRjV1hqXSEBog6yE0R0yTMxYY4TJAaiRtJH8LZYWIRyDAf9lfamBi1wI3olt2SoI.mwvSwAHDn5S0lLowMR7AY27Kj8oRSqcqWgLDgXaIT7c&dib_tag=se&keywords=relojes%2Bswatch&psr=EY17&qid=1717777819&s=todays-deals&sprefix=relojes%2Bswatch%2Ctodays-deals%2C441&sr=1-6&th=1](https://www.amazon.com/-/es/Fossil-Neutra-cron%C3%B3grafo-inoxidable-aut%C3%A9ntico/dp/B074ZHN54C/ref=sr_1_6?__mk_es_US=%C3%85M%C3%85%C5%BD%C3%95%C3%91&crid=3AMPD2P696TTJ&dib=eyJ2IjoiMSJ9.d2ytm2kDaTcBPUJNout8WWxMTt3fDBAJpcdlPibtGfOPnBL0EbgoqjTvSudPOZBG3PfUXSUXT6-plbzvryeZIxvBuFUXa6CBhNcJmHWkgqimRjV1hqXSEBog6yE0R0yTMxYY4TJAaiRtJH8LZYWIRyDAf9lfamBi1wI3olt2SoI.mwvSwAHDn5S0lLowMR7AY27Kj8oRSqcqWgLDgXaIT7c&dib_tag=se&keywords=relojes%2Bswatch&psr=EY17&qid=1717777819&s=todays-deals&sprefix=relojes%2Bswatch%2Ctodays-deals%2C441&sr=1-6&th=1)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/web-scrapping-rout/PaginaAmazon.png)

Ruta y carpeta de descarga:
C:\media_downloads

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/fast-data/assets/guideline/web-scrapping-rout/CarpetaLocal.png)

# Consideraciones:[](05_Rutina%20web%20scraping%20para%20multimedia.md)

•   Verificar los términos de uso de los sitios web y asegurarse de cumplir con las leyes de copyright y protección de datos.
•   Respetar las políticas de robots.txt de los sitios web.
