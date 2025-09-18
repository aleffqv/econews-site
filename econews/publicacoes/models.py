from django.db import models


#Categorias cabeçalho
CATEGORIAS = [
    ('congresso', 'Congressos e Eventos'),
    ('submissao', 'Eventos com Submissão de artigos aberta'),
    ('curso', 'Cursos EAD'),
    ('leitura', 'Indicações de leitura'),
]


class Publicacao(models.Model):
    
    #post base
    titulo = models.CharField(max_length=200)
    resumo = models.TextField()
    data_postagem = models.DateTimeField(auto_now_add=True)
    link_externo = models.URLField(blank=True)
    categoria = models.CharField(max_length=20, choices=CATEGORIAS)

    #congressos e eventos
    local = models.CharField(max_length=200, blank=True, null=True, help_text="Ex: Remoto")
    data_evento = models.CharField(max_length=200, blank=True, null=True, help_text="Ex: De 1 a 5 de Agosto")

    #para cursos
    carga_horaria = models.CharField(max_length=50, blank=True, null=True, help_text="Para cursos. Ex: 20h")
    organizador = models.CharField(max_length=200, blank=True, null=True, help_text= "Para cursos. Ex: Escola Virtual Gov")

    def __str__(self):
        return self.titulo