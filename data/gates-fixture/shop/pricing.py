"""Pricing helpers for the shop."""


def subtotal(prices):
    """Sum a list of prices, rounded to cents."""
    return round(sum(prices), 2)


def apply_discount(price, percent):
    """Return price after a percentage discount, rounded to 2 dp."""
    if percent < 0:
        raise ValueError("percent must be >= 0")
    discounted = price - price * percent / 100
    return round(discounted, 2)
