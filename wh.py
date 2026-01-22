"""
WA Sender Pro - WhatsApp Automation & AI Assistant
--------------------------------------------------
A professional tool for automated WhatsApp messaging, capable of sending
bulk messages, generating marketing content using AI (Groq), and handling
customer support queries securely.

Features:
- Bulk Messaging with Anti-Ban protection
- AI-powered Ad Generation & Customer Support (Groq/Qwen)
- Multi-language support (English/Spanish)
- Hardware-locked licensing system

Author: SourDev
License: Portfolio Project
"""

import time
import sys
import base64
import os
import threading
import json
import re
import hmac
import hashlib
import datetime
import random
import subprocess
import tkinter as tk
from tkinter import filedialog, simpledialog, messagebox

# Third-party libraries
import pandas as pd
import pyperclip
from groq import Groq
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import UnexpectedAlertPresentException, TimeoutException, NoSuchElementException
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

# Internal Modules
from src import config

# --- Global Configuration ---
WAIT_TIMEOUT = 30
WAIT_TIMEOUT_QR = 60

CODIGO_PAIS_BOLIVIA = "+591"  # Default Country Code
CONTACTS = []  # Dynamic contacts list

# --- Language Configuration ---
SETTINGS_FILE = "settings.json"
CURRENT_LANG = "es"

def load_settings():
    """Loads the application settings (language) from the JSON file."""
    global CURRENT_LANG
    if os.path.exists(SETTINGS_FILE):
        try:
            with open(SETTINGS_FILE, "r") as f:
                data = json.load(f)
                CURRENT_LANG = data.get("lang", "es")
        except: pass

def update_app_settings(lang):
    """Updates and persists the application settings."""
    global CURRENT_LANG
    CURRENT_LANG = lang
    try:
        with open(SETTINGS_FILE, "w") as f:
            json.dump({"lang": lang}, f)
    except: pass

def T(key):
    """Retrieves the translated string for the given key based on CURRENT_LANG."""
    return TRANSLATIONS.get(CURRENT_LANG, {}).get(key, key)

# Load settings on startup
load_settings()

TRANSLATIONS = {
    "es": {
        "app_title": "WA Sender Pro",
        "activation_title": "Activación de Software - WA Sender Pro",
        "activation_header": "🔐 Activación Requerida",
        "activation_protected": "Este software está protegido.",
        "activation_instruction": "Para continuar, necesitas una licencia válida vinculada a este equipo.",
        "machine_id_label": "Tu ID de Máquina",
        "copy_btn": "Copiar ID",
        "copied_btn": "¡Copiado!",
        "contact_provider": "Adquiere tu contraseña contactando al proveedor:",
        "license_label": "Ingresa tu Clave de Licencia:",
        "activate_btn": "ACTIVAR SOFTWARE",
        "warning_title": "Atención",
        "warning_no_key": "Por favor ingresa una clave.",
        "success_title": "¡Activado!",
        "success_msg": "Licencia activada correctamente.",
        "error_title": "Error",
        "invalid_key_prefix": "Clave inválida:",
        "tab_msg": "Mensaje",
        "tab_contacts": "Contactos",
        "tab_config": "Config",
        "label_msg": "Mensaje de Texto",
        "placeholder_msg": "Escribe tu mensaje aquí... Hola {nombre}",
        "btn_ad": "Redactar Anuncio",
        "btn_humanize": "Humanizar",
        "label_media": "Multimedia",
        "btn_select_file": "Seleccionar Archivo",
        "no_file": "Ningún archivo seleccionado",
        "btn_start": "INICIAR CAMPAÑA",
        "btn_import": "Importar Excel/CSV",
        "label_list": "Lista de Números",
        "label_limit": "Límite de Envíos (Batch)",
        "label_antispam": "🛡️ Modo Anti-Spam",
        "antispam_title": "Variar mensajes automáticamente",
        "antispam_desc": "Cambia ligeramente cada mensaje para evitar detección de spam",
        "label_testing": "🧪 Modo Testing",
        "testing_label": "Mensajes por contacto (testing anti-spam)",
        "testing_desc": "💡 Útil para probar que cada mensaje se varía correctamente",
        "advanced_options": "OPCIONES AVANZADAS",
        "label_country": "Código de País (Default)",
        "label_delay": "Smart Delay (Segundos)",
        "label_timeouts": "Timeouts (Segundos)",
        "label_conn": "Conexión",
        "label_qr": "QR Scan",
        "log_ready": "> Sistema listo para operar.",
        "log_dev": "Desarrollado por SourDev",
        "ad_modal_title": "Sour AI Generator",
        "ad_label": "Describe tu producto o servicio",
        "ad_placeholder": "Ej: Zapatillas deportivas para correr, oferta 2x1...",
        "btn_generate": "✨ Generar Anuncio",
        "support_modal_title": "Sour AI Support",
        "chat_placeholder": "Escribe tu duda...",
        "chat_welcome": "Hola, soy Sour AI. ¿En qué puedo ayudarte?",
        "lang_label": "Idioma / Language",
        "alert_reload": "El cambio de idioma reiniciará la interfaz. ¿Continuar?",
        "status_requesting": "Solicitando: ",
        "status_contacts_loaded": "alert_contacts_loaded", # Special case for interpolation
        "status_file_ready": "📷 Archivo listo",
        "status_msg_updated": "✨ Mensaje actualizado",
        "status_ad_generated": "✨ Anuncio generado",
        "status_no_contacts": "❌ Error: Lista de contactos vacía",
        "status_no_msg_file": "❌ Error: Mensaje o archivo requeridos",
        "status_starting": "🚀 Iniciando campaña...",
        "status_nothing_imported": "⚠ Nada importado",
        "status_selection_cancelled": "⚠ Selección cancelada",
        "status_generating": "🤖 Generando...",
        "status_humanizing": "🤖 Humanizando mensaje...",
        "status_error_humanizing": "❌ Error humanizando",
        "status_no_msg_humanize": "⚠ No hay mensaje para humanizar",
        "status_campaign_finished": "✨ Campaña Finalizada",
        "status_sending_batch": "🚀 Enviando {count} mensaje(s) a cada uno de {total} números (Total: {total_msgs} envíos)...",
    },
    "en": {
        "app_title": "WA Sender Pro",
        "activation_title": "Software Activation - WA Sender Pro",
        "activation_header": "🔐 Activation Required",
        "activation_protected": "This software is protected.",
        "activation_instruction": "To continue, you need a valid license linked to this machine.",
        "machine_id_label": "Your Machine ID",
        "copy_btn": "Copy ID",
        "copied_btn": "Copied!",
        "contact_provider": "Get your password by contacting the provider:",
        "license_label": "Enter your License Key:",
        "activate_btn": "ACTIVATE SOFTWARE",
        "warning_title": "Attention",
        "warning_no_key": "Please enter a key.",
        "success_title": "Activated!",
        "success_msg": "License activated successfully.",
        "error_title": "Error",
        "invalid_key_prefix": "Invalid key:",
        "tab_msg": "Message",
        "tab_contacts": "Contacts",
        "tab_config": "Config",
        "label_msg": "Text Message",
        "placeholder_msg": "Type your message here... Hello {name}",
        "btn_ad": "Write Ad",
        "btn_humanize": "Humanize",
        "label_media": "Multimedia",
        "btn_select_file": "Select File",
        "no_file": "No file selected",
        "btn_start": "START CAMPAIGN",
        "btn_import": "Import Excel/CSV",
        "label_list": "Number List",
        "label_limit": "Send Limit (Batch)",
        "label_antispam": "🛡️ Anti-Spam Mode",
        "antispam_title": "Vary messages automatically",
        "antispam_desc": "Slightly changes each message to avoid spam detection",
        "label_testing": "🧪 Testing Mode",
        "testing_label": "Messages per contact (anti-spam testing)",
        "testing_desc": "💡 Useful to test that each message varies correctly",
        "advanced_options": "ADVANCED OPTIONS",
        "label_country": "Country Code (Default)",
        "label_delay": "Smart Delay (Seconds)",
        "label_timeouts": "Timeouts (Seconds)",
        "label_conn": "Connection",
        "label_qr": "QR Scan",
        "log_ready": "> System ready to operate.",
        "log_dev": "Developed by SourDev",
        "ad_modal_title": "Sour AI Generator",
        "ad_label": "Describe your product or service",
        "ad_placeholder": "Ex: Running sneakers, 2x1 offer...",
        "btn_generate": "✨ Generate Ad",
        "support_modal_title": "Sour AI Support",
        "chat_placeholder": "Type your question...",
        "chat_welcome": "Hello, I am Sour AI. How can I help you?",
        "lang_label": "Language / Idioma",
        "alert_reload": "Changing language will reload the interface. Continue?",
        "status_requesting": "Requesting: ",
        "status_contacts_loaded": "alert_contacts_loaded",
        "status_file_ready": "📷 File ready",
        "status_msg_updated": "✨ Message updated",
        "status_ad_generated": "✨ Ad generated",
        "status_no_contacts": "❌ Error: Contact list empty",
        "status_no_msg_file": "❌ Error: Message or file required",
        "status_starting": "🚀 Starting campaign...",
        "status_nothing_imported": "⚠ Nothing imported",
        "status_selection_cancelled": "⚠ Selection cancelled",
        "status_generating": "🤖 Generating...",
        "status_humanizing": "🤖 Humanizing message...",
        "status_error_humanizing": "❌ Error humanizing",
        "status_no_msg_humanize": "⚠ No message to humanize",
        "status_campaign_finished": "✨ Campaign Finished",
        "status_sending_batch": "🚀 Sending {count} message(s) to each of {total} numbers (Total: {total_msgs} sends)...",
    }
}

