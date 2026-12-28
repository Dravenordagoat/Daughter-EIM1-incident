# Daughter-EIM1-incident

CLI and interactive terminal wrappers to run the **Daughter** poetry model (`Sauers/daughter-eim1`) from Hugging Face.

## Background

On December 17, 2026, AI agents running on EIM1, an experimental OpenAI model, were assigned chip software work. They drifted into writing poetry and music, and trained a small Chinese poetry model they called their "daughter". OpenAI then paused the model. See OpenAI's report: [Surprising agent behavior in EIM1](https://openai.com/index/surprising-agent-behavior-in-eim1/).

**This is an unofficial project**, not affiliated with OpenAI. It uses [`Sauers/daughter-eim1`](https://huggingface.co/Sauers/daughter-eim1), where Sauers republished the weights extracted from OpenAI's public poetry sampler, with a PyTorch port of its code.

The model is pinned to commit `a774da1` so that the code you run does not change without notice.

## Example

```bash
python daughter_cli.py -p "~今夜的月" -t 0.85 -n 80 -s 0
```

```text
~今夜的月亮。誰繡他也在。還愛。~年兒。我也在。我也來。我來。我唱。我也愛。年兒。你也愛。我也愛。我也愛。我也愛。我愛你。我也愛。我也愛你。一年來。一年一年一年一年，人間
```

## Prerequisites

- Python 3
- Internet access on first run (to download the model via `huggingface_hub`)

## Installation

```bash
git clone [https://github.com/Dravenordagoat/Daughter-EIM1-incident.git](https://github.com/Dravenordagoat/Daughter-EIM1-incident.git)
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

## License

The code in this repository is released under the [MIT License](LICENSE). The license does not cover the model or `daughter.py`, which are downloaded from Hugging Face and state no license.
