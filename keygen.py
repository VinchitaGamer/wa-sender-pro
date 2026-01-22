import hashlib
import hmac
import datetime
import sys

# --- CONFIGURACIÓN SECRETA ---
# ¡ESTA CLAVE DEBE SER LA MISMA EN EL PROGRAMA PRINCIPAL!
SECRET_KEY = b"Moni_Masivos_Hibrido_Secret_Key_2024"

def generate_license_key(machine_id, expiration_date_str):
    """
    Genera una licencia: FECHA_HEX + "-" + FIRMA_HMAC
    expiration_date_str: 'YYYY-MM-DD'
    """
    try:
        # Validar formato de fecha
        datetime.datetime.strptime(expiration_date_str, "%Y-%m-%d")
        
        # Crear payload: MACHINE_ID|YYYY-MM-DD
        payload = f"{machine_id}|{expiration_date_str}"
        
        # Generar firma HMAC-SHA256
        signature = hmac.new(SECRET_KEY, payload.encode(), hashlib.sha256).hexdigest()
        
        # Tomar los primeros 16 caracteres de la firma para que no sea tan larga
        short_sig = signature[:16].upper()
        
        # Convertir fecha a formato compacto para la clave (YYYYMMDD)
        date_compact = expiration_date_str.replace("-", "")
        
        # Clave Final: YYYYMMDD-SIGNATURE
        license_key = f"{date_compact}-{short_sig}"
        return license_key
    except ValueError:
        return None

def main():
    print("--- GENERADOR DE LICENCIAS MASIVOS HIBRIDO ---")
    print("Secret Key en uso:", SECRET_KEY.decode())
    print("-" * 40)
    
    while True:
        machine_id = input("\nIngrese el ID DE MÁQUINA del cliente: ").strip()
        if not machine_id: break
        
        days = input("Días de validez (Enter para 365): ").strip()
        if not days: days = 365
        else: days = int(days)
        
        expiration = (datetime.datetime.now() + datetime.timedelta(days=days)).strftime("%Y-%m-%d")
        print(f"Fecha de expiración calculada: {expiration}")
        
        key = generate_license_key(machine_id, expiration)
        
        print("\n" + "="*40)
        print(f"LICENCIA GENERADA:")
        print(f"{key}")
        print("="*40)
        print("\nCopie esta licencia y envíela al cliente.")

if __name__ == "__main__":
    main()
