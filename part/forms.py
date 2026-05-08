# part/forms.py
from django import forms
from .models import Part   

class partform(forms.ModelForm):       
    class Meta:
        model = Part
        fields = ['part_name', 'material', 'unit_cost', 'stock_qty']  

        widgets = {                                         
            'part_name':  forms.TextInput(attrs={'class': 'form-control'}),
            'material':   forms.TextInput(attrs={'class': 'form-control'}),
            'unit_cost':  forms.NumberInput(attrs={'class': 'form-control'}),  
            'stock_qty':  forms.NumberInput(attrs={'class': 'form-control'}),
        }
      