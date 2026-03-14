import telebot
import sqlite3
import os
from extractor import extraer

from dotenv import load_dotenv
load_dotenv()

TOKEN = os.getenv("TELEGRAM_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['buscar'])
def comando_buscar(message):
    texto_usuario = message.text.split(" ", 1)
    if len(texto_usuario) < 2:
        bot.reply_to(message, "Por favor indicame qué buscar. Ejemplo: /buscar laptop msi")
        return
        
    terminos_busqueda = texto_usuario[1]
    tipo_producto = terminos_busqueda.replace(" ", "_")
    url_amazon = f"https://www.amazon.es/s?k={terminos_busqueda.replace(' ', '+')}"
    
    bot.reply_to(message, f"🕵️‍♂️ Generando URL y buscando '{terminos_busqueda}' en Amazon...\nPor favor espera unos 10 a 15 segundos.")
 
    try:
        inventario_extraido = extraer(url_amazon)
        conexion = sqlite3.connect(f"{tipo_producto}.db")
        
        cursor=conexion.cursor()

        comando_creacion_tabla = f'''
        CREATE TABLE IF NOT EXISTS {tipo_producto} (
            id INTEGER PRIMARY KEY AUTOINCREMENT, 
            fecha TEXT, 
            nombre TEXT, 
            precio REAL
        )
        '''
        cursor.execute(comando_creacion_tabla)
        comando_insertar = f'INSERT INTO {tipo_producto} (fecha, nombre, precio) VALUES (?, ?, ?)'
        
        for item in inventario_extraido:
            nombre = item['producto']
            fecha = item['fecha']
            try:
                precio = item['precio']
                if precio is not None and precio != "Precio no disponible":
                    precio_limpio = precio.replace(".", "").replace(",", ".")
                    precio = float(precio_limpio)
                else: 
                     precio = 0.0
            except ValueError:
                precio = 0.0

            cursor.execute(comando_insertar,(fecha,nombre,precio))
        conexion.commit()
        conexion.close()
        total=len(inventario_extraido)
        mensaje=f"Se han extraido {total} productos buscando '{terminos_busqueda}' y se han insertado en la base de datos {tipo_producto}.db"
        bot.reply_to(message, mensaje)
    except Exception as e:
        bot.reply_to(message, f"Error al extraer los datos: {e}")
# --- COMANDO PARA CONSULTAR LO MÁS BARATO ---
@bot.message_handler(commands=['baratos'])
def comando_baratos(message):
    texto_usuario = message.text.split()
    if len(texto_usuario) < 2:
        bot.reply_to(message, "Por favor indica qué producto buscar. Ejemplo: /baratos ram")
        return
    if texto_usuario[1].isdigit():
        numero_items=texto_usuario[1]
        tipo_producto = texto_usuario[2]
    else:
        numero_items=texto_usuario[2]
        tipo_producto = texto_usuario[1]
    
    if not os.path.exists(f"{tipo_producto}.db"):
        bot.reply_to(message, f"❌ Todavía no has extraido datos para '{tipo_producto}'. Usa /buscar primero.")
        return
        
    try:
        # 1. Nos conectamos a su Base de Datos
        conexion = sqlite3.connect(f"{tipo_producto}.db")
        cursor = conexion.cursor()
        
        # 2. Le pedimos a SQL el TOP 5 ordenado ascendente (ASC)
        comando = f"SELECT nombre, precio FROM {tipo_producto} WHERE precio > 0 ORDER BY precio ASC LIMIT {numero_items}"
        cursor.execute(comando)
        resultados = cursor.fetchall()
        conexion.close()
        
        # 3. Formateamos y enviamos
        if len(resultados) == 0:
            bot.reply_to(message, f"Base de datos {tipo_producto}.db vacía o no existe.")
            return
            
        texto_respuesta = f"📉 **TOP {numero_items} MÁS BARATOS ({tipo_producto.upper()}):**\n\n"
        for i, (nombre, precio) in enumerate(resultados):
            texto_respuesta += f"{i+1}. {nombre[:80]}...\n💰 Precio: {precio}€\n\n"
            
        bot.send_message(message.chat.id, texto_respuesta)
    except Exception as e:
        bot.reply_to(message, f"❌ Error leyendo la base de datos: {e}")

# --- COMANDO PARA CONSULTAR LO MÁS CARO ---
@bot.message_handler(commands=['caros'])
def comando_caros(message):
    texto_usuario = message.text.split()
    if len(texto_usuario) < 3:
        bot.reply_to(message, "Por favor indica qué producto buscar. Ejemplo: /caros numero_items producto")
        return
    if texto_usuario[1].isdigit():
        numero_items=texto_usuario[1]
        tipo_producto = texto_usuario[2]
    else:
        numero_items=texto_usuario[2]
        tipo_producto = texto_usuario[1]
    
    if not os.path.exists(f"{tipo_producto}.db"):
        bot.reply_to(message, f"❌ Todavía no has extraido datos para '{tipo_producto}'. Usa /buscar primero.")
        return
        
    try:
        conexion = sqlite3.connect(f"{tipo_producto}.db")
        cursor = conexion.cursor()
        
        # SQL TOP 5 ordenado descendente (DESC)
        comando = f"SELECT nombre, precio FROM {tipo_producto} ORDER BY precio DESC LIMIT {numero_items}"
        cursor.execute(comando)
        resultados = cursor.fetchall()
        conexion.close()
        
        if len(resultados) == 0:
            bot.reply_to(message, "Base de datos vacía.")
            return
            
        texto_respuesta = f"📈 **TOP {numero_items} MÁS CAROS ({tipo_producto.upper()}):**\n\n"
        for i, (nombre, precio) in enumerate(resultados):
            texto_respuesta += f"{i+1}. {nombre[:80]}...\n💰 Precio: {precio}€\n\n"
            
        bot.send_message(message.chat.id, texto_respuesta)
    except Exception as e:
        bot.reply_to(message, f"❌ Error leyendo la BBDD: {e}")

# --- COMANDO DE AYUDA ---
@bot.message_handler(commands=['help', 'ayuda', 'start'])
def comando_help(message):
    texto_ayuda = (
        "🤖 **Bienvenido al Bot Maestro de Extracción** 🤖\n\n"
        "Aquí tienes la lista de comandos disponibles:\n\n"
        "🔍 `/buscar <terminos>`\n"
        "Busca automáticamente el producto en Amazon, extrae sus datos y los guarda en una base de datos local.\n"
        "Ejemplo: `/buscar teclado mecanico`\n\n"
        "📉 `/baratos <producto>`\n"
        "Muestra el TOP N de los productos más baratos.\n"
        "Ejemplo: `/baratos teclado`\n\n"
        "📈 `/caros <producto>`\n"
        "Muestra el TOP N de los productos más caros.\n"
        "Ejemplo: `/caros teclado`\n\n"
        "¡Escríbeme uno de estos comandos para empezar a minar datos!"
    )
    bot.send_message(message.chat.id, texto_ayuda)

if __name__ == "__main__":
    bot.infinity_polling()