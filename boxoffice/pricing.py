from boxoffice.models import Event

# Per-ticket service fee. Covers card processing and the ticketing platform.
SERVICE_FEE_CENTS = 350


def service_fee_cents(quantity: int) -> int:
    """Service fee for an order of `quantity` tickets."""
    return SERVICE_FEE_CENTS * quantity


def all_in_price_cents(event: Event) -> int:
    """All-in per-ticket price shown to customers, mandatory fees included."""
    return event.price_cents + SERVICE_FEE_CENTS


def order_total_cents(event: Event, quantity: int) -> int:
    """Amount charged at checkout for `quantity` tickets to `event`, service fee included."""
    return all_in_price_cents(event) * quantity
