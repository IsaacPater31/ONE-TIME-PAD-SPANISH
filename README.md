# One-Time Pad (OTP) Cipher 🔐

Una aplicación de escritorio educativa construida con Python y PyQt5 que demuestra visualmente el funcionamiento del cifrado **One-Time Pad** paso a paso.

Diseñada con una interfaz moderna y oscura inspirada en los estándares de diseño de Apple (macOS).

## ✨ Características

- **Alfabeto Español:** Usa un alfabeto de 27 letras (incluyendo la Ñ). Todo se calcula bajo base `módulo 27`.
- **Cifrado y Descifrado:** Soporta ambas operaciones matemáticas de manera precisa, manejando correctamente los valores negativos en el descifrado.
- **Visualización Paso a Paso:** Muestra una tabla animada que se va llenando letra por letra con cada una de las operaciones.
- **Engranajes Animados:** Animaciones limpias con `QPainter` que muestran el motor de cifrado "trabajando" en tiempo real.
- **Generador Aleatorio:** Permite generar claves verdaderamente aleatorias del mismo tamaño que el mensaje original con un clic.
- **Diseño Modular:** El código fuente está separado siguiendo buenas prácticas (Lógica, UI, Componentes, Tema).

## 🧮 Funcionamiento Matemático

La aplicación cifra y descifra usando las siguientes fórmulas:

**Cifrado:**
```text
C = (M + K) mod 27
```

**Descifrado:**
```text
M = (C - K) mod 27
```

Donde:
- `M` = Letra del Mensaje (convertida a número 0-26)
- `K` = Letra de la Clave (convertida a número 0-26)
- `C` = Letra Cifrada resultante

## 🚀 Instalación y Uso

1. **Clonar el repositorio:**
   ```bash
   git clone <tu-url-de-github>
   cd "Seguridad informatica"
   ```

2. **Instalar dependencias:**
   Es recomendable usar un entorno virtual. La única dependencia externa es `PyQt5`.
   ```bash
   pip install -r requirements.txt
   ```

3. **Ejecutar la aplicación:**
   ```bash
   python otp_cipher.py
   ```

## 📂 Estructura del Proyecto

```text
otp_cipher.py          # Punto de entrada principal
requirements.txt       # Dependencias
.gitignore             # Archivos ignorados por Git
README.md              # Documentación
otp/
├── __init__.py
├── logic.py           # Core matemático puro (sin dependencias UI)
├── theme.py           # Tokens de diseño (colores Dark Mode, fuentes)
├── views/             # Vistas de la interfaz
│   ├── left_panel.py  # Panel izquierdo (Inputs, Engranes, Log)
│   ├── right_panel.py # Panel derecho (Tabla de operaciones)
│   └── main_window.py # Ventana principal y controlador de ciclo
└── widgets/           # Componentes reutilizables personalizados
    ├── gear.py        # Engranajes animados
    ├── shared.py      # Botones, campos de texto, separadores
    └── table.py       # Tabla dinámica animada
```