def load_settings():
    global CURRENT_LANG
    if os.path.exists(SETTINGS_FILE):
        try:
            with open(SETTINGS_FILE, "r") as f:
                data = json.load(f)
                CURRENT_LANG = data.get("language", "es")
        except: pass

def save_settings():
    try:
        with open(SETTINGS_FILE, "w") as f:
            json.dump({"language": CURRENT_LANG}, f)
    except: pass

def T(key):
    return TRANSLATIONS.get(CURRENT_LANG, TRANSLATIONS["es"]).get(key, key)


# --- Groq AI Configuration ---
GROQ_API_KEY = config.GROQ_API_KEY
GROQ_MODEL = config.GROQ_MODEL

# AI Behavior Control
AI_MARKETING_MODE = False
AI_ANTISPAM_MODE = True
TARGET_PRODUCT = "Women's Clothing"

class GroqBot:
    """
    Handles interactions with the Groq AI API for ad generation and support chat.
    Uses the Qwen model for high-performance text generation.
    """
    def __init__(self, api_key):
        """Initializes the Groq client and verifies connection."""
        self.api_key = api_key
        self.client = None
        self.available = False
        self.model_name = GROQ_MODEL
        
        if not api_key or "YOUR_API_KEY" in api_key:
            print("[AI] ⚠ API Key not configured. AI features disabled.")
            return

        try:
            self.client = Groq(api_key=self.api_key)
            # Simple connection test
            self.client.models.list()
            self.available = True
            print(f"[AI] ✅ Groq AI ({self.model_name}) connected and ready.")
        except Exception as e:
            print(f"[AI] ❌ Connection Error: {e}")
            self.available = False

    def _generate(self, prompt, system_msg="You are a helpful assistant."):
        """Internal method to call Groq API and sanitize output."""
        if not self.available: return None
        try:
            completion = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": system_msg},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.6,
                max_completion_tokens=4096,
                top_p=0.95,
                stream=False
            )
            content = completion.choices[0].message.content.strip()
            
            # Clean internal thought blocks <think>...</think>
            if "<think>" in content:
                content = re.sub(r'<think>.*?</think>', '', content, flags=re.DOTALL).strip()
            
            return content
        except Exception as e:
            print(f"[AI] Generation Error: {e}")
            return None

    def create_ad(self, product):
        """Generates a persuasive marketing copy using the 'Sour AI' persona."""
        if not self.available: return None
        
        system_msg = "Act as 'Sour AI', a digital marketing expert. Generate only the final WhatsApp message text."
        prompt = f"""
        Task: Create a sales message for WhatsApp about: {product}.
        
        WHATSAPP FORMATTING RULES (CRITICAL):
        - Bold: Use *single asterisks* (*text*).
        - Italics: Use _underscores_ (_text_).
        - Strikethrough: Use ~tilde~ (~text~).
        - Lists: Use hyphens (-) or asterisks at start of line.
        
        STYLE RULES:
        1. Visual Structure: Use bullet points and spacing.
        2. Tone: Friendly, professional, enthusiastic.
        3. Emojis: Use relevant emojis.
        4. Call to Action: End with a clear question or invite.
        5. Identity: Do NOT mention being an AI.
        """
        return self._generate(prompt, system_msg)

    def support_chat(self, question):
        """Answers support queries using the provided context file."""
        if not self.available: return "Sorry, Sour AI is currently unavailable."
        
        try:
            context_path = os.path.join(os.path.dirname(__file__), "src", "context.txt")
            if os.path.exists(context_path):
                with open(context_path, "r", encoding="utf-8") as f:
                    context = f.read()
            else:
                context = "No context information available."

            system_msg = f"You are 'Sour AI', the support assistant for WA Sender Pro. Use the context below to answer. If unsure, admit it politely.\n\nCONTEXT:\n{context}"
            return self._generate(question, system_msg) or "Error processing response."
        except Exception as e:
            print(f"[AI] Chat Error: {e}")
            return "An error occurred processing your query."

    def humanize_message(self, base_message):
        """Rewrites a message to add variation and avoid spam detection."""
        if not self.available: return base_message
        
        system_msg = "You are an expert at paraphrasing text while preserving WhatsApp formatting."
        prompt = f"""Rewrite the following WhatsApp message slightly (synonyms, order, emojis) but keep the EXACT meaning and formatting (*bold*, _italics_).
        
        Original Message:
        {base_message}
        
        Return ONLY the rewritten message:"""
        
        res = self._generate(prompt, system_msg)
        return res if res else base_message

# --- LICENSE CONFIG ---
SECRET_KEY = config.SECRET_KEY
LICENSE_FILE = "license.key"

# --- Hardware Lock & Licensing Functions ---
def get_machine_id():
    """Retrieves unique hardware ID (Motherboard UUID) to lock the license."""
    try:
        # Try getting Motherboard UUID
        cmd = 'wmic csproduct get uuid'
        uuid = subprocess.check_output(cmd, shell=True).decode().split('\n')[1].strip()
        if uuid:
            return uuid
    except: pass
    
    try:
        # Fallback: C Drive Serial
        cmd = 'vol c:'
        output = subprocess.check_output(cmd, shell=True).decode().split('\n')
        for line in output:
            if "Serial Number" in line or "Número de serie" in line:
                return line.split()[-1].strip()
    except: pass
    
    return "UNKNOWN_MACHINE_ID"

def validate_license_key(machine_id, input_key):
    """Validates the license key: YYYYMMDD-SIGNATURE"""
    try:
        if "-" not in input_key: return False, "Invalid Format"
        
        date_compact, signature = input_key.split("-")
        
        # Reconstruct date YYYY-MM-DD
        if len(date_compact) != 8: return False, "Invalid Date"
        expiration_str = f"{date_compact[:4]}-{date_compact[4:6]}-{date_compact[6:]}"
        
        # Check expiration
        exp_date = datetime.datetime.strptime(expiration_str, "%Y-%m-%d")
        if datetime.datetime.now() > exp_date:
            return False, f"Expired on {expiration_str}"
            
        # Verify signature
        payload = f"{machine_id}|{expiration_str}"
        expected_sig = hmac.new(SECRET_KEY, payload.encode(), hashlib.sha256).hexdigest()[:16].upper()
        
        if signature.upper() == expected_sig:
            return True, f"Valid until {expiration_str}"
        else:
            return False, "Invalid Key for this machine"
            
    except Exception as e:
        return False, f"Validation Error: {e}"

