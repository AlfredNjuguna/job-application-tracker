from django.contrib import admin
from . models import Application

class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('company', 'title', 'date_applied', 'description', 'status' )

admin.site.register(Application, ApplicationAdmin)
