from django import template
from django.utils.safestring import mark_safe

from aboutus.models import SimplePage

register = template.Library()

@register.simple_tag
def get_banner():
    if SimplePage.objects.filter(kind='Про_нас').exists():
        return SimplePage.objects.filter(kind='Про_нас').first()
    return None


@register.simple_tag
def get_contacts():
    if SimplePage.objects.filter(kind='Контакти').exists():
        contacts = SimplePage.objects.filter(kind='Контакти')
        contacts_us_text = []
        if contacts.exists() and contacts.last().text.all().exists():
            for el in contacts.last().text.all():
                content = el.content or ""

                if "[img]" in content and el.cover1:
                    img_tag = f"<div class='text-block'><img src='{el.cover1.url}' alt='{el.paragraph}'></div>"
                    content = content.replace("[img]", img_tag)

                # Списки
                content = content.replace("[ul]", "<ul>").replace("[/ul]", "</ul>")
                content = content.replace("[li]", "<li>").replace("[/li]", "</li>")

                contacts_us_text.append({
                    "paragraph": el.paragraph,
                    "content": mark_safe(content),
                })
        return contacts_us_text
    return None
