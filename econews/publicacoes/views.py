from django.shortcuts import render
from .models import Publicacao, CATEGORIAS
import itertools
import locale

locale.setlocale(locale.LC_TIME, 'pt_BR.UTF-8')

def home(request):
    publicacoes = Publicacao.objects.all().order_by('-data_postagem')

    categorias = [
        {'slug': slug, 'nome': nome} for slug, nome in CATEGORIAS
    ]

    return render(request, 'publicacoes/home.html', {
        'publicacoes': publicacoes,
        'categorias': categorias
    })



def congressos(request):
    publicacoes = Publicacao.objects.filter(categoria='congresso').order_by('-data_postagem')

    def get_month_year(pub):
        return pub.data_postagem.strftime('%B %Y')
    


    
    grouped_publicacoes = []
    for month_year, items in itertools.groupby(publicacoes, key=get_month_year):
        grouped_publicacoes.append({
            'mes_ano': month_year.capitalize(),  
            'publicacoes': list(items)
        })




    return render(request, 'publicacoes/categoria.html', {
        'titulo': 'Congressos e Eventos',
        'descricao': 'Congressos e Eventos relacionados à área de desenvolvimento socioeconômico.',
        'publicacoes': publicacoes
    })



def submissoes(request):
    publicacoes = Publicacao.objects.filter(categoria='submissao').order_by('-data_postagem')
    return render(request, 'publicacoes/categoria.html', {
        'titulo': 'Eventos com submissões de artigos aberta',
        'descricao': 'Estes eventos estão disponíveis para inscrição e submissão de artigos. Estes eventos estão disponíveis SOMENTE para inscrição e submissão de artigos.',
        'publicacoes': publicacoes
    }) 


def cursos(request):
    publicacoes = Publicacao.objects.filter(categoria='curso').order_by('-data_postagem')
    return render(request, 'publicacoes/cursos.html', {
        'titulo': 'Cursos Gratuitos EAD',
        'descricao': 'Estes cursos de ensino à distância estão relacionados à área de desenvolvimento socioeconômico.',
        'publicacoes': publicacoes
    })


def leituras(request):
    publicacoes = Publicacao.objects.filter(categoria='leitura').order_by('-data_postagem')
    return render(request, 'publicacoes/leituras.html', {
        'titulo': 'Leituras',
        'descricao': 'Estes são os artigos de discentes do ppgdse e outros escritores renomenados na área de desenvolvimento socioeconômico.',
        'publicacoes': publicacoes
    })