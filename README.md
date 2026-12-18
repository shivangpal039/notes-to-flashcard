
<div align="center">

#  notes-to-flashcard

### Turn your study notes into intelligent Q&A flashcards

A lightweight, cross-platform Python CLI that transforms raw study notes into structured, validated JSON flashcards using Google's Gemini API.

<br/>

![PyPI Version](https://img.shields.io/badge/PyPI-v0.1.2-FFB400?style=for-the-badge&logo=pypi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10%2B-1B2340?style=for-the-badge&logo=python&logoColor=white)
![Gemini](https://img.shields.io/badge/Powered%20By-Gemini-4285F4?style=for-the-badge&logo=google&logoColor=white)
![Pydantic](https://img.shields.io/badge/Schema-Pydantic-D7263D?style=for-the-badge)

[PyPI](https://pypi.org/project/notes-to-flashcard/) · [GitHub](https://github.com/shivangpal039) · [Python](https://www.python.org/)

</div>

---

##  Overview

**notes-to-flashcard** is a command-line tool designed to make active learning easier.

It takes your study material as inline text or a `.txt` file, processes it using Google's Gemini API, and generates structured Question & Answer flashcards in JSON format.

The generated output is validated using **Pydantic**, ensuring consistent and reliable data structures.

###  Key Features

- **AI-Powered Generation:** Uses Google's Gemini API to generate meaningful Q&A flashcards.
- **Multiple Input Sources:** Accepts inline text or local `.txt` files.
- **Structured JSON Output:** Generates clean, machine-readable flashcards.
- **Data Validation:** Uses Pydantic to validate generated responses.
- **Model Customization:** Supports custom Gemini models through `--model` and `GEMINI_MODEL`.
- **Automatic Model Fallback:** Handles model availability issues with automatic fallback across candidate Gemini models on HTTP 404 responses.
- **Flexible Output:** Prints JSON to the terminal or saves it to a specified file.
- **Cross-Platform:** Supports Windows, macOS, and Linux.
- **Easy Installation:** Available globally through PyPI.

---

##  System Requirements & Compatibility

| Layer | Supported Targets | Details |
| --- | --- | --- |
| Operating System | Windows 10/11, macOS, Linux | Cross-platform CLI |
| Python | 3.10+ | Python runtime |
| Package Manager | pip | Standard Python installation |
| Core Dependencies | `google-genai`, `pydantic` | Installed automatically |
| Input | Inline text, `.txt` | UTF-8 encoded |
| Output | JSON | Terminal or file |
| CLI | Windows CMD, PowerShell, macOS Terminal, Linux Shell | Registered console entry point |

Works with standard Python installations, virtual environments, Anaconda, and Conda environments.

---

##  Installation

### 1. Install from PyPI

The recommended installation method:

```bash
pip install notes-to-flashcard
```

### 2. Verify Installation

```bash
notes-to-flashcard --help
```

### 3. Configure Gemini API Key

The tool requires a Google Gemini API key.

Get your API key from:

**[Google AI Studio](https://aistudio.google.com/apikey)**

Set the environment variable before running the CLI.

**Windows (CMD):**

```cmd
set GEMINI_API_KEY=your_api_key
```

**Windows (PowerShell):**

```powershell
$env:GEMINI_API_KEY="your_api_key"
```

**macOS / Linux:**

```bash
export GEMINI_API_KEY="your_api_key"
```

> **Security:** Never hardcode your API key or commit it to a public repository.

---

##  Usage

### 1. Generate Flashcards from Inline Text

```bash
notes-to-flashcard --text "Photosynthesis is the process by which green plants convert sunlight into chemical energy."
```

### 2. Generate Flashcards from a Text File

```bash
notes-to-flashcard --file notes.txt
```

### 3. Save Output to a JSON File

```bash
notes-to-flashcard --file notes.txt --out flashcards.json
```

Missing parent directories for the output file are created automatically.

### 4. Specify a Gemini Model

```bash
notes-to-flashcard --file notes.txt --model gemini-2.5-flash
```

### 5. Configure Model Using Environment Variable

```bash
set GEMINI_MODEL=gemini-2.5-flash
```

On macOS/Linux:

```bash
export GEMINI_MODEL=gemini-2.5-flash
```

The `--model` option allows a per-command model override, while `GEMINI_MODEL` provides an environment-level default.

---

##  Example JSON Output

The generated flashcards follow a structured Q&A format.

```json
[
  {
    "question": "What is photosynthesis?",
    "answer": "The process by which green plants convert light energy into chemical energy."
  },
  {
    "question": "Which pigment absorbs sunlight during photosynthesis?",
    "answer": "Chlorophyll."
  },
  {
    "question": "Where does photosynthesis primarily occur?",
    "answer": "In the chloroplasts of plant cells."
  }
]
```

*The exact output structure and number of cards depend on the generated response and package schema.*

---

##  Technology Stack

| Technology | Purpose |
| --- | --- |
| Python 3.10+ | Core implementation |
| Google Gemini API | AI-powered flashcard generation |
| `google-genai` | Official Google GenAI Python SDK |
| Pydantic | Structured data validation |
| JSON | Standardized output format |
| PyPI | Package distribution |

---

##  How It Works

```text
       STUDY NOTES
            |
            v
    +----------------+
    |  CLI Interface |
    +----------------+
            |
            v
    +----------------+
    |  Input Parser  |
    +----------------+
            |
            v
    +----------------+
    |  Gemini API    |
    |  Processing    |
    +----------------+
            |
            v
    +----------------+
    | JSON Response  |
    +----------------+
            |
            v
    +----------------+
    | Pydantic       |
    | Validation     |
    +----------------+
            |
            v
    +----------------+
    | Q&A Flashcards |
    +----------------+
            |
            v
      JSON / STDOUT
```

---

##  Use Cases

- Convert lecture notes into revision flashcards.
- Prepare for university examinations.
- Generate quick revision material from textbooks.
- Transform technical documentation into Q&A.
- Create structured study datasets.
- Integrate flashcard generation into learning applications.

---

##  Future Improvements

Potential directions for future development:

- [ ] Export flashcards to Anki-compatible formats.
- [ ] Support PDF and DOCX input.
- [ ] Add flashcard difficulty levels.
- [ ] Support multiple languages.
- [ ] Add customizable flashcard generation settings.
- [ ] Provide CSV export.
- [ ] Introduce interactive quiz mode.

---

##  Author

**Shivang Pal**

Python Developer | MERN Stack Developer | AI/ML Enthusiast

- **GitHub:** [@shivangpal039](https://github.com/shivangpal039)
- **LinkedIn:** [Shivang Pal](https://www.linkedin.com/in/shivang-pal-515876331/)
- **PyPI:** [notes-to-flashcard](https://pypi.org/project/notes-to-flashcard/)

---

##  Package

[![PyPI](https://img.shields.io/pypi/v/notes-to-flashcard?style=flat-square&logo=pypi)](https://pypi.org/project/notes-to-flashcard/)
[![Python Versions](https://img.shields.io/pypi/pyversions/notes-to-flashcard?style=flat-square&logo=python)](https://pypi.org/project/notes-to-flashcard/)
[![Downloads](https://img.shields.io/pypi/dm/notes-to-flashcard?style=flat-square)](https://pypi.org/project/notes-to-flashcard/)

---

<div align="center">

**Made with ❤️ by Shivang Pal**

*Turn notes into knowledge. Learn smarter, not harder.*

</div>
