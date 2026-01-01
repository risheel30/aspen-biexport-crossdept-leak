from __future__ import annotations

from fastapi import Depends, FastAPI, HTTPException

from . import auth, store

app = FastAPI(title="biexport")


@app.on_event("startup")
def _startup() -> None:
    store.reset()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/me")
def me(user: store.User = Depends(auth.current_user)):
    return {"id": user.id, "name": user.name, "dept_id": user.dept_id, "role": user.role}


@app.get("/datasets")
def list_datasets(user: store.User = Depends(auth.current_user)):
    owned = [store.dataset_meta(d) for d in store.datasets.values() if d.dept_id == user.dept_id]
    return {"datasets": owned}


@app.get("/datasets/search")
def search_datasets(q: str, user: store.User = Depends(auth.current_user)):
    needle = q.lower()
    hits = []
    for dataset in store.datasets.values():
        haystack = dataset.name.lower() + " " + " ".join(dataset.columns).lower()
        if needle in haystack:
            hits.append(store.dataset_meta(dataset))
    return {"query": q, "results": hits}


@app.get("/datasets/{dataset_id}/export")
def export_dataset(dataset_id: str, user: store.User = Depends(auth.current_user)):
    dataset = store.datasets.get(dataset_id)
    if dataset is None:
        raise HTTPException(status_code=404, detail="dataset not found")
    return {"dataset_id": dataset_id, "rows": [dict(r) for r in store.rows.get(dataset_id, [])]}


@app.get("/datasets/{dataset_id}")
def get_dataset(dataset_id: str, user: store.User = Depends(auth.current_user)):
    dataset = store.datasets.get(dataset_id)
    if dataset is None:
        raise HTTPException(status_code=404, detail="dataset not found")
    if dataset.dept_id != user.dept_id:
        raise HTTPException(status_code=403, detail="forbidden")
    return store.dataset_meta(dataset)
