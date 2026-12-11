from django import forms
from django.contrib.auth.forms import AuthenticationForm, UsernameField

from .models import ContactMessage


class InboxLoginForm(AuthenticationForm):
    username = UsernameField(widget=forms.TextInput(attrs={
        'class': 'form-control', 'autocomplete': 'username', 'autofocus': True,
    }))
    password = forms.CharField(strip=False, widget=forms.PasswordInput(attrs={
        'class': 'form-control', 'autocomplete': 'current-password',
    }))

    def confirm_login_allowed(self, user):
        super().confirm_login_allowed(user)
        if not user.is_staff or not user.has_perm('projects.view_contactmessage'):
            raise self.get_invalid_login_error()


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ('name', 'email', 'subject', 'message')
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'autocomplete': 'name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'autocomplete': 'email'}),
            'subject': forms.TextInput(attrs={'class': 'form-control'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
        }
