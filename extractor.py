
from playwright.sync_api import sync_playwright
import json
from bs4 import BeautifulSoup
import datetime




fechaactual=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36 Accept-Language: en-US,en;q=0.9,es;q=0.8'
}
def extraer(url_extract):
    with sync_playwright() as playwright:
        navegador=playwright.chromium.launch(headless=False)
        pagina=navegador.new_page()
        pagina.goto(url_extract)
        pagina.wait_for_timeout(5000)
        html=pagina.content()
        navegador.close()
        sopa=BeautifulSoup(html, 'html.parser')
        contenedor=sopa.find_all('div', {'data-component-type': 's-search-result'})
        precios=[]
        tituloproducto=[]
        inventario=[]

        for producto in contenedor:
            class_name = producto.get('class', [])
            if "AdHolder" not in class_name:
                titulo=producto.find('h2', class_="a-size-base-plus a-spacing-none a-color-base a-text-normal")
                precio=producto.find('span', class_="a-price-whole")
                try:
                    precios.append(precio.text.strip())
                    tituloproducto.append(titulo.text.strip())
                except AttributeError:
                    precios.append('Precio no disponible')
                    tituloproducto.append('Titulo no disponible')
                    continue
        for precio,producto in zip(precios,tituloproducto):
            inventario.append({
                'precio': precio,
                'producto': producto,
                'fecha': fechaactual
            })
        with open('lista_items.json', 'w',encoding='utf-8') as archivo_json:
            json.dump(inventario, archivo_json,indent=4,ensure_ascii=False)
        
        return inventario
    


