from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import UserProfile


class RegisterForm(UserCreationForm):

    email = forms.EmailField(required=True)
    phone_number = forms.CharField(max_length=15)
    location = forms.CharField(max_length=100)

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'phone_number',
            'location',
            'password1',
            'password2'
        ]

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']

        if commit:
            user.save()

            UserProfile.objects.create(
                user=user,
                phone_number=self.cleaned_data['phone_number'],
                location=self.cleaned_data['location']
            )

        return user