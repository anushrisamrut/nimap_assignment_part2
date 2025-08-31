from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from .models import Client, Project


class ClientAdmin(admin.ModelAdmin):
    list_display = ['client_name', 'created_by', 'created_at']
    list_filter = ['created_at', 'created_by']
    search_fields = ['client_name']
    readonly_fields = ['created_at', 'updated_at']


class ProjectAdmin(admin.ModelAdmin):
    list_display = ['project_name', 'client', 'created_by', 'created_at']
    list_filter = ['created_at', 'client', 'created_by']
    search_fields = ['project_name', 'client__client_name']
    filter_horizontal = ['users']
    readonly_fields = ['created_at', 'updated_at']


# Register models
admin.site.register(Client, ClientAdmin)
admin.site.register(Project, ProjectAdmin)