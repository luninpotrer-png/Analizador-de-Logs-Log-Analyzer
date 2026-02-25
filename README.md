# 🔍 Analizador de Logs / Log Analyzer

> A security log analyzer with automatic alerts and JSON reports | Analizador de logs de seguridad con alertas automáticas y reportes en JSON

---

## 🇪🇸 Español

### 📋 Descripción
Herramienta de análisis de logs de seguridad desarrollada en Python. Lee un archivo `logs.json` con eventos de acceso, detecta actividad sospechosa y genera automáticamente un reporte en consola y un archivo `reporte.json` con alertas. Inspirado en el trabajo real de un analista SOC.

### ⚙️ Tecnologías usadas
- **Python 3**
- **JSON** — como formato de entrada y salida de datos

### 🚀 Cómo instalarlo y usarlo

**1. Cloná el repositorio:**
```bash
git clone https://github.com/luninpotrer-png/analizador-logs.git
cd analizador-logs
```

**2. Ejecutá el programa:**
```bash
python main.py
```

**3. El programa automáticamente:**
- Lee el archivo `logs.json`
- Muestra el reporte en consola
- Guarda el reporte en `reporte.json`

### 📊 Eventos que detecta
| Evento | Descripción |
|--------|-------------|
| `ACCESO_EXITOSO` | Login correcto |
| `INTENTO_ACCEDER` | Intento fallido de acceso |
| `CUENTA_BLOQUEADA` | Cuenta bloqueada por intentos |
| `CUENTA_INEXISTENTE` | Intento con usuario no registrado |

### ⚠️ Alertas automáticas
- 3 o más intentos fallidos
- Cuentas bloqueadas detectadas
- Intentos con cuentas inexistentes

### 👨‍💻 Sobre el autor
Soy Owen, estudiante de Ingeniería Informática en Perú, autodidacta apasionado por la programación y la ciberseguridad. Este proyecto es parte de mi práctica personal orientada a seguridad defensiva y análisis forense digital. Actualmente entrenando en TryHackMe.

---

## 🇬🇧 English

### 📋 Description
A security log analysis tool built in Python. It reads a `logs.json` file with access events, detects suspicious activity, and automatically generates a console report and a `reporte.json` file with alerts. Inspired by real SOC analyst workflows.

### ⚙️ Technologies used
- **Python 3**
- **JSON** — as input and output data format

### 🚀 How to install and use

**1. Clone the repository:**
```bash
git clone https://github.com/luninpotrer-png/analizador-logs.git
cd analizador-logs
```

**2. Run the program:**
```bash
python main.py
```

**3. The program automatically:**
- Reads the `logs.json` file
- Displays the report in console
- Saves the report to `reporte.json`

### 📊 Detected events
| Event | Description |
|-------|-------------|
| `ACCESO_EXITOSO` | Successful login |
| `INTENTO_ACCEDER` | Failed access attempt |
| `CUENTA_BLOQUEADA` | Account blocked due to attempts |
| `CUENTA_INEXISTENTE` | Attempt with unregistered user |

### ⚠️ Automatic alerts
- 3 or more failed attempts
- Blocked accounts detected
- Attempts with non-existent accounts

### 👨‍💻 About the author
I'm Owen, a Computer Engineering student from Peru, self-taught and passionate about programming and cybersecurity. This project is part of my personal practice focused on defensive security and digital forensic analysis. Currently training on TryHackMe.

---

> ⭐ Si te gustó el proyecto no olvides dejar una estrella / If you liked the project don't forget to leave a star!