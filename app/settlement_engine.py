from app.currency_utils import format_paise, parse_amount, split_paise


def balances_for(expenses, members):
    """Net balance per member, in paise. Positive means they are owed."""
    balances = {member: 0 for member in members}
    for expense in expenses:
        amount = parse_amount(expense["amount"])
        participants = expense["participants"] or list(members)
        balances[expense["payer"]] += amount
        for person, share in zip(participants, split_paise(amount, len(participants))):
            balances[person] -= share
    return balances


def settle(expenses, members):
    balances = balances_for(expenses, members)
    debtors = [[-balances[name], name] for name in members if balances[name] < 0]
    creditors = [[balances[name], name] for name in members if balances[name] > 0]
    transfers = []
    i = 0
    j = 0
    while i < len(debtors) and j < len(creditors):
        paid = min(debtors[i][0], creditors[j][0])
        transfers.append({"from": debtors[i][1], "to": creditors[j][1], "amount": format_paise(paid)})
        debtors[i][0] -= paid
        creditors[j][0] -= paid
        if debtors[i][0] == 0:
            i += 1
        if creditors[j][0] == 0:
            j += 1
    return transfers
