"""
Knowledge Base — RAG-lite policy store.
Mirrors KnowledgeBasePlugin.cs from the Semantic Kernel version.
Uses simple keyword similarity; swap in FAISS/Chroma for real vector search.
"""

POLICIES = [
    {
        "title": "Follow-Up Policy",
        "content": (
            "All new leads must be followed up within 48 hours of initial contact. "
            "After the first follow-up, schedule a second touchpoint within one week. "
            "Leads that go cold (no response in 30 days) should be marked as 'inactive'. "
            "Always log follow-up notes in the contact record."
        ),
    },
    {
        "title": "Lead Qualification Policy",
        "content": (
            "Leads are qualified using the BANT framework: Budget, Authority, Need, Timeline. "
            "A lead must meet at least 3 of 4 BANT criteria to be promoted to 'prospect'. "
            "Unqualified leads stay in 'lead' status for a maximum of 60 days before review."
        ),
    },
    {
        "title": "Contact Privacy Policy",
        "content": (
            "Customer data must never be shared externally without explicit written consent. "
            "Email addresses are used solely for CRM communication. "
            "Contacts may request data deletion at any time — respond within 7 business days."
        ),
    },
    {
        "title": "Deal Closing Policy",
        "content": (
            "All deals over $10,000 require manager approval before closing. "
            "Discounts beyond 15% must be approved by the sales director. "
            "Closed deals should be marked 'customer' in the CRM within 24 hours of signing."
        ),
    },
]


def search_knowledge_base(query: str) -> str:
    """Return the most relevant policy snippet for the query."""
    q = query.lower()
    scored = []
    for policy in POLICIES:
        score = sum(
            1 for word in q.split()
            if word in policy["title"].lower() or word in policy["content"].lower()
        )
        scored.append((score, policy))

    scored.sort(key=lambda x: x[0], reverse=True)
    best_score, best_policy = scored[0]

    if best_score == 0:
        return "No relevant policy found for that query."

    return f"**{best_policy['title']}**\n{best_policy['content']}"


def list_all_policies() -> str:
    return "\n\n".join(f"**{p['title']}**\n{p['content']}" for p in POLICIES)
