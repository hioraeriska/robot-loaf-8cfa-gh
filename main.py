"""Write the entry image to /output/entry.png."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path("/output/entry.png")


def main() -> None:
    data = (HERE / "picture.jpg").read_bytes()
    if len(data) > 1_048_576:
        raise ValueError("image exceeds 1 MiB gate")
    if data[:3] != b"\xff\xd8\xff":
        raise ValueError("picture.jpg is not a JPEG")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_bytes(data)


if __name__ == "__main__":
    main()
