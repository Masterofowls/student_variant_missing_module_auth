from django import forms
from PIL import Image
from django.core.files.uploadedfile import InMemoryUploadedFile
from .models import Order

class OrderItemForm(forms.Form):
    quantity = forms.IntegerField(
        label='Количество',
        min_value=1,
        initial=1,
        widget=forms.NumberInput(attrs={'style': 'width:60px'}),
    )