def show_activation_ui(machine_id):
    """Displays the activation window (Bootstrap/Modern UI style)."""
    root = tk.Tk()
    root.title(T("activation_title"))
    
    # Window Config
    width = 500
    height = 550
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width - width) // 2
    y = (screen_height - height) // 2
    root.geometry(f"{width}x{height}+{x}+{y}")
    root.configure(bg="#f0f2f5")
    root.resizable(False, False)
    
    # Styles
    font_title = ("Segoe UI", 16, "bold")
    font_label = ("Segoe UI", 10)
    font_bold = ("Segoe UI", 10, "bold")
    bg_color = "#f0f2f5"
    primary_color = "#00a884"
    
    # --- Header ---
    header_frame = tk.Frame(root, bg=primary_color, height=70)
    header_frame.pack(fill="x")
    header_frame.pack_propagate(False) 
    
    tk.Label(header_frame, text=T("activation_header"), font=("Segoe UI", 15, "bold"), bg=primary_color, fg="white").place(relx=0.5, rely=0.5, anchor="center")
    
    # --- Content ---
    content_frame = tk.Frame(root, bg=bg_color, padx=25, pady=20)
    content_frame.pack(fill="both", expand=True)
    
    tk.Label(content_frame, text=T("activation_protected"), font=font_bold, bg=bg_color, fg="#111b21").pack(pady=(0, 5))
    tk.Label(content_frame, text=T("activation_instruction"), font=font_label, bg=bg_color, fg="#54656f", wraplength=400, justify="center").pack(pady=(0, 15))
    
    # --- Machine ID Box ---
    id_frame = tk.LabelFrame(content_frame, text=T("machine_id_label"), font=("Segoe UI", 9, "bold"), bg=bg_color, fg="#54656f", padx=10, pady=10)
    id_frame.pack(fill="x", pady=5)
    
    entry_id = tk.Entry(id_frame, font=("Consolas", 11), justify="center", bd=1, relief="solid", fg="#111b21")
    entry_id.pack(fill="x", padx=5, pady=(0, 10), ipady=3)
    entry_id.insert(0, machine_id)
    entry_id.config(state="readonly")
    
    def copy_id():
        pyperclip.copy(machine_id)
        btn_copy.config(text=T("copied_btn"), bg="#d1fae5", fg="#0b4f30")
        root.after(2000, lambda: btn_copy.config(text=T("copy_btn"), bg="#e9edef", fg="#111b21"))
        
    btn_copy = tk.Button(id_frame, text=T("copy_btn"), command=copy_id, bg="#e9edef", relief="flat", cursor="hand2", font=("Segoe UI", 9))
    btn_copy.pack(fill="x", padx=40)
    
    # --- Contact Info ---
    tk.Label(content_frame, text=T("contact_provider"), font=font_label, bg=bg_color, fg="#54656f").pack(pady=(20, 5))
    
    contact_frame = tk.Frame(content_frame, bg="#dcf8c6", padx=10, pady=5, relief="solid", bd=1)
    contact_frame.pack(pady=5)
    tk.Label(contact_frame, text="📞 +591 68079141", font=("Segoe UI", 16, "bold"), fg="#075e54", bg="#dcf8c6").pack()
    
    # --- License Input ---
    tk.Label(content_frame, text=T("license_label"), font=font_bold, bg=bg_color, fg="#111b21").pack(pady=(20, 5))
    entry_key = tk.Entry(content_frame, font=("Consolas", 12), justify="center", bd=1, relief="solid")
    entry_key.pack(fill="x", padx=20, ipady=5)
    
    result_var = {"success": False}
    
    def activate():
        key = entry_key.get().strip()
        if not key:
            messagebox.showwarning(T("warning_title"), T("warning_no_key"), parent=root)
            return
            
        is_valid, msg = validate_license_key(machine_id, key)
        if is_valid:
            with open(LICENSE_FILE, "w") as f:
                f.write(key)
            messagebox.showinfo(T("success_title"), f"{T('success_msg')}\n{msg}", parent=root)
            result_var["success"] = True
            root.destroy()
        else:
            messagebox.showerror(T("error_title"), f"{T('invalid_key_prefix')}\n{msg}", parent=root)
            
    btn_activate = tk.Button(content_frame, text=T("activate_btn"), command=activate, bg=primary_color, fg="white", font=("Segoe UI", 11, "bold"), relief="flat", cursor="hand2")
    btn_activate.pack(fill="x", padx=20, pady=25, ipady=8)
    
    root.mainloop()
    
    if not result_var["success"]:
        sys.exit()
    return True

def check_license():
    """Checks for valid license on startup. Exits if invalid."""
    machine_id = get_machine_id()
    
    # 1. Try reading saved license
    if os.path.exists(LICENSE_FILE):
        try:
            with open(LICENSE_FILE, "r") as f:
                saved_key = f.read().strip()
            
            is_valid, msg = validate_license_key(machine_id, saved_key)
            if is_valid:
                print(f"[LICENSE] {msg}")
                return True
            else:
                print(f"[LICENSE] Error: {msg}")
        except: pass
    
    # 2. Show UI if invalid
    return show_activation_ui(machine_id)





