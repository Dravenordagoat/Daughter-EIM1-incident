import subprocess
import sys

from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
CLI_PATH = BASE_DIR / "daughter_cli.py"

def ask(label, default):
    val = input(f"{label} [{default}] : ").strip()
    return val if val else str(default)

def main():
    print("=== Interface Daughter IA ===")
    print("(Appuie sur Entrée pour garder la valeur par défaut, Ctrl+C pour quitter)\n")

    prompt = "~今夜的月"
    temp = "0.9"
    tokens = "140"
    seed = "42"
    save = "n"

    while True:
        try:
            prompt = ask("Prompt", prompt)
            temp = ask("Température (ex: 0.85 - 1.0)", temp)
            tokens = ask("Tokens / longueur", tokens)
            seed = ask("Seed", seed)
            save = ask("Sauvegarder dans poemes.txt ? (o/n)", save).lower()

            cmd = [
                sys.executable,
                str(CLI_PATH),
                "-p", prompt,
                "-t", temp,
                "-n", tokens,
                "-s", seed,
            ]
            if save in ("o", "oui", "y", "yes"):
                cmd.append("--save")

            print("\n--- Génération en cours ---")
            subprocess.run(cmd, cwd=BASE_DIR)
            print("---------------------------\n")

        except (KeyboardInterrupt, EOFError):
            print("\nFermeture de Daughter IA.")
            break

if __name__ == "__main__":
    main()

