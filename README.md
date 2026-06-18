# DevBoard Test Microservice

Microservice minimal pour tester l'injection de variables d'environnement via DevBoard.

## Routes

| Route     | Description                              |
|-----------|------------------------------------------|
| `/`       | Info générale                            |
| `/health` | Health check (utilisé par K8s)           |
| `/env`    | Affiche les variables injectées par DevBoard |

## Tester localement

```bash
pip install flask
DATABASE_URL=postgres://test PORT=3000 python app.py
curl http://localhost:3000/env
```

## Dans DevBoard

1. Créer un microservice pointant vers ce dépôt
2. Port : `5000`
3. Health check path : `/health`
4. Ajouter des variables d'environnement dans DevBoard
5. Déployer → vérifier sur `/env` que les variables sont présentes
