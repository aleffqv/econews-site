from django.contrib import admin
from .models import Publicacao 
from .forms import PublicacaoForm


@admin.register(Publicacao)
class PublicacaoAdmin(admin.ModelAdmin):

    form = PublicacaoForm

    list_display = ('titulo', 'categoria', 'data_postagem')

    list_filter = ('categoria', 'data_postagem')

    search_fields = ('titulo', 'resumo')

    ordering = ('-data_postagem',)

    fields = ('titulo', 'resumo', 'link_externo', 'categoria')

    date_hierarchy = 'data_postagem'

    fields = (
        'titulo',
        'resumo',
        'link_externo',
        'categoria',
        'carga_horaria',
        'organizador',
        'local',
        'data_evento',
    )

admin.site.site_header = "Painel ECONEWS"
admin.site.site_title = "Administração ECONEWS"
admin.site.index_title = "Gerenciamento do Portal"