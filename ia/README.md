# Installation and Setup

This guide is divided into three main sections:
- **Installation:** A one-time process required the first time you download the project.
- **Setup:** Steps to follow each time you want to run the project.
- **Unsetup:** Steps to stop the API and exit the virtual environment when you are done.

---

## Installation

This section explains everything required the first time you download the project.

### Step 0 – Prerequisites

Make sure you have the following ready:

- **Python 3.12 or newer** — download from the [official Python website](https://www.python.org/downloads/).
- **`pip`** installed.
- **Cloned the repository** locally.
- **Terminal open** in the repository's root directory.

### Step 1 – Create a Virtual Environment

Use Python's built-in `venv` module to create a virtual environment named `.venv`, then activate it:

<details>
<summary>Windows (PowerShell)</summary>

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

</details>

<details>
<summary>Windows (CMD)</summary>

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

</details>

<details>
<summary>macOS and Linux</summary>

```bash
python3 -m venv .venv
source .venv/bin/activate
```

</details>

### Step 2 – Install Dependencies

First, upgrade `pip`:

```bash
python -m pip install --upgrade pip
```

Then install the project dependencies using **only one** of the two options below (not both):

<details>
<summary>CPU (default)</summary>

Choose this option if you do not have a compatible NVIDIA GPU or do not know whether you have one. It has slower performance than the GPU option:

```bash
python -m pip install ".[cpu]"
```

</details>

<details>
<summary>GPU (NVIDIA only)</summary>

Choose this option if you have a compatible NVIDIA GPU. It has faster performance than the CPU option:

```bash
python -m pip install ".[gpu]"
```

</details>

### Step 3 – Download AI Models

Download the required AI models before starting the API so they are available when the application needs them:

```bash
python src/download_models.py
```

---

## Setup

This section explains what you need to do every time you want to run the project after the initial installation.

### Step 1 – Activate the Virtual Environment

Activate the existing `.venv` environment.

<details>
<summary>Windows (PowerShell)</summary>

```powershell
.venv\Scripts\Activate.ps1
```

</details>

<details>
<summary>Windows (CMD)</summary>

```cmd
.venv\Scripts\activate.bat
```

</details>

<details>
<summary>macOS and Linux</summary>

```bash
source .venv/bin/activate
```

</details>

### Step 2 – Start the API

Start the API using Uvicorn.

<details>
<summary>For development</summary>

Use `--reload` to automatically restart the API whenever you make code changes.

```bash
uvicorn Controller.api:app --reload --app-dir src
```

</details>

<details>
<summary>For production</summary>

Run the API without `--reload` to prevent automatic restarts when code changes.

```bash
uvicorn Controller.api:app --app-dir src
```

</details>


---

## Unsetup

To stop the API, press `Ctrl + C`.

To deactivate the virtual environment, run:

```bash
deactivate
```