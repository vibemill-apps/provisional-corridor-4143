"""
Utility functions for ReceiptSplit — the AI expense splitter.
"""

import re

def parse_receipt_text(raw_text: str) -> dict:
    """
    Naive receipt parser — extracts dollar amounts and items from raw OCR-like text.
    Returns a dict with 'total', 'items' list, and 'paid_by' if detected.
    This is a simple heuristic; the heavy lifting is done by the LLM.
    """
    result = {
        "total": None,
        "items": [],
        "paid_by": None,
    }

    # Try to find total
    total_match = re.search(r'(?:total|sum|amount)[:$\s]*([\d]+\.?[\d]*)', raw_text, re.IGNORECASE)
    if total_match:
        result["total"] = float(total_match.group(1))

    # Try to find paid-by
    paid_match = re.search(r'(?:paid\s*(?:by|via)?\s*:?\s*)([A-Za-z]+)', raw_text, re.IGNORECASE)
    if paid_match:
        result["paid_by"] = paid_match.group(1).strip()

    # Find dollar amounts with item context
    item_pattern = re.findall(r'([A-Za-z][A-Za-z\s]+?)\s*[\$]?([\d]+\.?[\d]*)', raw_text)
    for item_name, price_str in item_pattern:
        if item_name.lower().strip() not in ('total', 'sum', 'amount', 'subtotal', 'tax'):
            try:
                result["items"].append({
                    "name": item_name.strip(),
                    "price": float(price_str)
                })
            except ValueError:
                pass

    return result


def format_venmo_message(amount: float, from_person: str, to_person: str, reason: str = "shared expenses") -> str:
    """
    Generate a Venmo-ready payment note.
    """
    note = f"{reason} — thanks!"
    return f"Venmo @{from_person} → @{to_person}: ${amount:.2f} for {note}"


def suggest_settlements(debts: dict) -> list:
    """
    Given a dict of {person: net_balance} (positive means owed money),
    produce a minimal list of settlement transactions.
    Returns list of strings like 'Alex owes Jamie $15.00'.
    """
    creditors = {k: v for k, v in debts.items() if v > 0}
    debtors = {k: -v for k, v in debts.items() if v < 0}

    settlements = []
    for debtor, owed in sorted(debtors.items(), key=lambda x: -x[1]):
        for creditor, credit in sorted(creditors.items(), key=lambda x: -x[1]):
            if owed <= 0 or credit <= 0:
                continue
            amount = min(owed, credit)
            if amount > 0.01:
                settlements.append(f"{debtor} owes {creditor} ${amount:.2f}")
                owed -= amount
                creditors[creditor] -= amount
            if owed <= 0:
                break
    return settlements
