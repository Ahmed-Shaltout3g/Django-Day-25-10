from django import forms
from .models import Order

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['user_name', 'address', 'email', 'product', 'product_quantity']
        help_texts = {
            'user_name': 'Enter your name as it appears in your ID.',
            'address': 'Provide your complete shipping address.',
            'email': 'We’ll send your order details to this email.',
            'product_quantity': 'Make sure not to exceed available stock.',
        }

    def clean(self):
        cleaned_data = super().clean()
        product = cleaned_data.get('product')
        quantity = cleaned_data.get('product_quantity')
        if product and quantity is not None:
            if quantity > product.quantity:
                raise forms.ValidationError(f"Only {product.quantity} items available in stock.")
        return cleaned_data
