from django.contrib import admin
from .models import Contact,News

admin.site.register(News)
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'created_at')  # Fields to show in the list view
    list_per_page = 20  # Number of items per page
    date_hierarchy = 'created_at'

