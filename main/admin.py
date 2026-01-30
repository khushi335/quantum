from django.contrib import admin
from .models import Project,Blog

# Register your models here.
admin.site.register(Project)

@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'published_date')
    prepopulated_fields = {"slug": ("title",)}
    list_filter = ('category', 'published_date')
    search_fields = ('title', 'description')