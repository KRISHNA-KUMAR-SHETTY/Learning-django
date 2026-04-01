from django import template
register = template.Library()
@register.filter
def vowel(value):
    out = ''
    for i in value:
        if i in 'aeiou':
            out += i.upper()
        else:
            out += i
    return out

@register.filter
def percentage(value,args):
    per = (value/args) *100
    return per

@register.filter

def slicing(value):
    slice = value[::-1]
    return slice

