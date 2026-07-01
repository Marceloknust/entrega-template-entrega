from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]
INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"


def main() -> None:
    print("Entrega: {{ENTREGA_NOME}}")
    print(f"Input: {INPUT_DIR}")
    print(f"Output: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()