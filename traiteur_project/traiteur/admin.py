from django.contrib import admin
from .models import Message


class MessageAdmin(admin.ModelAdmin):
    search_fields=['nom']
    fields=['nom','email','message']
    list_display=('nom','email','sujet','message')  
admin.site.register(Message,MessageAdmin)