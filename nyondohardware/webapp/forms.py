from django import forms
from .models import *

class StockForm(forms.ModelForm):
    class Meta:
        model = Stock
        fields = [
            'item_type',
            'name',
            'specification',
            'unit_cost',
            'selling_price',
            'quantity',
            'reorder_level',
            'supplier',
            'batch_number',
        ]
class SupplierForm(forms.ModelForm):
      class Meta:
        model = Supplier
        fields = ['name', 'contact_person', 'phone', 'email', 'address', 'debt']

class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = [
            'sale_type', 'item', 'quantity',
            'customer_name', 'member_nin', 'distance'
        ]
        widgets = {
            'sale_type': forms.Select(attrs={'class': 'form-control'}),
            'item': forms.Select(attrs={'class': 'form-control'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control'}),
            'customer_name': forms.TextInput(attrs={'class': 'form-control'}),
            'member_nin': forms.TextInput(attrs={'class': 'form-control'}),
            'distance': forms.NumberInput(attrs={'class': 'form-control'}),
        }

class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = ['name', 'nin', 'phone', 'employer']


class DepositForm(forms.ModelForm):
    class Meta:
        model = SchemeDeposit
        fields = ['member', 'amount',  ]


class PickupForm(forms.ModelForm):
    class Meta:
        model = SchemePickup
        fields = ['member', 'item', 'quantity', 'unit_price']