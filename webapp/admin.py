from django.contrib import admin

from webapp.models import Guestbook

@admin.register(Guestbook)
class GuestbookAdmin(admin.ModelAdmin):
    list_display = ('user_name', 'user_text', 'user_email', 'created_at')
    list_filter = ('user_name',)
    search_fields = ('user_name',)
    fields = ('user_name', 'user_email','user_text', 'status')
    readonly_fields = ('created_at', 'updated_at')