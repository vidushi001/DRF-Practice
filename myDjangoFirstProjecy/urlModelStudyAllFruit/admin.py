from django.contrib import admin
from .models import Fruit, UserReview,FruitStore,FruitCertificate
# Register your models here.



#to show all user reviews for a fruit in the same page (one to many relationship)
class UserReviewInline(admin.TabularInline):
    model = UserReview
    extra = 1   

class FruitUserReviewAdmin(admin.ModelAdmin):
    list_display = ('name', 'color', 'taste', 'price', 'description', 'image', 'created_at', 'updated_at')
    inlines = [UserReviewInline]   
#end     

#to show all fruit stores for a fruit in the same page (many to many relationship)
class FruitStoreInline(admin.ModelAdmin):
    list_display = ('storeName', 'storeAddress')
    filter_horizontal = ('fruit',)

#to show certificate with fruit in the same page (one to one relationship)
class FruitCertificateInline(admin.ModelAdmin):
    list_display = ('certificateNumber', 'certificateDate','fruit')
    

admin.site.register(FruitCertificate, FruitCertificateInline)#FruitCertificate is the admin class for the FruitCertificate model
admin.site.register(Fruit, FruitUserReviewAdmin)#FruitUserReviewAdmin is the admin class for the Fruit model
admin.site.register(UserReview)#UserReview is the admin class for the UserReview model
admin.site.register(FruitStore, FruitStoreInline)#FruitStore is the admin class for the FruitStore model