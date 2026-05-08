from django.contrib import admin
from .models import production_order

@admin.register(production_order)
class production_orderadmin(admin.ModelAdmin):
    list_display =('order_id','quantity','start_date','end_date')
    search_fields = ('part__part_name', 'machine__machine_name', 'worker__worker_name')
    list_filter = ('start_date','end_date')
    autocomplete_fields = ('part', 'machine', 'worker')
	
