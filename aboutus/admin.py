from django.contrib import admin
from django.http import HttpResponse
from django.http import HttpResponseRedirect
from django.urls import reverse
#
from .models import *


class Text_Inline(admin.StackedInline):
    model = AboutText
    extra = 0

@admin.register(SimplePage)
class SimplePageAdmin(admin.ModelAdmin):
    list_display = ('title', 'kind','only_text')
    list_filter = ('only_text','kind',)
    search_fields = ['title',]

    inlines = [
        Text_Inline,
    ]
