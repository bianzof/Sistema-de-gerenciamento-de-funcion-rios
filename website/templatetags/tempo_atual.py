from django import template
from datetime import datetime

register = template.Library()

@register.simple_tag
def tempo_atual():
    return datetime.now().strftime('%H:%M:%S')
