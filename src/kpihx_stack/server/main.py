from pathlib import Path
import yaml
import typer
from typing import Optional

from .server import MiniServer
from .app import api

app = typer.Typer()


def _load_config() -> dict:
    cfg_path = Path(__file__).resolve().parent / "config.yml"
    if cfg_path.exists():
        with open(cfg_path, "r") as f:
            return yaml.safe_load(f) or {}
    return {}


@app.command()
def run(
    host: Optional[str] = typer.Option(None, help="Host/IP to bind the server to."),
    port: Optional[int] = typer.Option(None, help="Port to bind the server to."),
    max_requests: Optional[int] = typer.Option(None, help="Max requests to serve before stopping (useful for tests)."),
    verbose: bool = typer.Option(False, "-v", "--verbose", help="Enable verbose server logs."),
):
    """Run the MiniServer. CLI options override `config.yml` values when provided."""
    cfg = _load_config().get("server", {})
    cfg_host = cfg.get("host", "127.0.0.1")
    cfg_port = cfg.get("port", 9999)
    recv_buffer = cfg.get("recv_buffer", 65536)
    cfg_max_requests = cfg.get("max_requests", None)

    host = host or cfg_host
    port = port or cfg_port
    max_requests = max_requests if max_requests is not None else cfg_max_requests

    MiniServer(host=host, port=port, app=api, max_requests=max_requests, recv_buffer=recv_buffer, verbose=verbose).run()


def main():
    app()


if __name__ == "__main__":
    main()