from django.contrib import admin
from .models import Observateur

# Register your models here.


admin.site.index_title = "Manager"
admin.site.site_header = "Gestion des Observateurs Electoraux"

class AdminObservateur(admin.ModelAdmin):
    list_display = ('prefecture', 'prenom', 'nom','telephone',)
    search_fields = ('telephone', 'prenom', 'nom')


admin.site.register(Observateur, AdminObservateur)