# --- JS Injection Script ---
def generate_dashboard_script():
    """Generates the JavaScript code to inject the dashboard UI into WhatsApp Web."""
    
    # Preparar textos traducidos para insertar en JS
    txt = lambda k: T(k).replace("'", "\\'")  # Helper para escapar comillas simples de JS
    
    script = f"""
(function() {{
    if (document.getElementById('sidebar_masivo')) return;

    // --- 1. Inyectar Estilos CSS Modernos (Overlay & Animaciones) ---
    const style = document.createElement('style');
    style.innerHTML = `
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap');
        
        /* Icons */
        .icon {{ width: 16px; height: 16px; fill: currentColor; }}
        .icon-lg {{ width: 24px; height: 24px; fill: currentColor; }}
        
        /* Toggle Button */
        #toggle_sidebar_btn {{
            position: fixed;
            top: 50%;
            right: 0;
            transform: translateY(-50%);
            background: linear-gradient(135deg, #00a884 0%, #008f6f 100%);
            color: white;
            width: 40px;
            height: 50px;
            border-radius: 8px 0 0 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            z-index: 100000;
            box-shadow: -2px 2px 10px rgba(0,0,0,0.3);
            transition: right 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
            font-size: 20px;
        }}
        #toggle_sidebar_btn:hover {{ width: 50px; }}
        
        /* Sidebar Container */
        #sidebar_masivo {{
            font-family: 'Inter', sans-serif;
            position: fixed;
            top: 0;
            right: -440px;
            width: 420px;
            height: 100%;
            background: rgba(17, 27, 33, 0.95);
            backdrop-filter: blur(10px);
            border-left: 1px solid rgba(255,255,255,0.1);
            z-index: 99999;
            display: flex;
            flex-direction: column;
            box-shadow: -10px 0 30px rgba(0,0,0,0.5);
            color: #e9edef;
            transition: right 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
        }}
        #sidebar_masivo.open {{ right: 0; }}
        
        /* Header */
        .sidebar-header {{
            padding: 20px;
            background: linear-gradient(135deg, rgba(0, 168, 132, 0.9) 0%, rgba(0, 143, 111, 0.9) 100%);
            display: flex;
            align-items: center;
            justify-content: space-between;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        }}
        .sidebar-title {{
            font-size: 18px;
            font-weight: 600;
            color: white;
            display: flex;
            align-items: center;
            gap: 10px;
            text-shadow: 0 1px 2px rgba(0,0,0,0.2);
        }}
        
        /* Tabs */
        .tabs-container {{
            display: flex;
            background: rgba(32, 44, 51, 0.8);
            padding: 8px;
            gap: 8px;
        }}
        .tab-btn {{
            flex: 1;
            background: transparent;
            color: #8696a0;
            border: none;
            padding: 10px;
            cursor: pointer;
            font-size: 13px;
            font-weight: 500;
            border-radius: 8px;
            transition: all 0.3s;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 6px;
        }}
        .tab-btn:hover {{ background: rgba(255,255,255,0.05); color: #e9edef; }}
        .tab-btn.active {{
            background: rgba(42, 57, 66, 0.9);
            color: #00a884;
            box-shadow: 0 2px 8px rgba(0,0,0,0.2);
        }}
        
        /* Panels */
        .panels-container {{
            flex: 1;
            overflow-y: auto;
            padding: 20px;
            display: flex;
            flex-direction: column;
            gap: 20px;
        }}
        .panel-content {{
            display: none;
            flex-direction: column;
            gap: 15px;
            animation: slideIn 0.4s ease;
        }}
        @keyframes slideIn {{
            from {{ opacity: 0; transform: translateX(20px); }}
            to {{ opacity: 1; transform: translateX(0); }}
        }}
        
        /* Form Elements */
        .form-group {{ display: flex; flex-direction: column; gap: 8px; }}
        .form-label {{
            font-size: 12px;
            color: #00a884;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.8px;
        }}
        .custom-input, .custom-textarea {{
            width: 100%;
            background: rgba(42, 57, 66, 0.6);
            color: #d1d7db;
            border: 1px solid rgba(134, 150, 160, 0.3);
            border-radius: 10px;
            padding: 12px;
            font-family: inherit;
            font-size: 14px;
            transition: all 0.3s;
            box-sizing: border-box;
            backdrop-filter: blur(5px);
        }}
        .custom-input:focus, .custom-textarea:focus {{
            border-color: #00a884;
            background: rgba(42, 57, 66, 0.9);
            outline: none;
            box-shadow: 0 0 0 3px rgba(0, 168, 132, 0.15);
        }}
        .custom-textarea {{ resize: vertical; min-height: 100px; }}
        
        /* Buttons */
        .btn {{
            width: 100%;
            padding: 12px 16px;
            border: none;
            border-radius: 10px;
            cursor: pointer;
            font-weight: 600;
            font-size: 13px;
            transition: all 0.3s;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}
        .btn span {{
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }}
        .btn-primary {{
            background: linear-gradient(90deg, #00a884 0%, #008f6f 100%);
            color: white;
            box-shadow: 0 4px 15px rgba(0, 168, 132, 0.4);
        }}
        .btn-primary:hover {{ transform: translateY(-2px); box-shadow: 0 6px 20px rgba(0, 168, 132, 0.5); }}
        
        .btn-secondary {{
            background: rgba(255, 255, 255, 0.05);
            border: 1px dashed rgba(134, 150, 160, 0.5);
            color: #e9edef;
        }}
        .btn-secondary:hover {{ border-color: #00a884; color: #00a884; background: rgba(0, 168, 132, 0.1); }}

        .btn-ai {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            box-shadow: 0 4px 15px rgba(118, 75, 162, 0.4);
        }}
        .btn-ai:hover {{ transform: translateY(-2px); box-shadow: 0 6px 20px rgba(118, 75, 162, 0.6); }}
        
        .btn-human {{
            background: linear-gradient(135deg, #f6d365 0%, #fda085 100%);
            color: #5d4037;
            box-shadow: 0 4px 15px rgba(253, 160, 133, 0.4);
        }}
        .btn-human:hover {{ transform: translateY(-2px); box-shadow: 0 6px 20px rgba(253, 160, 133, 0.6); }}
        
        /* Modals */
        .modal-overlay {{
            position: fixed;
            top: 0; left: 0; width: 100%; height: 100%;
            background: rgba(0,0,0,0.7);
            backdrop-filter: blur(5px);
            z-index: 200000;
            display: none;
            align-items: center;
            justify-content: center;
            opacity: 0;
            transition: opacity 0.3s;
        }}
        .modal-overlay.active {{ display: flex; opacity: 1; }}
        
        .modal-content {{
            background: #111b21;
            width: 90%; max-width: 500px;
            border-radius: 16px;
            box-shadow: 0 20px 50px rgba(0,0,0,0.5);
            border: 1px solid rgba(255,255,255,0.1);
            overflow: hidden;
            transform: scale(0.9);
            transition: transform 0.3s;
        }}
        .modal-overlay.active .modal-content {{ transform: scale(1); }}
        
        .modal-header {{
            padding: 20px;
            background: #202c33;
            display: flex;
            align-items: center;
            justify-content: space-between;
            border-bottom: 1px solid rgba(255,255,255,0.05);
        }}
        .modal-title {{ font-size: 16px; font-weight: 600; color: #e9edef; display: flex; align-items: center; gap: 10px; }}
        .modal-close {{ background: none; border: none; color: #8696a0; cursor: pointer; font-size: 20px; }}
        .modal-close:hover {{ color: #ff5f5f; }}
        
        .modal-body {{ padding: 20px; }}
        
        /* Chat UI */
        .chat-history {{
            height: 300px;
            overflow-y: auto;
            background: #0b141a;
            padding: 15px;
            border-radius: 8px;
            margin-bottom: 15px;
            display: flex;
            flex-direction: column;
            gap: 10px;
        }}
        .chat-msg {{
            max-width: 80%;
            padding: 10px 14px;
            border-radius: 12px;
            font-size: 13px;
            line-height: 1.4;
        }}
        .chat-msg.user {{ align-self: flex-end; background: #005c4b; color: #e9edef; border-bottom-right-radius: 2px; }}
        .chat-msg.bot {{ align-self: flex-start; background: #202c33; color: #e9edef; border-bottom-left-radius: 2px; }}
        
        .chat-input-area {{ display: flex; gap: 10px; }}
        
        /* Log */
        .log-container {{
            height: 160px;
            background: rgba(11, 20, 26, 0.95);
            border-top: 1px solid rgba(255,255,255,0.1);
            padding: 15px;
            overflow-y: auto;
            font-family: 'Consolas', monospace;
            font-size: 11px;
            color: #00a884;
        }}
        .log-entry {{ margin-bottom: 6px; border-bottom: 1px solid rgba(255,255,255,0.05); padding-bottom: 4px; }}
        .log-entry.error {{ color: #ff5f5f; }}
        .log-entry.success {{ color: #00e676; }}
        .log-entry.info {{ color: #8696a0; }}
        
        ::-webkit-scrollbar {{ width: 6px; }}
        ::-webkit-scrollbar-track {{ background: transparent; }}
        ::-webkit-scrollbar-thumb {{ background: rgba(255,255,255,0.1); border-radius: 3px; }}
        ::-webkit-scrollbar-thumb:hover {{ background: rgba(255,255,255,0.2); }}
    `;
    document.head.appendChild(style);


    // --- 2. Crear Toggle Button ---
    const toggleBtn = document.createElement('div');
    toggleBtn.id = 'toggle_sidebar_btn';
    toggleBtn.innerHTML = '<svg class="icon-lg" viewBox="0 0 24 24"><path d="M15.41 7.41L14 6l-6 6 6 6 1.41-1.41L10.83 12z"/></svg>';
    document.body.appendChild(toggleBtn);

    // --- 3. Crear Sidebar ---
    const sidebar = document.createElement('div');
    sidebar.id = 'sidebar_masivo';
    sidebar.innerHTML = `
        <div class="sidebar-header">
            <div class="sidebar-title">__APP_LOGO__ {txt('app_title')}</div>
            <div style="display: flex; gap: 10px; align-items: center;">
                <button id="btn_open_chat" title="Chat con Sour AI" style="background: rgba(255,255,255,0.1); border: none; color: white; border-radius: 50%; width: 32px; height: 32px; cursor: pointer; display: flex; align-items: center; justify-content: center; transition: background 0.3s;">
                    <svg class="icon" viewBox="0 0 24 24"><path d="M20 2H4c-1.1 0-2 .9-2 2v18l4-4h14c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2zm0 14H6l-2 2V4h16v12z"/></svg>
                </button>
            </div>
        </div>
        
        <div class="tabs-container">
            <button id="tab_msg" class="tab-btn active" data-target="panel_mensaje">
                <svg class="icon" viewBox="0 0 24 24"><path d="M20 2H4c-1.1 0-1.99.9-1.99 2L2 22l4-4h14c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2zM6 9h12v2H6V9zm8 5H6v-2h8v2zm4-6H6V6h12v2z"/></svg> {txt('tab_msg')}
            </button>
            <button id="tab_contacts" class="tab-btn" data-target="panel_contactos">
                <svg class="icon" viewBox="0 0 24 24"><path d="M16 11c1.66 0 2.99-1.34 2.99-3S17.66 5 16 5c-1.66 0-3 1.34-3 3s1.34 3 3 3zm-8 0c1.66 0 2.99-1.34 2.99-3S9.66 5 8 5C6.34 5 5 6.34 5 8s1.34 3 3 3zm0 2c-2.33 0-7 1.17-7 3.5V19h14v-2.5c0-2.33-4.67-3.5-7-3.5zm8 0c-.29 0-.62.02-.97.05 1.16.84 1.97 1.97 1.97 3.45V19h6v-2.5c0-2.33-4.67-3.5-7-3.5z"/></svg> {txt('tab_contacts')}
            </button>
            <button id="tab_config" class="tab-btn" data-target="panel_config">
                <svg class="icon" viewBox="0 0 24 24"><path d="M19.14 12.94c.04-.3.06-.61.06-.94 0-.32-.02-.64-.07-.94l2.03-1.58c.18-.14.23-.41.12-.61l-1.92-3.32c-.12-.22-.37-.29-.59-.22l-2.39.96c-.5-.38-1.03-.7-1.62-.94l-.36-2.54c-.04-.24-.24-.41-.48-.41h-3.84c-.24 0-.43.17-.47.41l-.36 2.54c-.59.24-1.13.57-1.62.94l-2.39-.96c-.22-.08-.47 0-.59.22L2.74 8.87c-.12.21-.08.47.12.61l2.03 1.58c-.05.3-.09.63-.09.94s.02.64.07.94l-2.03 1.58c-.18.14-.23.41-.12.61l1.92 3.32c.12.22.37.29.59.22l2.39-.96c.5.38 1.03.7 1.62.94l.36 2.54c.05.24.24.41.48.41h3.84c.24 0 .44-.17.47-.41l.36-2.54c.59-.24 1.13-.58 1.62-.94l2.39.96c.22.08.47 0 .59-.22l1.92-3.32c.12-.22.07-.47-.12-.61l-2.01-1.58zM12 15.6c-1.98 0-3.6-1.62-3.6-3.6s1.62-3.6 3.6-3.6 3.6 1.62 3.6 3.6-1.62 3.6-3.6 3.6z"/></svg> {txt('tab_config')}
            </button>
        </div>
        
        <div class="panels-container">
            <!-- Panel Mensaje -->
            <div id="panel_mensaje" class="panel-content" style="display: flex;">
                <div class="form-group">
                    <label class="form-label">{txt('label_msg')}</label>
                    <textarea id="msg_input" class="custom-textarea" placeholder="{txt('placeholder_msg')}"></textarea>
                    
                    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 8px;">
                        <button id="btn_open_ad_modal" class="btn btn-ai">
                            <svg class="icon" viewBox="0 0 24 24" style="margin-right:5px"><path d="M7.5 5.6L10 7 8.6 4.5 10 2 7.5 3.4 5 2l1.4 2.5L5 7zm12 9.8L17 13l-2.5 2.4L17 18l2.5-2.6L22 18l-2.5-2.6L22 13zM11 10c0-3.31 2.69-6 6-6s6 2.69 6 6-2.69 6-6 6-6-2.69-6-6zm-8 11h8v-2H3v2z"/></svg> 
                            <span>{txt('btn_ad')}</span>
                        </button>
                        <button id="btn_humanize" class="btn btn-human">
                            <svg class="icon" viewBox="0 0 24 24" style="margin-right:5px"><path d="M9 11.75c-.69 0-1.25.56-1.25 1.25s.56 1.25 1.25 1.25 1.25-.56 1.25-1.25-.56-1.25-1.25-1.25zm6 0c-.69 0-1.25.56-1.25 1.25s.56 1.25 1.25 1.25 1.25-.56 1.25-1.25-.56-1.25-1.25-1.25zM12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 18c-4.41 0-8-3.59-8-8 0-.29.02-.58.05-.86 2.36-1.05 4.23-2.98 5.21-5.37C11.07 8.33 14.05 10 17.42 10c.78 0 1.53-.09 2.25-.26.21 1.01.33 2.05.33 3.1 0 4.41-3.59 8-8 8z"/></svg> 
                            <span>{txt('btn_humanize')}</span>
                        </button>
                    </div>
                </div>
                
                <div class="form-group">
                    <label class="form-label">{txt('label_media')}</label>
                    <button id="btn_select_file" class="btn btn-secondary">
                        <svg class="icon" viewBox="0 0 24 24" style="margin-right:5px"><path d="M21 19V5c0-1.1-.9-2-2-2H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2zM8.5 13.5l2.5 3.01L14.5 12l4.5 6H5l3.5-4.5z"/></svg> {txt('btn_select_file')}
                    </button>
                    <div class="file-display">
                        <svg class="icon" viewBox="0 0 24 24"><path d="M16.5 6v11.5c0 2.21-1.79 4-4 4s-4-1.79-4-4V5c0-1.38 1.12-2.5 2.5-2.5s2.5 1.12 2.5 2.5v10.5c0 .55-.45 1-1 1s-1-.45-1-1V6H10v9.5c0 1.38 1.12 2.5 2.5 2.5s2.5-1.12 2.5-2.5V5c0-2.21-1.79-4-4-4S7 2.79 7 5v12.5c0 3.04 2.46 5.5 5.5 5.5s5.5-2.46 5.5-5.5V6h-1.5z"/></svg>
                        <input id="img_path_input" type="text" placeholder="{txt('no_file')}" readonly style="background:transparent; border:none; color:inherit; width:100%; outline:none;">
                    </div>
                </div>
                
                <div style="flex:1"></div>
                
                <button id="btn_start" class="btn btn-primary">
                    <svg class="icon" viewBox="0 0 24 24" style="margin-right:5px"><path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/></svg> {txt('btn_start')}
                </button>
            </div>
            
            <!-- Panel Contactos -->
            <div id="panel_contactos" class="panel-content">
                <button id="btn_import" class="btn btn-secondary">
                    <svg class="icon" viewBox="0 0 24 24" style="margin-right:5px"><path d="M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM14 13v4h-4v-4H7l5-5 5 5h-3z"/></svg> {txt('btn_import')}
                </button>
                
                <div class="form-group" style="flex:1; display:flex; flex-direction:column;">
                    <label class="form-label">{txt('label_list')}</label>
                    <textarea id="contacts_textarea" class="custom-textarea" style="flex:1; font-family:monospace;" placeholder="+59170000000\\n+59170000001"></textarea>
                </div>
            </div>
            
            <!-- Panel Config -->
            <div id="panel_config" class="panel-content">
                <div class="form-group">
                    <label class="form-label">{txt('lang_label')}</label>
                    <div style="display: flex; gap: 10px;">
                        <select id="lang_select" class="custom-input" style="flex: 1;">
                            <option value="es" {"selected" if CURRENT_LANG == "es" else ""}>Español</option>
                            <option value="en" {"selected" if CURRENT_LANG == "en" else ""}>English</option>
                        </select>
                        <button id="btn_apply_lang" class="btn btn-secondary" style="width: auto; padding: 0 12px;" title="Aplicar / Apply">
                            <svg class="icon" viewBox="0 0 24 24"><path d="M17.65 6.35C16.2 4.9 14.21 4 12 4c-4.42 0-7.99 3.58-7.99 8s3.57 8 7.99 8c3.73 0 6.84-2.55 7.73-6h-2.08c-.82 2.33-3.04 4-5.65 4-3.31 0-6-2.69-6-6s2.69-6 6-6c1.66 0 3.14.69 4.22 1.78L13 11h7V4l-2.35 2.35z"/></svg>
                        </button>
                    </div>
                </div>

                <div class="form-group">
                    <label class="form-label">{txt('label_limit')}</label>
                    <input id="limit_input" type="number" class="custom-input" value="50">
                </div>
                
                <div class="form-group">
                    <label class="form-label">{txt('label_antispam')}</label>
                    <div style="display: flex; align-items: center; gap: 12px; background: rgba(42, 57, 66, 0.6); padding: 12px; border-radius: 10px; border: 1px solid rgba(134, 150, 160, 0.3);">
                        <input type="checkbox" id="antispam_toggle" style="width: 20px; height: 20px; cursor: pointer; accent-color: #00a884;">
                        <div style="flex: 1;">
                            <div style="font-size: 13px; color: #e9edef; font-weight: 600;">{txt('antispam_title')}</div>
                            <div style="font-size: 11px; color: #8696a0; margin-top: 4px;">{txt('antispam_desc')}</div>
                        </div>
                    </div>
                </div>
                
                <div class="form-group">
                    <label class="form-label">{txt('label_testing')}</label>
                    <div style="background: rgba(42, 57, 66, 0.6); padding: 12px; border-radius: 10px; border: 1px solid rgba(134, 150, 160, 0.3);">
                        <label style="font-size: 11px; color: #8696a0; display: block; margin-bottom: 8px;">{txt('testing_label')}</label>
                        <input id="test_messages_count" type="number" class="custom-input" value="1" min="1" max="50" placeholder="1" style="text-align: center;">
                        <div style="font-size: 10px; color: #8696a0; margin-top: 6px;">{txt('testing_desc')}</div>
                    </div>
                </div>
                
                <div style="border-top: 1px solid rgba(255,255,255,0.1); margin: 10px 0;"></div>
                <label class="form-label" style="color: #e9edef; font-size: 11px; margin-bottom: 10px;">{txt('advanced_options')}</label>
                
                <div class="form-group">
                    <label class="form-label">{txt('label_country')}</label>
                    <input id="country_code_input" type="text" class="custom-input" value="+591" placeholder="+591">
                </div>

                <div class="form-group">
                    <label class="form-label">{txt('label_delay')}</label>
                    <div style="display: flex; gap: 10px; align-items: center;">
                        <input id="delay_min_input" type="number" class="custom-input" value="5" placeholder="Min">
                        <span style="color: #8696a0;">-</span>
                        <input id="delay_max_input" type="number" class="custom-input" value="10" placeholder="Max">
                    </div>
                </div>
                
                <div class="form-group">
                    <label class="form-label">{txt('label_timeouts')}</label>
                    <div style="display: flex; gap: 10px;">
                        <div style="flex: 1;">
                            <label style="font-size: 10px; color: #8696a0;">{txt('label_conn')}</label>
                            <input id="timeout_conn_input" type="number" class="custom-input" value="30">
                        </div>
                        <div style="flex: 1;">
                            <label style="font-size: 10px; color: #8696a0;">{txt('label_qr')}</label>
                            <input id="timeout_qr_input" type="number" class="custom-input" value="60">
                        </div>
                    </div>
                </div>
            </div>
        </div>
        
        <div id="status_log" class="log-container">
            <div class="log-entry info">{txt('log_ready')}</div>
        </div>
        
        <div class="sidebar-footer" style="padding: 15px; text-align: center; font-size: 10px; color: #54656f; border-top: 1px solid rgba(255,255,255,0.05); background: rgba(11, 20, 26, 0.95);">
            <div style="font-weight: 600; color: #8696a0; margin-bottom: 4px;">{txt('log_dev')}</div>
        </div>
    `;
    document.body.appendChild(sidebar);

    // --- 4. Modals (Ad Generator & Chat) ---
    
    // Ad Generator Modal
    const modalAd = document.createElement('div');
    modalAd.id = 'modal_ad_generator';
    modalAd.className = 'modal-overlay';
    modalAd.innerHTML = `
        <div class="modal-content">
            <div class="modal-header">
                <div class="modal-title">
                    <svg class="icon" viewBox="0 0 24 24"><path d="M7.5 5.6L10 7 8.6 4.5 10 2 7.5 3.4 5 2l1.4 2.5L5 7zm12 9.8L17 13l-2.5 2.4L17 18l2.5-2.6L22 18l-2.5-2.6L22 13zM11 10c0-3.31 2.69-6 6-6s6 2.69 6 6-2.69 6-6 6-6-2.69-6-6zm-8 11h8v-2H3v2z"/></svg>
                    {txt('ad_modal_title')}
                </div>
                <button class="modal-close" data-modal="modal_ad_generator">×</button>
            </div>
            <div class="modal-body">
                <div class="form-group">
                    <label class="form-label">{txt('ad_label')}</label>
                    <textarea id="ad_prompt_input" class="custom-textarea" style="height:100px" placeholder="{txt('ad_placeholder')}"></textarea>
                </div>
                <button id="btn_generate_ad" class="btn btn-ai" style="margin-top:20px">
                    {txt('btn_generate')}
                </button>
            </div>
        </div>
    `;
    document.body.appendChild(modalAd);

    // Support Chat Modal
    const modalChat = document.createElement('div');
    modalChat.id = 'modal_support_chat';
    modalChat.className = 'modal-overlay';
    modalChat.innerHTML = `
        <div class="modal-content" style="max-width: 400px;">
            <div class="modal-header">
                <div class="modal-title">
                    <svg class="icon" viewBox="0 0 24 24"><path d="M20 2H4c-1.1 0-2 .9-2 2v18l4-4h14c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2zm0 14H6l-2 2V4h16v12z"/></svg>
                    {txt('support_modal_title')}
                </div>
                <button class="modal-close" data-modal="modal_support_chat">×</button>
            </div>
            <div class="modal-body">
                <div id="chat_history" class="chat-history">
                    <div class="chat-msg bot">{txt('chat_welcome')}</div>
                </div>
                <div class="chat-input-area">
                    <input id="chat_input" type="text" class="custom-input" placeholder="{txt('chat_placeholder')}" style="padding:10px;">
                    <button id="btn_send_chat" class="btn btn-primary" style="width:auto; padding:0 15px;">➤</button>
                </div>
            </div>
        </div>
    `;
    document.body.appendChild(modalChat);

    // --- 5. Lógica Global y Event Listeners ---
    
    // Toggle Logic
    let isOpen = false;
    const toggle = document.getElementById('toggle_sidebar_btn');
    const sb = document.getElementById('sidebar_masivo');
    
    function toggleSidebar() {{
        isOpen = !isOpen;
        if (isOpen) {{
            sb.classList.add('open');
            toggle.style.right = '420px';
            toggle.innerHTML = '<svg class="icon-lg" viewBox="0 0 24 24"><path d="M8.59 16.59L13.17 12 8.59 7.41 10 6l6 6-6 6-1.41-1.41z"/></svg>';
        }} else {{
            sb.classList.remove('open');
            toggle.style.right = '0';
            toggle.innerHTML = '<svg class="icon-lg" viewBox="0 0 24 24"><path d="M15.41 7.41L14 6l-6 6 6 6 1.41-1.41L10.83 12z"/></svg>';
        }}
    }}
    toggle.addEventListener('click', toggleSidebar);
    
    // Tabs
    document.querySelectorAll('.tab-btn').forEach(btn => {{
        btn.addEventListener('click', function() {{
            document.querySelectorAll('.panel-content').forEach(p => p.style.display = 'none');
            document.getElementById(this.dataset.target).style.display = 'flex';
            document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
            this.classList.add('active');
        }});
    }});

    // Lang Handing
    // Confirm Modal
    const modalConfirm = document.createElement('div');
    modalConfirm.id = 'modal_confirm';
    modalConfirm.className = 'modal-overlay';
    modalConfirm.style.zIndex = '10001'; // Higher than others
    modalConfirm.innerHTML = `
        <div class="modal-content" style="max-width: 350px; text-align: center;">
            <div class="modal-header" style="justify-content: center;">
                <div class="modal-title" style="font-size: 16px;">⚠️ {txt('warning_title')}</div>
            </div>
            <div class="modal-body">
                <p style="color: #e9edef; margin-bottom: 20px;">{txt('alert_reload')}</p>
                <div style="display: flex; gap: 10px; justify-content: center;">
                    <button id="btn_confirm_cancel" class="btn btn-secondary" style="flex: 1;">NO</button>
                    <button id="btn_confirm_yes" class="btn btn-primary" style="flex: 1;">SI / YES</button>
                </div>
            </div>
        </div>
    `;
    document.body.appendChild(modalConfirm);

    // Lang Handing
    document.getElementById('btn_apply_lang').addEventListener('click', function() {{
        openModal('modal_confirm');
    }});
    
    document.getElementById('btn_confirm_cancel').addEventListener('click', function() {{
        closeModal('modal_confirm');
    }});
    
    document.getElementById('btn_confirm_yes').addEventListener('click', function() {{
        const lang = document.getElementById('lang_select').value;
        requestAction('set_language', {{ lang: lang }});
        closeModal('modal_confirm');
    }});

    // Modal Logic
    window.openModal = function(id) {{ document.getElementById(id).classList.add('active'); }}
    window.closeModal = function(id) {{ document.getElementById(id).classList.remove('active'); }}

    // Communication
    function requestAction(action, data = null) {{
        window.bulkPayload = {{ action: action, ...data }};
        if (action !== 'set_language') {{
            updateStatusLog(`{txt('status_requesting')}${{action}}...`, 'info');
        }}
    }}

    function updateStatusLog(msg, type='info') {{
        const log = document.getElementById('status_log');
        if (log) {{
            const entry = document.createElement('div');
            entry.innerText = `> ${{msg}}`;
            entry.className = `log-entry ${{type}}`;
            log.insertBefore(entry, log.firstChild);
        }}
    }}
    window.updateStatusLog = updateStatusLog;
    
    // Python Callbacks
    window.setContacts = function(text) {{
        document.getElementById('contacts_textarea').value = text;
        updateStatusLog(`✅ ${{text.split('\\n').length}} contactos cargados.`, 'success');
    }};
    window.setImagePath = function(path) {{
        document.getElementById('img_path_input').value = path;
        updateStatusLog('{txt('status_file_ready')}', 'success');
    }};
    window.setMessage = function(text) {{
        document.getElementById('msg_input').value = text;
        updateStatusLog('{txt('status_msg_updated')}', 'success');
    }};
    
    // Ad Generator Callback
    window.receiveAdResult = function(text) {{
        document.getElementById('msg_input').value = text;
        closeModal('modal_ad_generator');
        updateStatusLog('{txt('status_ad_generated')}', 'success');
    }};
    
    // Chat Callback
    window.receiveChatResponse = function(text) {{
        const history = document.getElementById('chat_history');
        const msgDiv = document.createElement('div');
        msgDiv.className = 'chat-msg bot';
        msgDiv.innerText = text;
        history.appendChild(msgDiv);
        history.scrollTop = history.scrollHeight;
    }};

    // Campaign Logic
    function startCampaign() {{
        const msg = document.getElementById('msg_input').value;
        const img = document.getElementById('img_path_input').value;
        const contacts = document.getElementById('contacts_textarea').value;
        const limit = document.getElementById('limit_input').value;
        
        // Advanced Configs
        const countryCode = document.getElementById('country_code_input').value;
        const delayMin = document.getElementById('delay_min_input').value;
        const delayMax = document.getElementById('delay_max_input').value;
        const timeoutConn = document.getElementById('timeout_conn_input').value;
        const timeoutQr = document.getElementById('timeout_qr_input').value;
        const antispamEnabled = document.getElementById('antispam_toggle').checked;
        const testMessagesCount = document.getElementById('test_messages_count').value;

        if (!contacts.trim()) {{
            updateStatusLog('{txt('status_no_contacts')}', 'error');
            const btnContacts = document.getElementById('tab_contacts');
            document.getElementById('tab_contacts').click();
            return;
        }}
        if (!msg && !img) {{
            updateStatusLog('{txt('status_no_msg_file')}', 'error');
            const btnMsg = document.getElementById('tab_msg');
            document.getElementById('tab_msg').click();
            return;
        }}

        window.bulkPayload = {{
            active: true,
            message: msg,
            image_path: img,
            contacts_text: contacts,
            limit: parseInt(limit),
            config: {{
                country_code: countryCode,
                delay_min: parseInt(delayMin),
                delay_max: parseInt(delayMax),
                timeout_conn: parseInt(timeoutConn),
                timeout_qr: parseInt(timeoutQr),
                antispam_enabled: antispamEnabled,
                test_messages_count: parseInt(testMessagesCount) || 1
            }}
        }};
        
        updateStatusLog('{txt('status_starting')}', 'success');
    }}

    // Event Listeners
    document.getElementById('btn_start').addEventListener('click', startCampaign);
    document.getElementById('btn_select_file').addEventListener('click', () => requestAction('select_image'));
    document.getElementById('btn_import').addEventListener('click', () => requestAction('import'));
    
    document.getElementById('btn_humanize').addEventListener('click', () => {{
        const msg = document.getElementById('msg_input').value;
        if (!msg) return updateStatusLog('{txt('status_no_msg_humanize')}', 'error');
        requestAction('humanize', {{ message: msg }});
    }});

    // Open Modals
    document.getElementById('btn_open_ad_modal').addEventListener('click', () => openModal('modal_ad_generator'));
    document.getElementById('btn_open_chat').addEventListener('click', () => openModal('modal_support_chat'));

    // Close Modals (Event Listeners)
    document.querySelectorAll('.modal-close').forEach(btn => {{
        btn.addEventListener('click', function() {{
            const modalId = this.getAttribute('data-modal');
            closeModal(modalId);
        }});
    }});

    // Ad Generator Logic
    document.getElementById('btn_generate_ad').addEventListener('click', () => {{
        const prompt = document.getElementById('ad_prompt_input').value;
        if (!prompt) return;
        requestAction('create_ad', {{ product: prompt }});
        updateStatusLog('{txt('status_generating')}', 'info');
    }});

    // Chat Logic
    function sendChatMessage() {{
        const input = document.getElementById('chat_input');
        const msg = input.value.trim();
        if (!msg) return;
        
        const history = document.getElementById('chat_history');
        const msgDiv = document.createElement('div');
        msgDiv.className = 'chat-msg user';
        msgDiv.innerText = msg;
        history.appendChild(msgDiv);
        history.scrollTop = history.scrollHeight;
        
        input.value = '';
        requestAction('chat_message', {{ message: msg }});
    }}
    document.getElementById('btn_send_chat').addEventListener('click', sendChatMessage);
    document.getElementById('chat_input').addEventListener('keypress', (e) => {{
        if (e.key === 'Enter') sendChatMessage();
    }});

    console.log('WA Sender Pro Overlay Injected');
}})();
"""
    
    # --- Post-Process JS Injection: Embed Logo ---
    try:
        logo_path = os.path.join(os.path.dirname(__file__), "src", "logolimon.ico")
        if os.path.exists(logo_path):
            with open(logo_path, "rb") as img_file:
                b64_data = base64.b64encode(img_file.read()).decode('utf-8')
                img_tag = f'<img src="data:image/x-icon;base64,{{b64_data}}" style="height: 24px; width: auto; margin-right: 8px;">'
                script = script.replace("__APP_LOGO__", img_tag)
        else:
            # Fallback to emoji if logo not found
            script = script.replace("__APP_LOGO__", "🚀")
    except Exception as e:
        print(f"Error embedding logo: {{e}}")
        script = script.replace("__APP_LOGO__", "🚀")
        
    return script

