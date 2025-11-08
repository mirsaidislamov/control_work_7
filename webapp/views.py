from django.shortcuts import render, redirect

from webapp.forms import ReviewForm
from webapp.models import Guestbook

def guestbook_view(request):
    reviews = Guestbook.objects.filter(status='active').order_by('-created_at')
    return render(request, 'guestbook.html', {'reviews': reviews})

def review_add_view(request):
    if request.method == "GET":
        form = ReviewForm()
        return render(request, 'review_add.html', {'form': form})
    elif request.method == "POST":
        form = ReviewForm(data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('guestbook')
        else:
            return render(request, 'review_add.html', {'form': form})
