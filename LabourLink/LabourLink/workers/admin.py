from django.contrib import admin
from .models import Worker

@admin.register(Worker)
class WorkerAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'work_type',
        'city',
        'daily_rate',
        'id_type',
        'is_verified'
    )

    list_filter = (
        'is_verified',
        'id_type',
        'city'
    )

    search_fields = (
        'name',
        'city',
        'work_type',
        'id_number'
    )