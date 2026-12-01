from django.contrib import admin
from .models import Patinete


@admin.register(Patinete)
class PatineteAdmin(admin.ModelAdmin):
    list_display = ["codigo", "modelo", "bateria_percentual", "em_uso", "localizacao", "total_km"]
    list_filter = ["em_uso", "modelo"]
    search_fields = ["codigo", "modelo", "localizacao"]
    readonly_fields = ["data_cadastro"]
    list_per_page = 20