from django import forms
from .models import ShippingAddress

class ShippingForm(forms.ModelForm):
    shipping_full_name = forms.CharField(
        label='phone number',
        widget=forms.TextInput(attrs={'class':'form-control','placeholder':' نام خود را وارد کنید'}),
        required=True
    )
    shipping_email = forms.CharField(
        label='phone number',
        widget=forms.TextInput(attrs={'class':'form-control','placeholder':' ایمیل خود را وارد کنید'}),
        required=True
    )
    shipping_phone = forms.CharField(
        label='phone number',
        widget=forms.TextInput(attrs={'class':'form-control','placeholder':' ایمیل خود را وارد کنید'}),
        required=True
    )
    shipping_address1 = forms.CharField(
        label='addresss1',
        widget=forms.TextInput(attrs={'class':'form-control','placeholder':'آدرس خود را وارد کنید'}),
        required=True
    )
    shipping_address2 = forms.CharField(
        label='addresss2',
        widget=forms.TextInput(attrs={'class':'form-control','placeholder':'آدرس خود را وارد کنید'}),
        required=False
    )
    shipping_city = forms.CharField(
        label='city',
        widget=forms.TextInput(attrs={'class':'form-control','placeholder':'شهر خود را وارد کنید'}),
        required=True
    )
    shipping_state = forms.CharField(
        label='state',
        widget=forms.TextInput(attrs={'class':'form-control','placeholder':'منطقه خود را وارد کنید'}),
        required=True
    )
    shipping_zipcode = forms.CharField(
        label='zipcode',
        widget=forms.TextInput(attrs={'class':'form-control','placeholder':'کد پستی خود را وارد کنید'}),
        required=True
    )
    shipping_country = forms.CharField(
        label='country',
        widget=forms.TextInput(attrs={'class':'form-control','placeholder':'کشور  خود را وارد کنید'}),
        required=True
    )

    
    class Meta:
        model = ShippingAddress
        fields=[
            'shipping_full_name',
            'shipping_email',
            'shipping_phone',
            'shipping_address1',
            'shipping_address2',
            'shipping_city',
            'shipping_state',
            'shipping_zipcode',
            'shipping_country',
        ]

        exclude = ['user',]
            