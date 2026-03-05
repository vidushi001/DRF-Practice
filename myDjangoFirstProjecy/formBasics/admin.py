from django.contrib import admin
from .models import vegetable, stores, cityCountry, client

# Register your models here.
class vegetableAdmin(admin.ModelAdmin):
    list_display = ('name', 'taste', 'price', 'description', 'store')
    list_filter = ('store',)
    search_fields = ('name', 'taste', 'description')
    list_per_page = 2
    list_display_links = ('name',)
admin.site.register(vegetable, vegetableAdmin)
admin.site.register(stores)
admin.site.register(cityCountry)
admin.site.register(client)