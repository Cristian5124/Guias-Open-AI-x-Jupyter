# Guías: Hello World AI (Guía 1 — 4)

Repositorio con ejemplos y notebooks para el curso "IA en el Aula — Nivel Avanzado" (Profesor: Luis Daniel Benavides Navarro).

Este README resume la implementación de las guías 1 y 2 y referencia las notebooks de las guías 3 y 4 que ya están incluidas en la carpeta `jupyterguides`.

---

## Estructura del repositorio

- `hello_ai/` — Script de ejemplo para Guía 1 (`hello_ai.py`) y archivo `.env`.
- `hello_ai_vscode/` — Notebooks y setup para Guía 2 (`setup_hello_ai.ipynb`, `hello_ai.ipynb`) y `.env`.
- `jupyterguides/` — Notebooks de Guía 3 y Guía 4:
  - `Guia3_IntroAPIsAI_Notebook.ipynb`
  - `Guia4_Introduccion_LangChain_OpenAI.ipynb`

---

## Guía 1 — Hello World AI con Python y la API de OpenAI

Resumen: Conectar un script Python a la API de OpenAI y solicitar una respuesta tipo "Hello World".

Pasos principales:

1. Requisitos previos
   - Python 3.10 o superior.
   - Cuenta y clave API de OpenAI.

2. Crear entorno virtual y dependencias (ejemplo Windows - `cmd.exe`):

```bat
mkdir hello_ai
cd hello_ai
python -m venv venv
venv\Scripts\activate
pip install openai python-dotenv
```

3. Configurar la clave API

Crear `.env` en `hello_ai/` con:

```
OPENAI_API_KEY=su_clave_aqui
```

4. Ejecutar el script

```bat
python hello_ai.py
```

Archivo clave: `hello_ai/hello_ai.py` — este script inicializa el cliente de OpenAI con la variable `OPENAI_API_KEY`, manda un `prompt` al modelo y muestra la respuesta.

Captura:

![Guía 1](screenshots/guia1.png)

---

## Guía 2 — Hello World AI en Jupyter Notebook en VS Code

Resumen: Configurar un entorno Jupyter dentro de VS Code, instalar dependencias y ejecutar el notebook `hello_ai.ipynb`.

Pasos principales:

1. Requisitos: VS Code (>=1.85), extensiones Python y Jupyter, Python 3.10+.

2. Desde el terminal integrado de VS Code o desde el notebook `setup_hello_ai.ipynb`, instalar:

```py
%pip install openai python-dotenv jupyter ipykernel
python -m ipykernel install --user --name hello_ai_vscode
```

3. Crear `.env` en `hello_ai_vscode/` con la clave:

```
OPENAI_API_KEY=su_clave_aqui
```

4. Abrir y ejecutar `hello_ai_vscode/hello_ai.ipynb` usando el kernel `hello_ai_vscode`.

Captura:

![Guía 2](screenshots/guia2.png)

---

## Guía 3 — Notebook: Introducción a APIs AI

Archivo: `jupyterguides/Guia3_IntroAPIsAI_Notebook.ipynb`

Breve: Notebook con ejemplos y explicaciones sobre uso de APIs de IA en entorno Jupyter. Abra el archivo en VS Code o Jupyter Lab y ejecute las celdas.

Captura:

![Guía 3](screenshots/guia3.png)

---

## Guía 4 — Notebook: Introducción a LangChain y OpenAI

Archivo: `jupyterguides/Guia4_Introduccion_LangChain_OpenAI.ipynb`

Breve: Notebook centrado en LangChain, ejemplos de encadenamiento y uso con OpenAI. Revisar celdas, instalar dependencias adicionales si es necesario.

Captura:

![Guía 4](screenshots/guia4.png)

---