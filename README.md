# Amazon Price Tracker Bot 🤖📊 (Versión Pro Max)

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![Playwright](https://img.shields.io/badge/Playwright-Web_Scraping-green.svg)](https://playwright.dev/)
[![SQLite](https://img.shields.io/badge/SQLite-Database-lightgrey.svg)](https://www.sqlite.org/)
[![Telegram API](https://img.shields.io/badge/Telegram_Bot-API-blue.svg)](https://core.telegram.org/bots)

*(English version below)*

## 🇪🇸 Descripción (Español)
Este proyecto es una herramienta robusta de **Arquitectura Maestro-Esclavo** que convierte a un Bot de Telegram en el Panel de Control central (UI) para automatizar la extracción de datos de Amazon.

Permite raspar (web scrape) páginas dinámicas mediante navegadores fantasmas, saltarse protecciones anti-bots y almacenar historiales de precios en bases de datos relacionales locales, todo esto recibiendo comandos interactivos directamente desde tu teléfono móvil.

### 📌 Características Principales
- **Extracción Dinámica (Playwright):** Renderiza JavaScript completo antes de la extracción para emular a un usuario real.
- **Micro-Bases de Datos (SQLite):** Genera e inserta datos automáticamente en archivos `.db` segmentados según el producto buscado.
- **Control Centralizado (Telebot):** Ejecución total desde el chat de Telegram sin interacción de consola manual.
- **Sistema de Consultas Rápidas:** Lee las bases de datos SQlite remotamente para emitir el "Top más barato" o "Top Premium" al instante.

### 🚀 Instalación y Uso

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/tu-usuario/amazon-tracker-bot.git
   cd amazon-tracker-bot
   ```

2. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```
   *(También asegúrate de ejecutar `playwright install` para descargar los navegadores base).*

3. **Configuración del Entorno (Variables Secretas):**
   - Crea un archivo `.env` en la raíz del proyecto.
   - Pega tu Token oficial obtenido mediante BotFather de Telegram:
     ```env
     TELEGRAM_TOKEN=tu_token_aqui_adentro
     ```

4. **Arrancar el Bot:**
   ```bash
   python bot_maestro.py
   ```

### 📱 Lista de Comandos del Bot
Envía estos comandos en tu chat de Telegram:
- `/help` o `/start`: Muestra el menú de ayuda interactiva.
- `/buscar <termino de busqueda>`: Activa el proceso silencioso de búsqueda y scraping en Amazon, y lo almacena localmente.
- `/baratos <cantidad> <producto>`: Realiza un Query `LIMIT X` ordenado de menor a mayor.
- `/caros <cantidad> <producto>`: Realiza un Query `LIMIT X` ordenado de mayor a menor.

---

## 🇬🇧 Description (English)
This project is a powerful **Master-Slave Architecture** tool that turns a Telegram Bot into a central Control Panel (UI) for automating data extraction from Amazon.

It scrapes dynamic pages using headless browsers, bypasses anti-bot measures, and stores price history in local relational databases. All backend processes are triggered seamlessly by sending interactive commands directly from your mobile phone.

### 📌 Key Features
- **Dynamic Extraction (Playwright):** Fully renders JavaScript before extraction to emulate real user behavior.
- **Micro-Databases (SQLite):** Automatically generates and populates isolated `.db` files based on the requested product.
- **Centralized UI (Telebot):** Total execution from Telegram chat with zero need for manual console interaction.
- **Instant Query System:** Remotely reads SQLite databases to issue "Cheapest Top" or "Premium Top" lists instantly via messages.

### 🚀 Installation and Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/amazon-tracker-bot.git
   cd amazon-tracker-bot
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   *(Also run `playwright install` to download browser binaries).*

3. **Environment Setup (Secret Variables):**
   - Create a `.env` file in the root folder.
   - Insert your official Telegram Token obtained via BotFather:
     ```env
     TELEGRAM_TOKEN=your_token_inside_here
     ```

4. **Start the Bot Server:**
   ```bash
   python bot_maestro.py
   ```

### 📱 Bot Command List
Send these commands in your Telegram chat:
- `/help` or `/start`: Displays the interactive help menu.
- `/buscar <search terms>`: Triggers an automatic Amazon search, scrapes the results, and stores them locally.
- `/baratos <limit> <product>`: Executes a `LIMIT X` SQL Query ordered ascendingly.
- `/caros <limit> <product>`: Executes a `LIMIT X` SQL Query ordered descendingly.
