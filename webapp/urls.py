from django.urls import path

from webapp.views import guestbook_view
urlpatterns = [
    path('', guestbook_view, name='guestbook'),
]
