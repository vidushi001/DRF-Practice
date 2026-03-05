from django.contrib import admin
from .models import Grocery,GroceryUserReview,GroceryStore,Manufacturer

# Register your models here.
#show user review with grocery in the same page (one to many relationship)
class GroceryUserReviewInline(admin.TabularInline):
    model = GroceryUserReview
    extra = 1

class GroceryUserReviewAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'price', 'image', 'created_at')
    inlines = [GroceryUserReviewInline]

class GroceryStoreAdmin(admin.ModelAdmin):
    list_display = ('storeName', 'storeAddress')
    filter_horizontal = ('grocery',)

class ManufacturerAdmin(admin.ModelAdmin):
    list_display = ('manufacturerName', 'manufacturerAddress','grocery')

class GroceryUserReviewDataAdmin(admin.ModelAdmin):
    list_display = ('grocery', 'user', 'review', 'review_text')

admin.site.register(GroceryUserReview,GroceryUserReviewDataAdmin)
admin.site.register(GroceryStore,GroceryStoreAdmin)
admin.site.register(Manufacturer,ManufacturerAdmin)
admin.site.register(Grocery,GroceryUserReviewAdmin) #inject some other table fields in the same page (many to many relationship)

