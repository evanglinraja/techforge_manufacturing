from django.contrib import admin
from .models import Part

@admin.register(Part)
class PartAdmin(admin.ModelAdmin):
    
    list_display = ('part_name', 'material', 'unit_cost','stock_qty')
    search_fields = ('part_name','material')
    list_filter = ('material',)
    
    
