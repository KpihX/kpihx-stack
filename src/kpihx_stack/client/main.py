import typer
from pathlib import Path
import yaml
from .client import get

app = typer.Typer()


def _load_config():
    cfg_path = Path(__file__).resolve().parent / "config.yml"
    if cfg_path.exists():
        with open(cfg_path, "r") as f:
            return yaml.safe_load(f) or {}
    return {}


@app.command()
def run(url: str | None = None):
    """Call the server GET endpoint at URL (or from client config) and print the raw response."""
    if url is None:
        cfg = _load_config().get("server", {})
        host = cfg.get("host", "127.0.0.1")
        port = cfg.get("port", 9999)
        url = f"http://{host}:{port}/status"

    response = get(url)
    print(url)
    print()
    print(response)


def main():
    app()


if __name__ == "__main__":
    main()