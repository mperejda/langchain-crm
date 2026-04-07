"""
CRM Service — persistent contact store backed by contacts.json
Mirrors CrmService.cs from the Semantic Kernel version.
"""
import json
import uuid
from pathlib import Path
from datetime import datetime
from typing import Optional

CONTACTS_FILE = Path(__file__).parent / "data" / "contacts.json"


def _load() -> list[dict]:
    if CONTACTS_FILE.exists():
        return json.loads(CONTACTS_FILE.read_text())
    return []


def _save(contacts: list[dict]) -> None:
    CONTACTS_FILE.parent.mkdir(exist_ok=True)
    CONTACTS_FILE.write_text(json.dumps(contacts, indent=2))


def add_contact(name: str, email: str = "", status: str = "lead", notes: str = "") -> dict:
    contacts = _load()
    contact = {
        "id": str(uuid.uuid4())[:8],
        "name": name,
        "email": email,
        "status": status,
        "notes": notes,
        "created_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat(),
    }
    contacts.append(contact)
    _save(contacts)
    return contact


def search_contacts(query: str) -> list[dict]:
    q = query.lower()
    return [
        c for c in _load()
        if q in c["name"].lower()
        or q in c.get("email", "").lower()
        or q in c.get("notes", "").lower()
        or q in c.get("status", "").lower()
    ]


def list_contacts(status_filter: Optional[str] = None) -> list[dict]:
    contacts = _load()
    if status_filter:
        contacts = [c for c in contacts if c.get("status", "").lower() == status_filter.lower()]
    return contacts


def update_contact(contact_id_or_name: str, **fields) -> Optional[dict]:
    contacts = _load()
    target = None
    for c in contacts:
        if (c["id"] == contact_id_or_name or
                contact_id_or_name.lower() in c["name"].lower()):
            target = c
            break
    if not target:
        return None
    for k, v in fields.items():
        if k in ("name", "email", "status", "notes") and v:
            target[k] = v
    target["updated_at"] = datetime.now().isoformat()
    _save(contacts)
    return target


def delete_contact(contact_id_or_name: str) -> bool:
    contacts = _load()
    original_len = len(contacts)
    contacts = [
        c for c in contacts
        if c["id"] != contact_id_or_name
        and contact_id_or_name.lower() not in c["name"].lower()
    ]
    if len(contacts) < original_len:
        _save(contacts)
        return True
    return False
