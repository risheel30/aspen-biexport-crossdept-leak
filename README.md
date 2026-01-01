# biexport

A small FastAPI service for a business intelligence export platform. Analysts belong to a department and work with datasets owned by their department. They browse datasets, search the catalog, and export a dataset's rows.

## Run

```
pip install -r requirements.txt
pytest
```

## Layout

- `biexport/store.py` seeds departments, analysts, datasets, and the reporting rows.
- `biexport/app.py` has the routes.
- `biexport/auth.py` resolves the bearer token to an analyst.
- `tests/test_smoke.py` walks the normal browse, search, and export flow.
