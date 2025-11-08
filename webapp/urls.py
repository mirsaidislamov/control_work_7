from django.urls import path

from webapp.views import guestbook_view, review_add_view
urlpatterns = [
    path('', guestbook_view, name='guestbook'),
    path('review/add/', review_add_view, name='review_add'),
]
