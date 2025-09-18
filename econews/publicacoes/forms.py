from django import forms
from .models import Publicacao

class PublicacaoForm(forms.ModelForm):
    class Meta:
        model = Publicacao
        fields = '__all__'

    class Media:
        js = ('admin/js/publicacao_admin.js',)