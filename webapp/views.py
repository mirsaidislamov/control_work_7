from django.shortcuts import render

from webapp.models import Guestbook

def guestbook_view(request):
    reviews = Guestbook.objects.filter(status='active').order_by('-created_at')
    return render(request, 'guestbook.html', {'reviews': reviews})
    context = {'reviews': reviews}
    return render(request, 'guestbook.html', context)
