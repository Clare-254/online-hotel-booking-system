from django import template

register = template.Library()

@register.filter
def range_filter(value):
    """
    Returns a range of numbers from 0 to value-1
    Usage: {% for i in 5|range_filter %}
    """
    return range(value)

@register.filter
def subtract(value, arg):
    """
    Subtracts arg from value
    Usage: {{ 5|subtract:2 }}  # returns 3
    """
    return int(value) - int(arg)
