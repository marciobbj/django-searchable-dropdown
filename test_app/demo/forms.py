"""
Formulários para demonstrar o django-searchable-dropdown
"""

from django import forms
from django.core.exceptions import ValidationError
from recoveredperispirit.django.django_searchable_dropdown.widgets import (
    SearchableDropdownWidget, SearchableDropdownMultipleWidget, SearchableDropdownAjaxWidget, SearchableDropdownWithInfoWidget
)
from .models import Categoria, Marca, Produto, Cliente, Pedido, ItemPedido


class OptionalModelMultipleChoiceField(forms.ModelMultipleChoiceField):
    """Campo ModelMultipleChoiceField que permite valores vazios"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._clean_call_count = 0
    
    def value_from_datadict(self, data, files, name):
        """Extrai o valor do datadict antes do processamento"""
        # Obter todos os valores para o campo
        values = data.getlist(name)
        return values
    
    def clean(self, value):
        """Sobrescreve a validação para permitir valores vazios"""
        self._clean_call_count += 1
        
        # Se receber uma string única, converter para lista
        if isinstance(value, str):
            value = [value]
        
        if not value or value == [''] or value == []:
            return []
        
        try:
            # Usar o método clean da classe pai para processar a lista completa
            result = super().clean(value)
            return result
                
        except Exception as e:
            raise
    
    def to_python(self, value):
        """Converte o valor para Python antes da validação"""
        # Se o valor for uma string única, processar como valor individual
        if isinstance(value, str):
            if not value or value == '':
                return None
            
            # Tentar converter para inteiro (ID do modelo)
            try:
                pk = int(value)
                return pk
            except (ValueError, TypeError):
                return None
        
        # Se for uma lista, processar apenas o primeiro item (não deveria acontecer aqui)
        if isinstance(value, list):
            if value and len(value) > 0:
                return self.to_python(value[0])
            else:
                return None
        
        # Se for None ou vazio
        if not value:
            return None
        
        return None
    
    def bound_data(self, data, initial):
        """Processa dados vinculados ao formulário"""
        return super().bound_data(data, initial)
    
    def validate(self, value):
        """Validação customizada"""
        return super().validate(value)
    
    def run_validators(self, value):
        """Executa validadores customizados"""
        return super().run_validators(value)


class ProdutoForm(forms.ModelForm):
    """Formulário para produtos com dropdowns pesquisáveis"""
    
    categoria = forms.ModelChoiceField(
        queryset=Categoria.objects.filter(ativo=True),
        widget=SearchableDropdownWidget(
            placeholder="Selecione uma categoria",
            search_placeholder="Digite para buscar categorias...",
            dropdown_type="categoria"
        ),
        label="Categoria"
    )
    
    marca = forms.ModelChoiceField(
        queryset=Marca.objects.filter(ativo=True),
        widget=SearchableDropdownWidget(
            placeholder="Selecione uma marca",
            search_placeholder="Digite para buscar marcas...",
            dropdown_type="marca"
        ),
        label="Marca"
    )
    
    class Meta:
        model = Produto
        fields = ['nome', 'codigo', 'categoria', 'marca', 'preco', 'descricao', 'estoque', 'ativo']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control'}),
            'codigo': forms.TextInput(attrs={'class': 'form-control'}),
            'preco': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'descricao': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'estoque': forms.NumberInput(attrs={'class': 'form-control'}),
        }


class ClienteForm(forms.ModelForm):
    """Formulário para clientes com dropdown de estados"""
    
    estado = forms.ChoiceField(
        choices=Cliente.ESTADOS_CHOICES,
        widget=SearchableDropdownWidget(
            placeholder="Selecione um estado",
            search_placeholder="Digite para buscar estados...",
            dropdown_type="estado"
        ),
        required=False,
        label="Estado"
    )
    
    class Meta:
        model = Cliente
        fields = ['nome', 'email', 'telefone', 'cpf', 'data_nascimento', 'estado', 'cidade', 'ativo']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'telefone': forms.TextInput(attrs={'class': 'form-control'}),
            'cpf': forms.TextInput(attrs={'class': 'form-control'}),
            'data_nascimento': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'cidade': forms.TextInput(attrs={'class': 'form-control'}),
        }


class PedidoForm(forms.ModelForm):
    """Formulário para pedidos com dropdown de clientes"""
    
    cliente = forms.ModelChoiceField(
        queryset=Cliente.objects.filter(ativo=True),
        widget=SearchableDropdownWidget(
            placeholder="Selecione um cliente",
            search_placeholder="Digite para buscar clientes...",
            dropdown_type="cliente",
            ajax_url="/api/clientes/search/"
        ),
        label="Cliente"
    )
    
    status = forms.ChoiceField(
        choices=Pedido.STATUS_CHOICES,
        widget=SearchableDropdownWidget(
            placeholder="Selecione o status",
            search_placeholder="Digite para buscar status...",
            dropdown_type="status"
        ),
        label="Status"
    )
    
    class Meta:
        model = Pedido
        fields = ['cliente', 'status', 'observacoes']
        widgets = {
            'observacoes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class ItemPedidoForm(forms.ModelForm):
    """Formulário para itens do pedido com dropdown de produtos"""
    
    produto = forms.ModelChoiceField(
        queryset=Produto.objects.filter(ativo=True),
        widget=SearchableDropdownWidget(
            placeholder="Selecione um produto",
            search_placeholder="Digite para buscar produtos...",
            dropdown_type="produto",
            ajax_url="/api/produtos/search/"
        ),
        label="Produto"
    )
    
    class Meta:
        model = ItemPedido
        fields = ['produto', 'quantidade', 'preco_unitario']
        widgets = {
            'quantidade': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'preco_unitario': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
        }


class ProdutoMultipleForm(forms.Form):
    """Formulário para demonstrar seleção múltipla de produtos"""
    
    produtos = OptionalModelMultipleChoiceField(
        queryset=Produto.objects.filter(ativo=True),
        widget=SearchableDropdownMultipleWidget(
            placeholder="Selecione produtos",
            search_placeholder="Digite para buscar produtos...",
            dropdown_type="produto_multiple"
        ),
        label="Produtos Selecionados",
        required=False,
        help_text="Selecione um ou mais produtos"
    )
    
    def clean(self):
        """Validação customizada do formulário"""
        cleaned_data = super().clean()
        return cleaned_data
    
    categoria = forms.ModelChoiceField(
        queryset=Categoria.objects.filter(ativo=True),
        widget=SearchableDropdownWidget(
            placeholder="Filtrar por categoria",
            search_placeholder="Digite para buscar categorias...",
            dropdown_type="categoria"
        ),
        required=False,
        label="Filtrar por Categoria"
    )


class SearchForm(forms.Form):
    """Formulário de busca para demonstrar diferentes tipos de dropdowns"""
    
    categoria = forms.ModelChoiceField(
        queryset=Categoria.objects.filter(ativo=True),
        widget=SearchableDropdownWidget(
            placeholder="Todas as categorias",
            search_placeholder="Buscar categoria...",
            dropdown_type="categoria",
            allow_clear=True
        ),
        required=False,
        label="Categoria"
    )
    
    marca = forms.ModelChoiceField(
        queryset=Marca.objects.filter(ativo=True),
        widget=SearchableDropdownWidget(
            placeholder="Todas as marcas",
            search_placeholder="Buscar marca...",
            dropdown_type="marca",
            allow_clear=True
        ),
        required=False,
        label="Marca"
    )
    
    estado = forms.ChoiceField(
        choices=[('', 'Todos os estados')] + Cliente.ESTADOS_CHOICES,
        widget=SearchableDropdownWidget(
            placeholder="Todos os estados",
            search_placeholder="Buscar estado...",
            dropdown_type="estado",
            allow_clear=True
        ),
        required=False,
        label="Estado"
    )
    
    preco_min = forms.DecimalField(
        max_digits=10, 
        decimal_places=2,
        required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Preço mínimo'})
    )
    
    preco_max = forms.DecimalField(
        max_digits=10, 
        decimal_places=2,
        required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Preço máximo'})
    )


class AjaxDemoForm(forms.Form):
    """Formulário para demonstrar o SearchableDropdownAjaxWidget"""
    
    produto_ajax = forms.ModelChoiceField(
        queryset=Produto.objects.none(),  # Queryset vazio, será preenchido via AJAX
        widget=SearchableDropdownAjaxWidget(
            placeholder="Digite para buscar produtos...",
            search_placeholder="Digite o nome ou código do produto...",
            dropdown_type="produto_ajax",
            ajax_url="/api/produtos/search/",
            min_search_length=2,
            max_results=20,
            delay=300,
            allow_clear=True
        ),
        required=False,
        label="Produto (Busca AJAX)"
    )
    
    cliente_ajax = forms.ModelChoiceField(
        queryset=Cliente.objects.none(),  # Queryset vazio, será preenchido via AJAX
        widget=SearchableDropdownAjaxWidget(
            placeholder="Digite para buscar clientes...",
            search_placeholder="Digite o nome ou email do cliente...",
            dropdown_type="cliente_ajax",
            ajax_url="/api/clientes/search/",
            min_search_length=2,
            max_results=20,
            delay=300,
            allow_clear=True
        ),
        required=False,
        label="Cliente (Busca AJAX)"
    )
    
    categoria_filtro = forms.ModelChoiceField(
        queryset=Categoria.objects.filter(ativo=True),
        widget=SearchableDropdownWidget(
            placeholder="Filtrar por categoria",
            search_placeholder="Buscar categoria...",
            dropdown_type="categoria"
        ),
        required=False,
        label="Filtrar por Categoria"
    )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Definir querysets iniciais vazios para os campos AJAX
        self.fields['produto_ajax'].queryset = Produto.objects.none()
        self.fields['cliente_ajax'].queryset = Cliente.objects.none()


class WithInfoDemoForm(forms.Form):
    """Formulário para demonstrar o SearchableDropdownWithInfoWidget"""
    
    produto_info = forms.ModelChoiceField(
        queryset=Produto.objects.filter(ativo=True),
        widget=SearchableDropdownWithInfoWidget(
            placeholder="Selecione um produto para ver detalhes",
            search_placeholder="Digite para buscar produtos...",
            dropdown_type="produto_info",
            info_url="/api/produtos/info/",
            info_container_id="produto-info-container"
        ),
        required=False,
        label="Produto (com Informações)"
    )
    
    cliente_info = forms.ModelChoiceField(
        queryset=Cliente.objects.filter(ativo=True),
        widget=SearchableDropdownWithInfoWidget(
            placeholder="Selecione um cliente para ver detalhes",
            search_placeholder="Digite para buscar clientes...",
            dropdown_type="cliente_info",
            info_url="/api/clientes/info/",
            info_container_id="cliente-info-container"
        ),
        required=False,
        label="Cliente (com Informações)"
    )
    
    categoria_filtro = forms.ModelChoiceField(
        queryset=Categoria.objects.filter(ativo=True),
        widget=SearchableDropdownWidget(
            placeholder="Filtrar por categoria",
            search_placeholder="Buscar categoria...",
            dropdown_type="categoria"
        ),
        required=False,
        label="Filtrar por Categoria"
    )