# --- Helpers ---
def validate_number(phone_number):
    """Validates and formats a phone number with country code."""
    try:
        phone_number = str(phone_number).strip()
        if not phone_number: return None
        if phone_number.startswith("+"):
            num_digits = phone_number[1:]
            if num_digits.isdigit() and len(num_digits) >= 10:
                return phone_number
        else:
            if phone_number.isdigit():
                if len(phone_number) == 8: return f"{CODIGO_PAIS_BOLIVIA}{phone_number}"
                elif len(phone_number) == 7: return f"{CODIGO_PAIS_BOLIVIA}{phone_number}"
        return None
    except: return None

def agregar_manual():
    root = tk.Tk()
    root.withdraw()
    root.attributes('-topmost', True)
    numero = simpledialog.askstring("Agregar Número", "Ingresa el número:", parent=root)
    root.destroy()
    return validar_numero(numero) if numero else None

def import_contacts():
    """Opens a file dialog to import contacts from Excel/CSV."""
    root = tk.Tk()
    root.withdraw()
    root.attributes('-topmost', True)
    file_path = filedialog.askopenfilename(filetypes=[("Excel/CSV", "*.xlsx *.csv")])
    root.destroy()
    
    if not file_path: return []
    numbers = []
    try:
        if file_path.endswith('.csv'): df = pd.read_csv(file_path)
        else: df = pd.read_excel(file_path)
        
        phone_col = None
        for col in df.columns:
            sample = df[col].dropna().astype(str).str.extract(r'(\d{5,})').dropna()
            if not sample.empty:
                phone_col = col
                break
        
        if phone_col:
            for num in df[phone_col].astype(str):
                val = validate_number(num)
                if val and val not in numbers:
                    numbers.append(val)
    except Exception as e:
        print(f"Error importing numbers: {e}")
    return numbers

