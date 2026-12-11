
from turtle import title

from django import forms
from .models import Complaint


class ComplaintForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = [
            'title',
            'description',
            'category',
            'location_name',
            'image',
        ]
        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'e.g. Broken road near the market'
            }),
            'description': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Describe the issue in detail...'
            }),
            'location_name': forms.TextInput(attrs={
                'placeholder': 'Enter the area or estate'
            }),
        }

    def clean_title(self):
        title = self.cleaned_data.get('title')

        if len(title.strip()) < 5:
            raise forms.ValidationError(
                'The report title must contain at least 5 characters.'
            )

        return title.strip()
    def clean_description(self):
        description = self.cleaned_data.get('description')

        if len(description.strip()) < 20:
            raise forms.ValidationError(
                'Please provide at least 20 characters describing the issue.'
            )

        return description.strip()
    def clean_location_name(self):
        location = self.cleaned_data.get('location_name')

        if len(location.strip()) < 3:
            raise forms.ValidationError(
                'Please enter a more specific location.'
            )

        return location.strip()
    def clean_image(self):
        image = self.cleaned_data.get('image')

        if image:
            allowed_formats = ['JPEG', 'PNG', 'WEBP']

            if image.image.format not in allowed_formats:
                raise forms.ValidationError(
                    'Only JPEG, PNG and WEBP images are allowed.'
                )
            if image.size > 5 * 1024 * 1024:
                raise forms.ValidationError(
                    'Image size must not exceed 5 MB.'
                )

        return image