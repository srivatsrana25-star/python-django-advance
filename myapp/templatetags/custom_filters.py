"""
Custom template filters for myapp.

Topic covered:
- Assessment 4, Q4: Custom template filters inside a templatetags/ package.
"""

from datetime import date, datetime

from django import template

register = template.Library()


@register.filter(name='truncate_words')
def truncate_words(value, max_words=10):
    """Truncate text to a maximum number of words, appending '...' if shortened."""
    if not value:
        return ''
    try:
        limit = int(max_words)
    except (TypeError, ValueError):
        limit = 10

    if limit <= 0:
        return ''

    words = str(value).split()
    if len(words) <= limit:
        return ' '.join(words)
    return f"{' '.join(words[:limit])}..."


@register.filter(name='format_date')
def format_date(value, fmt='%d %b %Y'):
    """Format a date or datetime object using strftime."""
    if isinstance(value, (date, datetime)):
        return value.strftime(fmt)
    return value


@register.filter(name='currency')
def currency(value, symbol='₹'):
    """Format a numeric value as a currency string."""
    if value is None or value == '':
        return f'{symbol}0.00'
    try:
        return f'{symbol}{float(value):,.2f}'
    except (TypeError, ValueError):
        return value
