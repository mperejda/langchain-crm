"""
LangChain Tools — the equivalent of SK Plugins.
Each @tool function is automatically discovered by the agent.
"""
import json
from langchain.tools import tool
from crm_service import (
    add_contact, search_contacts, list_contacts,
    update_contact, delete_contact
)
from knowledge_base import search_knowledge_base, list_all_policies


# ── CRM Tools ────────────────────────────────────────────────────────────────

@tool
def crm_add_contact(name: str, email: str = "", status: str = "lead", notes: str = "") -> str:
    """
    Add a new contact to the CRM.
    Parameters:
      name   — full name (required)
      email  — email address (optional)
      status — one of: lead, prospect, customer, inactive (default: lead)
      notes  — any notes about the contact (optional)
    """
    contact = add_contact(name, email, status, notes)
    return f"✅ Added contact: {contact['name']} (ID: {contact['id']}, Status: {contact['status']})"


@tool
def crm_search_contacts(query: str) -> str:
    """
    Search CRM contacts by name, email, status, or notes.
    Returns matching contacts as a formatted list.
    """
    results = search_contacts(query)
    if not results:
        return f"No contacts found matching '{query}'."
    lines = [f"Found {len(results)} contact(s):\n"]
    for c in results:
        lines.append(
            f"  • {c['name']} (ID: {c['id']})\n"
            f"    Email: {c.get('email') or 'N/A'} | Status: {c['status']}\n"
            f"    Notes: {c.get('notes') or 'None'}\n"
            f"    Updated: {c['updated_at'][:10]}"
        )
    return "\n".join(lines)


@tool
def crm_list_contacts(status_filter: str = "") -> str:
    """
    List all CRM contacts, optionally filtered by status.
    status_filter options: lead, prospect, customer, inactive, or empty for all.
    """
    contacts = list_contacts(status_filter or None)
    if not contacts:
        msg = f"No contacts with status '{status_filter}'." if status_filter else "No contacts in CRM yet."
        return msg
    lines = [f"📋 {len(contacts)} contact(s)" + (f" [{status_filter}]" if status_filter else "") + ":\n"]
    for c in contacts:
        lines.append(
            f"  • [{c['status'].upper()}] {c['name']} (ID: {c['id']})"
            + (f" — {c['email']}" if c.get("email") else "")
        )
    return "\n".join(lines)


@tool
def crm_update_contact(contact_id_or_name: str, email: str = "", status: str = "", notes: str = "") -> str:
    """
    Update an existing contact's email, status, or notes.
    Identify the contact by ID or partial name match.
    status options: lead, prospect, customer, inactive
    """
    updated = update_contact(contact_id_or_name, email=email, status=status, notes=notes)
    if not updated:
        return f"❌ Contact '{contact_id_or_name}' not found."
    return (
        f"✅ Updated: {updated['name']}\n"
        f"   Status: {updated['status']} | Email: {updated.get('email') or 'N/A'}\n"
        f"   Notes: {updated.get('notes') or 'None'}"
    )


@tool
def crm_delete_contact(contact_id_or_name: str) -> str:
    """
    Delete a contact from the CRM by ID or partial name match.
    """
    success = delete_contact(contact_id_or_name)
    if success:
        return f"✅ Contact '{contact_id_or_name}' deleted."
    return f"❌ Contact '{contact_id_or_name}' not found."


# ── Knowledge Base Tools ─────────────────────────────────────────────────────

@tool
def kb_search_policy(query: str) -> str:
    """
    Search the internal knowledge base for company policies.
    Use this when the user asks about policies, rules, procedures, or guidelines.
    Examples: follow-up policy, lead qualification, data privacy, deal closing rules.
    """
    return search_knowledge_base(query)


@tool
def kb_list_all_policies() -> str:
    """
    Return all company policies from the knowledge base.
    Use this when the user asks to see all policies or wants a full policy overview.
    """
    return list_all_policies()


# Expose all tools as a list for the agent
ALL_TOOLS = [
    crm_add_contact,
    crm_search_contacts,
    crm_list_contacts,
    crm_update_contact,
    crm_delete_contact,
    kb_search_policy,
    kb_list_all_policies,
]
