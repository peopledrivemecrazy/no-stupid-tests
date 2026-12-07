class QuotePreview:
    def __init__(self):
        self._quotes = {}

    def amount_due(self, subtotal, tier, coupon):
        key = (subtotal, tier, coupon)
        if key not in self._quotes:
            account_discount = 10 if tier == "member" else 0
            discount = min(account_discount + coupon, 100)
            self._quotes[key] = subtotal * (100 - discount) // 100
        return self._quotes[key]


def make_subject():
    return QuotePreview().amount_due
