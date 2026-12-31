# LangGraph Greeting Example

A small Python example that demonstrates how to build and run a sequential
LangGraph state graph.

## Overview

The graph defines a shared `State` containing:

- `name`: the name supplied when the graph is invoked
- `greeting`: the greeting produced by the graph nodes

The execution path is:

```text
START -> greeting1 -> greeting2 -> END
```

`greeting1` creates a greeting using the supplied name. `greeting2` then replaces
it with a greeting for `rahul`. The compiled graph is invoked with `mohan`, so
the final greeting state is:

```python
{
    "name": "mohan",
    "greeting": "hello rahul, how are you",
}
```

The script also prints an ASCII representation of the graph and saves a Mermaid
PNG diagram to `graph.png`.

## Project files

- `graph.py` - builds, compiles, invokes, and visualizes the graph
- `requirements.txt` - Python dependencies
- `graph.png` - generated graph visualization

## Requirements

- Python 3.9 or newer
- A virtual environment is recommended

## Setup

From the project directory in a terminal:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If PowerShell blocks the activation script, use:

```powershell
.\venv\Scripts\activate.bat
```

## Run

```powershell
python graph.py
```

Example output:

```text
{'name': 'mohan', 'greeting': 'hello rahul, how are you'}
```

Running the script also updates `graph.png` and prints a text representation of
the graph.

## Graph visualization

![LangGraph flow](graph.png)
