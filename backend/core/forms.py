from django import forms
from django.core.validators import MinValueValidator, MaxValueValidator
from django.core.exceptions import ValidationError

from .models import Review, Product


class ReviewForm(forms.ModelForm):
    rating = forms.IntegerField(
        widget=forms.HiddenInput(),
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    
    class Meta:
        model = Review
        fields = ["comment", "rating"]
        widgets = {
            'comment': forms.Textarea(attrs={
                'rows': 4, 
                'placeholder': 'Share your experience with this product...',
                'maxlength': 1000
            })
        }

    def clean_comment(self):
        comment = self.cleaned_data.get('comment')
        if comment and len(comment.strip()) < 10:
            raise ValidationError("Please provide a more detailed review (at least 10 characters).")
        return comment

    def clean_rating(self):
        rating = self.cleaned_data.get('rating')
        if not rating or rating < 1 or rating > 5:
            raise ValidationError("Please select a valid rating.")
        return rating


class ProductQuantityForm(forms.Form):
    quantity = forms.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(100)],
        initial=1,
        widget=forms.NumberInput(attrs={
            'min': 1,
            'max': 100,
            'class': 'form-control'
        })
    )

    def __init__(self, *args, **kwargs):
        self.product = kwargs.pop('product', None)
        super().__init__(*args, **kwargs)

    def clean_quantity(self):
        quantity = self.cleaned_data.get('quantity')
        if self.product and quantity > self.product.stock_quantity:
            raise ValidationError(f"Only {self.product.stock_quantity} items available in stock.")
        return quantity


class ProductSearchForm(forms.Form):
    query = forms.CharField(
        max_length=255,
        required=False,
        widget=forms.TextInput(attrs={
            'placeholder': 'Search products...',
            'class': 'form-control'
        })
    )
    category = forms.CharField(required=False, widget=forms.HiddenInput())
    order_by = forms.ChoiceField(
        choices=[
            ('', 'Sort by'),
            ('title', 'Name A-Z'),
            ('-title', 'Name Z-A'),
            ('price', 'Price Low to High'),
            ('-price', 'Price High to Low'),
            ('-created_at', 'Newest First'),
            ('created_at', 'Oldest First'),
            ('-updated_at', 'Recently Updated'),
        ],
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    min_price = forms.DecimalField(
        required=False,
        max_digits=10,
        decimal_places=2,
        widget=forms.NumberInput(attrs={
            'placeholder': 'Min Price',
            'class': 'form-control',
            'step': '0.01'
        })
    )
    max_price = forms.DecimalField(
        required=False,
        max_digits=10,
        decimal_places=2,
        widget=forms.NumberInput(attrs={
            'placeholder': 'Max Price',
            'class': 'form-control',
            'step': '0.01'
        })
    )

    def clean(self):
        cleaned_data = super().clean()
        min_price = cleaned_data.get('min_price')
        max_price = cleaned_data.get('max_price')
        
        if min_price and max_price and min_price > max_price:
            raise ValidationError("Minimum price cannot be greater than maximum price.")
        
        return cleaned_data
