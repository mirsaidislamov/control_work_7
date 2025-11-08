from django.shortcuts import render, redirect, get_object_or_404

from webapp.forms import ReviewForm, DeleteReviewForm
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

def review_edit_view(request, *args, pk, **kwargs):
    review = get_object_or_404(Guestbook, pk=pk)
    if request.method == "GET":
        form = ReviewForm(instance=review)
        return render(request, 'edit_review.html', {'form': form})
    elif request.method == "POST":
        form = ReviewForm(data=request.POST, instance=review)
        if form.is_valid():
            form.save()
            return redirect('guestbook')
        else:
            return render(request, 'edit_review.html', {'form': form})

def review_delete_view(request, *args, pk, **kwargs):
    review = get_object_or_404(Guestbook, pk=pk)
    if request.method == "GET":
        form = DeleteReviewForm(instance=review)
        return render(request, 'delete_review.html', {'form': form})
    elif request.method == "POST":
        form = DeleteReviewForm(data=request.POST, instance=review)
        if form.is_valid():
            review.delete()
            return redirect('guestbook')
        else:
            return render(request, 'delete_review.html', {'form': form})