from django.contrib import admin
from django.http import HttpResponse
from django.http import HttpResponseRedirect
from django.urls import reverse
#
from .models import *


class Text_Inline(admin.StackedInline):
    model = DevelopText
    extra = 0

@admin.register(Develop)
class DevelopAdmin(admin.ModelAdmin):
    list_display = ('name',)
    #list_filter = ('kind',)
    search_fields = ['name',]

    inlines = [
        Text_Inline,
    ]
