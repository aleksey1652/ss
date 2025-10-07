from django.contrib import admin
from django.http import HttpResponse
from django.http import HttpResponseRedirect
from django.urls import reverse
#
from .models import *

"""
@admin.register(ServiceGroups)
class ServiceGroupsAdmin(admin.ModelAdmin):
    list_display = ('title',)
    list_filter = ('title',)
    search_fields = ['title',]
"""

class Text_Inline(admin.StackedInline):
    model = ServicesText
    extra = 0

@admin.register(Services)
class ServicesAdmin(admin.ModelAdmin):
    list_display = ('name', 'cash', 'kind',)
    list_filter = ('kind',)
    search_fields = ['name',]

    inlines = [
        Text_Inline,
    ]


@admin.register(ItcPrice)
class ItcPriceAdmin(admin.ModelAdmin):
    list_display = ('name', 'contract', 'cash',)
    list_filter = ('name','contract')
    search_fields = ['name',]


@admin.register(ItcPriceLoyality)
class ItcPriceLoyality(admin.ModelAdmin):
    list_display = ('name', 'cash1', 'cash2', 'cash3', 'cash4')
    list_filter = ('name',)
    search_fields = ['name',]


@admin.register(PriceTechSupport)
class PriceTechSupportAdmin(admin.ModelAdmin):
    list_display = ('name', 'cash',)
    list_filter = ('name',)
    search_fields = ['name',]


@admin.register(PriceBuh)
class PriceBuhAdmin(admin.ModelAdmin):
    list_display = ('name', 'cash',)
    list_filter = ('name',)
    search_fields = ['name',]


@admin.register(PriceRdIService)
class PriceRdIServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'cash',)
    list_filter = ('name',)
    search_fields = ['name',]


@admin.register(PriceFredo)
class PriceFredoAdmin(admin.ModelAdmin):
    list_display = ('name', 'cash',)
    list_filter = ('name',)
    search_fields = ['name',]


@admin.register(PriceFredoAdv)
class PriceFredoAdvAdmin(admin.ModelAdmin):
    list_display = ('name', 'cash',)
    list_filter = ('name',)
    search_fields = ['name',]


@admin.register(PriceAuditConsult)
class PriceAuditConsultAdmin(admin.ModelAdmin):
    list_display = ('name', 'cash',)
    list_filter = ('name',)
    search_fields = ['name',]


@admin.register(PricePactum)
class PricePactumAdmin(admin.ModelAdmin):
    list_display = ('name', 'cash',)
    list_filter = ('name',)
    search_fields = ['name',]


@admin.register(PriceCloud)
class PriceCloudAdmin(admin.ModelAdmin):
    list_display = ('name', 'cash',)
    list_filter = ('name',)
    search_fields = ['name',]


@admin.register(ItcPriceGaluseviy)
class ItcPriceGaluseviyAdmin(admin.ModelAdmin):
    list_display = ('name', 'contract', 'cash',)
    list_filter = ('name','contract')
    search_fields = ['name',]
