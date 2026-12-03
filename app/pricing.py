"""Price calculation logic for coffee orders."""

BASE_PRICES = {
    "small": 10,
    "medium": 12,
    "large": 14,
}

EXTRA_SHOT_PRICE = 3


def calculate_price(size, extra_shot=False):
    """Return the price of a coffee in shekels.
    Raises ValueError if the size is not on the menu.
    """
    size = size.lower()
    if size not in BASE_PRICES:
        raise ValueError(
            f"Unknown size: '{size}'. Choose small, medium or large."
        )
    price = BASE_PRICES[size]
    if extra_shot:
        price += EXTRA_SHOT_PRICE
    return price
