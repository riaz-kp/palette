from django import template

register = template.Library()

@register.simple_tag
def tile_color(item):
    return item.get_softened_color()
