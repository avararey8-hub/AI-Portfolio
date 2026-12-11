from django.contrib import admin
from .models import ContactMessage, Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'category')
    search_fields = ('title', 'category')
    list_filter = ('category',)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('subject', 'name', 'email', 'received_at')
    ordering = ('-received_at', '-pk')
    search_fields = ('subject', 'name', 'email')
    readonly_fields = ('name', 'email', 'subject', 'message', 'received_at')

    def has_add_permission(self, request):
        return False