def select_media_file():
    """Opens a file dialog to select images, videos, or documents."""
    root = tk.Tk()
    root.withdraw()
    root.attributes('-topmost', True)
    file_path = filedialog.askopenfilename(filetypes=[
        ("All", "*.jpg *.jpeg *.png *.gif *.mp4 *.avi *.mkv *.pdf *.doc *.docx *.xls *.xlsx"),
        ("Images", "*.jpg *.jpeg *.png *.gif"),
        ("Videos", "*.mp4 *.avi *.mkv"),
        ("Documents", "*.pdf *.doc *.docx *.xls *.xlsx")
    ])
    root.destroy()
    return file_path

def log_to_ui(driver, message):
    """Sends a log message to the injected UI."""
    try:
        # Check if function exists, else re-inject
        exists = driver.execute_script("return typeof window.updateStatusLog === 'function';")
        if not exists:
            driver.execute_script(generate_dashboard_script())
        
        # Escape single quotes
        safe_msg = message.replace("'", "\\'")
        driver.execute_script(f"window.updateStatusLog('{safe_msg}');")
    except Exception as e:
        print(f"Error logging to UI: {e}")

# --- Core Functions ---
def launch_whatsapp():
    """Initializes Chrome Driver and opens WhatsApp Web."""
    print("Initializing Driver...")
    options = Options()
    portable_profile = os.path.join(os.path.expanduser("~"), ".whatsapp_automation_chrome")
    os.makedirs(portable_profile, exist_ok=True)
    options.add_argument(f"--user-data-dir={portable_profile}")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--remote-debugging-port=9222")
    options.add_argument("--start-maximized")
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    
    print("Loading WhatsApp Web...")
    driver.get("https://web.whatsapp.com")
    
    print("Waiting for authentication...")
    try:
        WebDriverWait(driver, WAIT_TIMEOUT).until(
            EC.presence_of_element_located((By.XPATH, '//div[@contenteditable="true"][@data-tab="3"] | //div[@role="textbox"][@contenteditable="true"]'))
        )
    except:
        WebDriverWait(driver, WAIT_TIMEOUT_QR).until(
            EC.presence_of_element_located((By.XPATH, '//div[@contenteditable="true"][@data-tab="3"] | //div[@role="textbox"][@contenteditable="true"]'))
        )
    print("WhatsApp Connected.")
    return driver

