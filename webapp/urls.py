from django.urls import path

from webapp.views import guestbook_view, review_add_view, review_edit_view, review_delete_view
urlpatterns = [
    path('', guestbook_view, name='guestbook'),
    path('review/add/', review_add_view, name='review_add'),
    path('review/<int:pk>/edit', review_edit_view, name='review_edit'),
    path('review/<int:pk>/delete', review_delete_view, name='review_delete'),
]
