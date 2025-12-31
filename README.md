# 🚀 kpihx-stack

![Python](https://img.shields.io/badge/python-3.11-blue) ![License](https://img.shields.io/badge/license-MIT-green)

Un petit projet pédagogique contenant :

- un serveur HTTP-like minimal (`kpihx_stack.server`)
- une CLI client minimale (`kpihx_stack.client`)

Objectif : comprendre et expérimenter un serveur socket simple, une API minimale et la containerisation Docker.

---

## ⚡ Sommaire

- Aperçu
- Prise en main rapide (avec `uv`)
- Usage Docker (build & run, exemple client)
- Configuration (où et comment modifier)
- Tests
- Suggestions d'amélioration

---

## 🧩 Aperçu

Structure principale :

```
src/kpihx_stack/
├── client/
│   ├── main.py       # CLI Typer
│   └── client.py     # petit client socket
└── server/
    ├── main.py       # CLI Typer
    ├── server.py     # MiniServer (socket accept/handle)
    ├── app.py        # wiring routes
    └── api.py        # MiniAPI (routing + responses)

tests/                 # tests unitaires
Dockerfile.server
Dockerfile.client
docker-compose.yml
```

---

## ▶️ Prise en main rapide (avec `uv`) — recommandé pour développement

Prérequis : Python 3.11+, `uv` (optionnel pour orchestration simple).

1) Initialiser l'environnement et installer en editable :

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .[dev]
```

2) (optionnel) `uv sync` si vous utilisez `uv` pour orchestrer :

```bash
uv sync
```

3) Lancer le serveur via `uv` ou directement :

```bash
uv run server
# ou
python -m kpihx_stack.server.main --host 0.0.0.0 --port 9999
```

4) Lancer le client :

```bash
uv run client
# ou
python -m kpihx_stack.client.main run --url http://127.0.0.1:9999/status
```

Note : `uv` n'est pas obligatoire — il facilite juste la gestion des tâches locales.

---

## 🐳 Usage Docker (compose + commande client)

Construire et démarrer avec `docker compose` (recommandé) :

```bash
docker compose up -d --build
```

Exécuter le client depuis un container qui réutilise le réseau du container `server` :

```bash
docker run --rm --network container:server kpihx-client --url http://127.0.0.1:9999/status
```

Pourquoi :

- Le serveur est typiquement configuré pour binder `0.0.0.0` à l'intérieur du container (toutes les interfaces). `0.0.0.0` n'est pas une adresse à utiliser côté client.
- En partageant le namespace réseau (`--network container:server`) le client voit `127.0.0.1` pointer vers le serveur.

Alternatives réseau :

- Créer un réseau Docker user-defined et exécuter client et server dessus, puis utiliser `http://server:9999`.
- Sur Linux, `--network host` est une option pour que le container utilise le réseau de l'hôte.

Changer le port exposé : si vous changez le port interne, adaptez aussi le mapping Docker `-p HOST:CONTAINER` lors du `docker run` ou dans `docker-compose.yml`.

---

## ⚙️ Configuration — où ajuster

- Valeurs par défaut :
  - `src/kpihx_stack/server/config.yml` — `server.host`, `server.port`, `recv_buffer`, `max_requests`
  - `src/kpihx_stack/client/config.yml` — `server.host`, `server.port`, `recv_buffer`
- Priorité : CLI options (Typer) > config.yml > defaults in code

Exemples :

```bash
python -m kpihx_stack.server.main --host 0.0.0.0 --port 8080
python -m kpihx_stack.client.main run --url http://127.0.0.1:8080/status
```

Notes pratiques :

- Si vous voulez que le server bind à toutes les interfaces dans Docker, utilisez `--host 0.0.0.0` ou mettez `server.host: 0.0.0.0` dans `config.yml`.
- Pour tests, utiliser `--max-requests` permet d'arrêter le serveur après N requêtes (utile en CI/test unitaire).

---

## ✅ Tests

Localement :

```bash
uv run pytest
```

Points :

- Les tests utilisent en général un serveur démarré sur port dynamique pour éviter les collisions.
- Ajouter des tests d'intégration (e.g. démarrer le serveur dans un subprocess et appeler via socket) renforce la couverture.

---

## 💡 Améliorations suggérées

- CI / GitHub Actions : exécuter `pytest`, linters (`ruff`/`flake8`), et build d'images Docker.
- Docker : ajouter un `HEALTHCHECK` dans `Dockerfile.server` et `docker-compose` healthcheck pour orchestration plus robuste.
- Entrypoint et variables d'environnement : accepter `PORT`/`HOST` via env vars pour faciliter override en container.
- Tests supplémentaires : endpoints non-existants (404), méthodes non autorisées (405), tests de charge minimale.
- Logging & observabilité : exposer logs plus structurés (JSON) ou ajouter un endpoint `/metrics` si vous voulez Prometheus.
- Documentation : ajouter `docs/` avec exemple d'API, spec minimal, et exemples `curl`.
- Packaging : ajouter `make` ou `scripts/` (e.g. `scripts/run-docker.sh`) pour automatiser build/run.

Exemple rapide d'amélioration Docker (HEALTHCHECK) :

```dockerfile
HEALTHCHECK --interval=10s --timeout=2s CMD wget -qO- http://127.0.0.1:9999/status || exit 1
```

---

## 🧾 Checklist rapide pour contribution

- [ ] Ajouter tests unitaires pour toute nouvelle fonctionnalité
- [ ] Documenter comportments modifiés dans `README` ou `docs/`
- [ ] Ajouter un fichier `LICENSE` (MIT conseillé pour ce projet pédagogique)

---

## 📨 Contact / Aide

Ivann KAMDEM — kapoivha@gmail.com

---
