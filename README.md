# WA Sender Pro - Automated WhatsApp Marketing with AI

**WA Sender Pro** is a robust Python automation tool designed for sending bulk WhatsApp messages efficiently and safely. It integrates **Groq AI (Qwen model)** to generate persuasive marketing copy on the fly, humanize messages to bypass spam filters, and provide automated customer support.

> **Disclaimer**: This project is for educational and portfolio purposes only. Use responsibly and adhere to WhatsApp's Terms of Service.

## 🚀 Features

- **Bulk Message Sender**: Send text and media (Images, Videos, PDFs) to a list of contacts from CSV/Excel.
- **Smart Anti-Ban Protection**:
    - Randomized "human-like" delays between messages.
    - **AI Humanization**: Dynamically rewrites each message using AI so no two messages are identical.
- **AI-Powered Customer Support**:
    - Integrated chatbot (Source AI) that answers user queries based on a context file (`src/context.txt`).
- **Interactive Dashboard**:
    - Injects a modern sidebar UI directly into WhatsApp Web for seamless control.
- **Hardware-Locked Licensing**:
    - Secure licensing system tied to the machine's unique hardware ID.

## 🛠️ Technology Stack

- **Language**: Python 3.10+
- **Automation**: Selenium WebDriver (Chrome) with persistent sessions.
- **AI Integration**: Groq API (using `qwen-2.5-32b` model) for fast, low-latency text generation.
- **UI**: 
    - **Tkinter**: For startup configuration and licensing.
    - **JavaScript/HTML/CSS**: Injected into the browser to create the "Sender Pro" dashboard overlay.

## 📦 Installation & Setup

### Prerequisites

1.  **Python 3.10** or higher.
2.  **Google Chrome** installed.
3.  A **Groq API Key** (Get one at [console.groq.com](https://console.groq.com)).

### Steps

1.  **Clone the Repository**:
    ```bash
    git clone https://github.com/yourusername/wa-sender-pro.git
    cd wa-sender-pro
    ```

2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure API Keys**:
    - Create a file named `src/config.py`.
    - Add your Groq API Key:
      ```python
      GROQ_API_KEY = "your_actual_api_key_here"
      GROQ_MODEL = "qwen/qwen-2.5-32b"
      SECRET_KEY = b"your_secret_licensing_key"
      ```

4.  **Run the Application**:
    ```bash
    python wh.py
    ```

## 🖥️ Usage

1.  On first run, you will see a **Licensing Window**. The app generates a Machine ID.
2.  Once activated, Chrome will launch **WhatsApp Web**. Scan the QR code.
3.  The **Sender Pro Sidebar** will appear on the right side of the screen.
4.  **Import Contacts**: Load your `.csv` or `.xlsx` file.
5.  **Create Campaign**: Write your message manually or use the **"Write Ad"** button to let AI generate one for you.
6.  **Humanize**: Click "Humanize" to test message variations.
7.  **Start**: Click "Start Campaign" and watch it work!

## ⚠️ Notes

- The application uses a local Chrome profile (`.whatsapp_automation_chrome`) to save your login session, so you don't need to scan the QR code every time.
- **Anti-Spam Mode**: Enable this in the "Config" tab to ensure every message sent is unique.

---

**Developed by SourDev**
