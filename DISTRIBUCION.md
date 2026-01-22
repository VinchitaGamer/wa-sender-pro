# 📦 Guía de Distribución - WA Sender Pro

Esta guía es para **distribuidores** que quieren empaquetar y vender el producto.

---

## 🎯 Métodos de Distribución

### Opción 1: Distribución como Código Fuente

**Archivos a incluir en el paquete**:
```
WA_Sender_Pro_v1.0/
│
├── wh.py
├── keygen.py
├── requirements.txt
├── instalar_dependencias.bat
├── ejecutar.bat
├── compilar_exe.bat
├── README.md
└── src/
    ├── logo.png
    └── context.txt
```

**Instrucciones para el cliente**:
1. Descomprimir el archivo ZIP
2. Ejecutar `instalar_dependencias.bat`
3. Contactar al distribuidor con su Machine ID para obtener licencia
4. Ejecutar `ejecutar.bat`

---

### Opción 2: Distribución como Ejecutable (.exe) - RECOMENDADO

**Pasos para crear el paquete**:

1. **Compilar el proyecto**:
   ```bash
   compilar_exe.bat
   ```

2. **Copiar la carpeta generada**:
   ```
   dist\WA_Sender_Pro\  (incluye todo)
   ```

3. **Archivos a distribuir**:
   ```
   WA_Sender_Pro_v1.0_Portable/
   │
   ├── WA_Sender_Pro.exe        (ejecutable principal)
   ├── _internal/                (dependencias compiladas)
   └── src/                      (recursos necesarios)
       ├── logo.png
       └── context.txt
   ```

4. **Comprimir en ZIP** con nombre comercial

**Ventajas**:
- ✅ No requiere Python instalado
- ✅ Más profesional
- ✅ Protección del código fuente
- ✅ Instalación más simple

---

## 🔑 Sistema de Licencias

### Cómo generar licencias para clientes:

1. **El cliente ejecuta el programa por primera vez**
   - Se mostrará una ventana de activación
   - Se mostrará su **Machine ID** único

2. **El cliente te envía su Machine ID**

3. **Tú generas la licencia**:
   ```bash
   python keygen.py
   ```
   - Ingresa el Machine ID del cliente
   - Ingresa la fecha de expiración (ej: 2025-12-31)
   - Se generará una **License Key**

4. **Envías la License Key al cliente**

5. **El cliente ingresa la clave** en la ventana de activación

### Ejemplo de Licencia:
```
Machine ID: A1B2C3D4-E5F6-G7H8-I9J0-K1L2M3N4O5P6
Fecha expiración: 2025-12-31
License Key generada: 20251231-A1B2C3D4E5F6G7H8
```

---

## 💰 Modelos de Precio Sugeridos

### Plan Individual
- **Precio**: 400 Bs. / año
- **Licencia**: 1 año desde activación
- **Beneficios**: Todas las funciones + IA

### Plan Corporativo
- **Precio**: 3500 Bs. / año
- **Licencia**: 5 máquinas simultáneas
- **Beneficios**: Soporte prioritario

### Plan Mensual
- **Precio**: 50 Bs. / mes
- **Licencia**: 30 días renovable
- **Beneficios**: Ideal para pruebas

---

## 🛠️ Personalización para Distribuidores

### Cambiar información de contacto:

Edita `src/context.txt`:
```plaintext
SOPORTE HUMANO:
- Correo: tu-email@dominio.com
- WhatsApp: +591 TU_NUMERO
```

### Cambiar precios:

Edita `src/context.txt`:
```plaintext
INSTRUCCIONES DE COMPORTAMIENTO:
- Si te preguntan precios: "Licencia Anual: TU_PRECIO Bs."
```

### Cambiar logo:

Reemplaza `src/logo.png` con tu logo (tamaño recomendado: 200x200px)

### Cambiar nombre del producto:

Edita `wh.py` línea 606:
```javascript
<div class="sidebar-title">TU_LOGO Tu Nombre de Producto</div>
```

---

## 📋 Checklist para Distribución

Antes de entregar al cliente, verifica:

- [ ] El archivo `license.key` NO esté incluido (se genera al activar)
- [ ] El archivo `README.md` esté incluido
- [ ] La carpeta `src/` esté completa (logo.png + context.txt)
- [ ] Si es .exe: La carpeta `_internal` esté completa
- [ ] Has probado el ejecutable en una PC limpia
- [ ] Has actualizado tu información de contacto
- [ ] Has configurado tus precios
- [ ] El keygen.py esté SOLO en tu máquina (no distribuir)

---

## 🔒 Seguridad

### Archivos PRIVADOS (NO distribuir):
- ✋ `keygen.py` - Solo para ti
- ✋ `test_keygen.py` - Solo para ti
- ✋ Tu archivo `license.key` personal

### Archivos PÚBLICOS (distribuir):
- ✅ `wh.py` o `WA_Sender_Pro.exe`
- ✅ `src/logo.png`
- ✅ `src/context.txt`
- ✅ `README.md`
- ✅ `requirements.txt` (si distribuyes código)
- ✅ Scripts `.bat` (si distribuyes código)

---

## 📦 Crear Paquete Final

### Para Windows (.zip):

```bash
# Si distribuyes código fuente
compress WA_Sender_Pro_v1.0_Source.zip wh.py src/ requirements.txt *.bat README.md

# Si distribuyes ejecutable
cd dist
compress WA_Sender_Pro_v1.0_Portable.zip WA_Sender_Pro/
```

---

## 🎁 Extras Opcionales

### Incluir video tutorial:
- Graba un video de 5 min mostrando:
  1. Cómo obtener el Machine ID
  2. Cómo solicitar la licencia
  3. Cómo importar contactos
  4. Cómo enviar una campaña

### Incluir plantilla de Excel:
Crea `plantilla_contactos.xlsx` con:
```
| Nombre  | Teléfono    | Variable1 | Variable2 |
|---------|-------------|-----------|-----------|
| Juan    | 59170000001 | Dato1     | Dato2     |
| María   | 59170000002 | Dato1     | Dato2     |
```

---

## 📞 Soporte para Distribuidores

Si necesitas ayuda personalizada para distribuir el producto:

**Contacto del Desarrollador**:
- WhatsApp: +591 68079141
- Email: soporte@sourdev.lat

---

**¡Éxito en tus ventas! 💰🚀**

*Creado por Jhon - El Amo Supremo de la Programación* 👑
