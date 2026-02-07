from django import template

register = template.Library()


@register.simple_tag
def render_label(bound_field, css_class):
    return bound_field.label_tag(attrs={'class': css_class})


@register.filter(name='add_class')
def add_class(field, css_class):
    return field.as_widget(attrs={"class": css_class})


@register.simple_tag(takes_context=True)
def is_subdomain(context, name):
    request = context['request']
    return request.host.name == name
