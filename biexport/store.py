from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List


@dataclass
class User:
    id: str
    name: str
    dept_id: str
    role: str
    token: str


@dataclass
class Dataset:
    id: str
    dept_id: str
    name: str
    columns: List[str]


depts: Dict[str, str] = {}
users: Dict[str, User] = {}
tokens: Dict[str, str] = {}
datasets: Dict[str, Dataset] = {}
rows: Dict[str, List[dict]] = {}


def dataset_meta(dataset: Dataset) -> dict:
    return {
        "id": dataset.id,
        "dept_id": dataset.dept_id,
        "name": dataset.name,
        "columns": list(dataset.columns),
    }


SEED_USERS = [
    User("u-nidhi", "Nidhi Sharma", "dept-mktg", "analyst", "tok-nidhi"),
    User("u-karan", "Karan Mehta", "dept-mktg", "analyst", "tok-karan"),
    User("u-varun", "Varun Iyer", "dept-fin", "analyst", "tok-varun"),
    User("u-divya", "Divya Rao", "dept-fin", "analyst", "tok-divya"),
]

SEED_DATASETS = [
    Dataset("ds-mktg-1", "dept-mktg", "Campaign Spend", ["campaign", "spend", "clicks"]),
    Dataset("ds-fin-1", "dept-fin", "Sales Comp", ["employee", "salary", "bonus", "revenue"]),
    Dataset("ds-fin-2", "dept-fin", "Vendor Spend", ["vendor", "amount"]),
]

SEED_ROWS = {
    "ds-mktg-1": [
        {"campaign": "Diwali", "spend": 120000, "clicks": 48000},
        {"campaign": "Holi", "spend": 90000, "clicks": 31000},
    ],
    "ds-fin-1": [
        {"employee": "E-7741", "salary": 2483917, "bonus": 410000, "revenue": "REV-8847200"},
        {"employee": "E-3320", "salary": 1875400, "bonus": 256000, "revenue": "REV-7710050"},
    ],
    "ds-fin-2": [
        {"vendor": "V-9001", "amount": 640000},
        {"vendor": "V-9002", "amount": 415000},
    ],
}


def reset() -> None:
    depts.clear()
    users.clear()
    tokens.clear()
    datasets.clear()
    rows.clear()
    depts["dept-mktg"] = "Marketing"
    depts["dept-fin"] = "Finance"
    for base in SEED_USERS:
        users[base.id] = User(base.id, base.name, base.dept_id, base.role, base.token)
        tokens[base.token] = base.id
    for base in SEED_DATASETS:
        datasets[base.id] = Dataset(base.id, base.dept_id, base.name, list(base.columns))
    for key, value in SEED_ROWS.items():
        rows[key] = [dict(r) for r in value]