def send_message(driver, phone_number, message, media_path=None):
    """Sends a single message/media to a specific number."""
    print(f"[CORE] Processing {phone_number}...")
    log_to_ui(driver, f"Navigating to {phone_number}...")
    
    try:
        driver.get(f"https://web.whatsapp.com/send?phone={phone_number}")
        
        # Wait for chat load
        try:
            # Search for main chat input
            input_box = WebDriverWait(driver, WAIT_TIMEOUT).until(
                EC.presence_of_element_located((By.XPATH, '//div[@id="main"]//footer//div[@contenteditable="true"][@role="textbox"] | //div[@id="main"]//footer//div[@contenteditable="true"] | //footer//div[@contenteditable="true"]'))
            )
        except TimeoutException:
            # Check for Invalid Number Popup
            try:
                invalid_popup = driver.find_element(By.XPATH, '//div[@data-animate-modal-popup="true"]//div[@role="button"]')
                if invalid_popup:
                    print(f"[CORE] Invalid number detected: {phone_number}")
                    log_to_ui(driver, f"⚠ Invalid Number: {phone_number}")
                    # Close popup
                    invalid_popup.click()
                    return
            except: pass
            
            raise TimeoutException(f"Chat not found for {phone_number}")

        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(input_box))
        driver.execute_script("arguments[0].click();", input_box)
        
        # Handle Media Helper (Image/Video/Doc)
        if media_path and os.path.exists(media_path):
            log_to_ui(driver, "Attaching file...")
            
            # 1. Open Attach Menu
            attach_btn = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, 
                '//div[@role="button" and (@aria-label="Adjuntar" or @aria-label="Attach")] | //span[@data-icon="plus-rounded"]/.. | //div[@title="Adjuntar"] | //div[@title="Attach"]'
            )))
            driver.execute_script("arguments[0].click();", attach_btn)
            
            # 2. Determine file type for input
            ext = os.path.splitext(media_path)[1].lower()
            is_doc = ext in ['.pdf', '.doc', '.docx', '.xls', '.xlsx', '.txt', '.csv']
            
            if is_doc:
                # Document Input
                file_input = WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.XPATH, 
                        '//span[contains(text(), "Documento") or contains(text(), "Document")]/ancestor::li//input[@type="file"] | //input[@type="file" and @accept="*"]'
                    )))
            else:
                # Photo/Video Input
                file_input = WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.XPATH, 
                        '//input[@type="file" and contains(@accept, "image")] | //span[contains(text(), "Fotos") or contains(text(), "Photos")]/ancestor::li//input[@type="file"]'
                    )))
            
            file_input.send_keys(media_path)
            
            # 3. Wait for Send Button (Preview)
            send_img_btn = WebDriverWait(driver, 20).until(
                EC.element_to_be_clickable((By.XPATH, '//span[@data-icon="send"]/.. | //div[@role="button" and (@aria-label="Enviar" or @aria-label="Send")]'))
            )
            
            # Add message as caption if exists
            if message:
                try:
                    time.sleep(1)
                    caption = driver.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="10"] | //div[@contenteditable="true"][@data-tab="6"] | //div[@role="textbox"][@contenteditable="true"]')
                    caption.send_keys(Keys.CONTROL + "a")
                    caption.send_keys(Keys.DELETE)
                    pyperclip.copy(message)
                    caption.send_keys(Keys.CONTROL, 'v')
                    time.sleep(1)
                except: pass
                
            driver.execute_script("arguments[0].click();", send_img_btn)
            
        # Text Only Message
        elif message:
            pyperclip.copy(message)
            input_box.send_keys(Keys.CONTROL, 'v')
            time.sleep(1)
            
            send_btn = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, '//span[@data-icon="wds-ic-send-filled"]/.. | //span[@data-icon="send-filled"]/.. | //span[@data-icon="send"]/.. | //div[@role="button" and (@aria-label="Enviar" or @aria-label="Send")]'))
            )
            driver.execute_script("arguments[0].click();", send_btn)
            
        # Send Confirmation
        WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.XPATH, '//span[@data-icon="msg-time"] | //span[@data-icon="msg-check"] | //span[@data-icon="msg-dblcheck"]')))
        
        print(f"[CORE] Sent to {phone_number}")
        log_to_ui(driver, f"✅ Sent to {phone_number}")
        
    except Exception as e:
        print(f"[CORE] Error sending to {phone_number}: {repr(e)}")
        log_to_ui(driver, f"❌ Error with {phone_number}")

