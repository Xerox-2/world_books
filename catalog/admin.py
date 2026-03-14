from django.contrib import admin
from .models import Author, Book, Genre, Language, Publisher, Status, BookInstance
from django.utils.html import format_html


# Определяем класс AuthorAdmin для авторов книг
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'photo', 'show_photo')
    fields = ['last_name', 'first_name', ('date_of_birth', 'photo')]
    readonly_fields = ['show_photo']

    def show_photo(self, obj):
        if obj.photo:
            return format_html(
                '<img src="{}" style="max-height: 100px;">',
                obj.photo.url
            )
        return "Нет фото"

    show_photo.short_description = 'Фото'


admin.site.register(Author, AuthorAdmin)


class BooksInstanceInline(admin.TabularInline):
    model = BookInstance
    extra = 1


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'genre', 'language', 'display_author', 'show_photo')
    list_filter = ('genre', 'author')
    inlines = [BooksInstanceInline]
    readonly_fields = ['show_photo']

    def show_photo(self, obj):
        if obj.photo:
            return format_html(
                '<img src="{}" style="max-height: 100px;">',
                obj.photo.url
            )
        return "Нет фото"

    show_photo.short_description = 'Обложка'


# 👇 ОБНОВЛЕННЫЙ класс для экземпляров книг (добавлено поле borrower)
@admin.register(BookInstance)
class BookInstanceAdmin(admin.ModelAdmin):
    list_display = ('book', 'inv_nom', 'status', 'borrower', 'due_back', 'id')
    list_filter = ('status', 'due_back', 'borrower')
    fieldsets = (
        ('Экземпляр книги', {
            'fields': ('book', 'inv_nom')
        }),
        ('Статус и окончание его действия', {
            'fields': ('status', 'due_back', 'borrower')  # 👈 добавлено поле borrower
        }),
    )


admin.site.register(Genre)
admin.site.register(Language)
admin.site.register(Publisher)
admin.site.register(Status)