# NetPulse

Start MongoDB locally, configure `.env`, install dependencies, and run:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Set `REPOSITORY_BACKEND=memory` to use isolated in-memory storage.

## MongoDB verification

Once MongoDB is running:

```bash
cp .env.example .env
python -c "from app.db.mongo import get_db; from app.db.collections import ensure_indexes; db = get_db(); db.command('ping'); ensure_indexes(db); print(db.list_collection_names()); print(db.devices.index_information())"
python -m pytest -q
```

The output should show `device_id_1` with `unique: true`.