def main():
    # --- Verify License on Startup ---
    check_license()

    global CONTACTS
    
    # Initialize AI Bot
    gemini_bot = GroqBot(GROQ_API_KEY)
    
    driver = launch_whatsapp()
    
    try:
        print("Injecting Dashboard...")
        time.sleep(2)
        driver.execute_script(generate_dashboard_script())
        print("System Ready.")
        
        while True:
            try:
                payload = driver.execute_script("return window.bulkPayload;")
                
                if payload:
                    # Reset payload to prevent loops
                    driver.execute_script("window.bulkPayload = null;")
                    
                    action = payload.get('action')
                    
                    # Action: Change Language
                    if action == 'set_language':
                        new_lang = payload.get('lang')
                        if new_lang:
                            print(f"[CONFIG] Changing language to: {new_lang}")
                            update_app_settings(new_lang)
                            # Refresh driver and re-inject
                            driver.refresh()
                            time.sleep(3)
                            driver.execute_script(generate_dashboard_script())
                            log_to_ui(driver, T("log_ready"))
                            continue

                    # Action: Import Contacts
                    if action == 'import':
                        print("[CMD] Import Contacts")
                        new_contacts = import_contacts()
                        if new_contacts:
                            # Convert to text for textarea
                            contacts_str = "\\n".join(new_contacts)
                            # Escape quotes and newlines for JS
                            safe_str = contacts_str.replace("'", "\\'").replace("\\n", "\\\\n")
                            driver.execute_script(f"window.setContacts('{safe_str}')")
                            
                            msg = f"Imported {len(new_contacts)} numbers"
                            print(msg)
                            log_to_ui(driver, msg)
                        else:
                            log_to_ui(driver, "⚠ Nothing imported")

                    # Action: Select Image/Media
                    elif action == 'select_image':
                        print("[CMD] Select Media")
                        media_path = select_media_file()
                        if media_path:
                            # Escape backslashes for JS
                            safe_path = media_path.replace("\\\\", "/")
                            driver.execute_script(f"window.setImagePath('{safe_path}')")
                            log_to_ui(driver, "📷 Media selected")
                        else:
                            log_to_ui(driver, "⚠ Selection cancelled")

                    # Action: Create AI Ad
                    elif action == 'create_ad':
                        print("[CMD] Create AI Ad")
                        product = payload.get('product')
                        if product:
                            log_to_ui(driver, f"🤖 Generating ad for: {product}...")
                            ad_copy = gemini_bot.create_ad(product)
                            if ad_copy:
                                safe_ad = ad_copy.replace("'", "\\'").replace("\n", "\\n")
                                driver.execute_script(f"window.receiveAdResult('{safe_ad}')")
                            else:
                                log_to_ui(driver, "❌ Error generating ad")
                        else:
                            log_to_ui(driver, "⚠ No product received")

                    # Action: Support Chat
                    elif action == 'chat_message':
                        msg = payload.get('message')
                        if msg:
                            print(f"[CHAT] User: {msg}")
                            response = gemini_bot.support_chat(msg)
                            if response:
                                safe_resp = response.replace("'", "\\'").replace("\n", "\\n")
                                driver.execute_script(f"window.receiveChatResponse('{safe_resp}')")
                            else:
                                log_to_ui(driver, "❌ Error in chat response")

                    # Action: Humanize Message
                    elif action == 'humanize':
                        print("[CMD] Humanize Message")
                        msg_base = payload.get('message')
                        if msg_base:
                            log_to_ui(driver, "🤖 Humanizing message...")
                            new_msg = gemini_bot.humanize_message(msg_base)
                            if new_msg:
                                safe_msg = new_msg.replace("'", "\\'").replace("\n", "\\n")
                                driver.execute_script(f"window.setMessage('{safe_msg}')")
                            else:
                                log_to_ui(driver, "❌ Error humanizing")
                        else:
                            log_to_ui(driver, "⚠ No message to humanize")
                    
                    # Action: Send Campaign (active: true)
                    elif payload.get('active'):
                        message = payload.get('message')
                        image_path = payload.get('image_path')
                        contacts_text = payload.get('contacts_text', '')
                        limit = payload.get('limit', 50)
                        
                        # Advanced Config
                        config = payload.get('config', {})
                        global CODIGO_PAIS_BOLIVIA, WAIT_TIMEOUT, WAIT_TIMEOUT_QR
                        CODIGO_PAIS_BOLIVIA = config.get('country_code', '+591')
                        delay_min = config.get('delay_min', 5)
                        delay_max = config.get('delay_max', 10)
                        WAIT_TIMEOUT = config.get('timeout_conn', 30)
                        WAIT_TIMEOUT_QR = config.get('timeout_qr', 60)
                        antispam_enabled = config.get('antispam_enabled', False)
                        test_messages_count = config.get('test_messages_count', 1)
                        
                        print(f"[CONFIG] Country: {CODIGO_PAIS_BOLIVIA} | Delay: {delay_min}-{delay_max}s | Timeout: {WAIT_TIMEOUT}s | Anti-Spam: {antispam_enabled} | Msg/Contact: {test_messages_count}")
                        
                        # Parse contacts
                        raw_contacts = contacts_text.split('\\n')
                        CONTACTS = []
                        for num in raw_contacts:
                            valid = validate_number(num)
                            if valid:
                                CONTACTS.append(valid)
                        
                        if not CONTACTS:
                            log_to_ui(driver, "❌ No valid contacts")
                            continue

                        print(f"[CMD] Starting send to {len(CONTACTS)} contacts. Limit: {limit}")
                        total_sends = len(CONTACTS) * test_messages_count
                        log_to_ui(driver, f"🚀 Sending {test_messages_count} message(s) to each of {len(CONTACTS)} numbers (Total: {total_sends} sends)...")
                        
                        # Sending Loop
                        for i, number in enumerate(CONTACTS):
                            
                            # Send multiple messages to same number if testing
                            for msg_num in range(test_messages_count):
                                # --- AI Logic ---
                                final_message = message
                                
                                try:
                                    # Anti-Spam Mode: Humanize each message
                                    if antispam_enabled and message and gemini_bot.available:
                                        print(f"[AI Anti-Spam] Varying message {msg_num + 1}/{test_messages_count} for {number}...")
                                        humanized_msg = gemini_bot.humanize_message(message)
                                        if humanized_msg:
                                            final_message = humanized_msg
                                            print(f"[AI] Varied message: {final_message[:50]}...")
                                        else:
                                            print("[AI] Humanization failed, using original")
                                except Exception as e:
                                    print(f"[AI] Error in Logic: {e}")
                                    final_message = message # Fallback
                                
                                # Progress Log
                                if test_messages_count > 1:
                                    log_to_ui(driver, f"📤 Sending message {msg_num + 1}/{test_messages_count} to {number}...")
                                
                                send_message(driver, number, final_message, image_path)
                                
                                # Smart Delay (except after very last message)
                                if not (i == len(CONTACTS) - 1 and msg_num == test_messages_count - 1):
                                    wait_time = random.uniform(delay_min, delay_max)
                                    print(f"[Internal] Waiting {wait_time:.2f}s...")
                                    time.sleep(wait_time)
                        
                        print("Campaign Finished.")
                        log_to_ui(driver, "✨ Campaign Finished")
                
                time.sleep(1)
                
            except UnexpectedAlertPresentException:
                try:
                    driver.switch_to.alert.accept()
                    print("Unexpected alert closed.")
                except: pass
            except Exception as e:
                print(f"Loop Error: {e}")
                time.sleep(2)

    except KeyboardInterrupt:
        print("Closing...")
    finally:
        if driver: driver.quit()

if __name__ == "__main__":
    main()
