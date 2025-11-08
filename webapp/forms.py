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

class DeleteReviewForm(forms.ModelForm):
    class Meta:
        model = Guestbook
        fields = ['user_email']
        widgets = {
            'user_email': forms.EmailInput(attrs={'class': 'form-control','required': True}),
        }
        labels = {
            'user_email': 'Введите email автора'
        }

    def clean_user_email(self):
        email = self.cleaned_data.get('user_email')
        if email != self.instance.user_email:
            raise forms.ValidationError('Неверный email. Удаление запрещено.')
        return email