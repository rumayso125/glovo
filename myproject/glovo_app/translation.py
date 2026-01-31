from modeltranslation.translator import TranslationOptions, register
from .models import (
    Category, Product, Store, Contact,
    Address, StoreMenu, Order, Review
)


@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('category_name',)


@register(Store)
class StoreTranslationOptions(TranslationOptions):
    fields = ('store_name', 'description',)


@register(Contact)
class ContactTranslationOptions(TranslationOptions):
    fields = ('contact_name',)


@register(Address)
class AddressTranslationOptions(TranslationOptions):
    fields = ('address_name',)


@register(Product)
class ProductTranslationOptions(TranslationOptions):
    fields = ('product_name', 'product_description',)


@register(StoreMenu)
class StoreMenuTranslationOptions(TranslationOptions):
    fields = ('menu_name',)


@register(Order)
class OrderTranslationOptions(TranslationOptions):
    fields = ('delivery_address',)


@register(Review)
class ReviewTranslationOptions(TranslationOptions):
    fields = ('text',)