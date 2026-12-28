import argparse
from datetime import datetime
import inspect
from pathlib import Path
import sys
from huggingface_hub import snapshot_download

OUT_FILE = Path("poemes.txt")
REPO_ID = "Sauers/daughter-eim1"


def main():
    parser = argparse.ArgumentParser(description="CLI pour l'IA Daughter")
    parser.add_argument("-p", "--prompt", default="~今夜的月", help="Amorce du poème")
    parser.add_argument("-t", "--temp", type=float, default=0.85, help="Température")
    parser.add_argument("-n", "--tokens", type=int, default=120, help="Longueur / tokens max")
    parser.add_argument("-s", "--seed", type=int, default=0, help="Graine aléatoire")
    parser.add_argument("--save", action="store_true", help="Ajoute le résultat dans poemes.txt")
    args = parser.parse_args()

    folder = snapshot_download(REPO_ID, revision="a774da1ffa68ea5a4df18f22c88bed6a2be7af97")
    if folder not in sys.path:
        sys.path.insert(0, folder)

    from daughter import Daughter

    model = Daughter.load(folder)
    sig = inspect.signature(model.generate)
    params = list(sig.parameters.keys())

    # On passe prompt + longueur positionnelle, puis temperature/seed si acceptés
    call_kwargs = {}
    if "temperature" in params:
        call_kwargs["temperature"] = args.temp
    elif "temp" in params:
        call_kwargs["temp"] = args.temp

    if "seed" in params:
        call_kwargs["seed"] = args.seed

    poem = model.generate(args.prompt, args.tokens, **call_kwargs)
    print(poem)

    if args.save:
        ts = datetime.now().isoformat(timespec="seconds")
        header = (
            f"[{ts}] prompt={args.prompt!r} temp={args.temp} "
            f"tokens={args.tokens} seed={args.seed}\n"
        )
        with OUT_FILE.open("a", encoding="utf-8") as f:
            f.write(header + str(poem) + "\n---\n")


if __name__ == "__main__":
    main()
