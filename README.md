# Daughter-EIM1-incident

CLI and interactive terminal wrappers to run the **Daughter** poetry model (`Sauers/daughter-eim1`) from Hugging Face.

## Prerequisites

- Python 3
- Internet access on first run (to download the model via `huggingface_hub`)

## Installation

```bash
git clone https://github.com/Dravenordagoat/Daughter-EIM1-incident.git
cd Daughter-EIM1-incident

python3 -m venv .venv
source .venv/bin/activate        # bash / zsh
# source .venv/bin/activate.fish # fish

pip install -r requirements.txt
```
## Usage

### Interactive interface (`daughter_ui.py`)

```bash
python daughter_ui.py
```

Prompts you for the initial text, temperature, length (tokens), seed, and whether to save the output to `poemes.txt`. Press `Ctrl+C` to quit.

### Command line (`daughter_cli.py`)

```bash
python daughter_cli.py -p "~今夜的月" -t 0.85 -n 120 -s 42 --save
```

| Option | Description | Default |
| :--- | :--- | :--- |
| `-p`, `--prompt` | Starting prompt for the poem | `~今夜的月` |
| `-t`, `--temp` | Temperature | `0.85` |
| `-n`, `--tokens` | Max tokens / length | `120` |
| `-s`, `--seed` | Random seed | `0` |
| `--save` | Appends the generated poem to `poemes.txt` | disabled |

## Project Structure

- `daughter_cli.py` : command-line generation script
- `daughter_ui.py` : interactive wrapper (calls the CLI using `sys.executable` and absolute paths)
- `requirements.txt` : Python dependencies (`huggingface_hub`, `torch`, `safetensors`, `numpy`)
