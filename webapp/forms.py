from django import forms

from webapp.models import Guestbook

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Guestbook
        fields = ['user_name', 'user_email', 'user_text']
        widgets = {
            'user_name': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'user_email': forms.EmailInput(attrs={'class': 'form-control', 'required': True}),
            'user_text': forms.Textarea(attrs={'class': 'form-control', 'required': True}),
        }