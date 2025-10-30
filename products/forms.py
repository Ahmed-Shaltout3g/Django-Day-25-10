from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'price', 'image', 'quantity']
        help_texts = {
            'name': 'Name should be unique and descriptive.',
            'price': 'Enter the price (e.g. 19.99).',
            'image': 'Optional: upload an image (jpg/png).',
            'quantity': 'Available stock (must be 0 or more).',
        }

    def clean_quantity(self):
        qty = self.cleaned_data.get('quantity')
        if qty is None:
            return qty
        if qty < 0:
            raise forms.ValidationError('Quantity cannot be negative.')
        return qty
