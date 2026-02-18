from django.contrib import admin
from .models import (UserProfile,Category,SubCategory,
                     Product, Images,ReviewImage, Reviews,Cart, CartItem,
                     Favorite)
from modeltranslation.admin import TranslationAdmin

class ImagesInline(admin.TabularInline):
    model = Images
    extra = 1

class  ReviewImageInline(admin.TabularInline):
    model = ReviewImage
    extra = 1

class ReviewAdmin(admin.ModelAdmin):
    inlines = [ReviewImageInline]

admin.site.register(UserProfile)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Favorite)
admin.site.register(Reviews,ReviewAdmin)



@admin.register(Category,SubCategory)
class AllAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(Product,)
class AllAdmin(TranslationAdmin):
    inlines = [ImagesInline]
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

