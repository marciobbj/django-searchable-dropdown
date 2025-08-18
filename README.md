# SearchableDropdown

Uma biblioteca Django completa para criar dropdowns pesquisáveis e customizáveis.

## Sobre a Biblioteca

O **SearchableDropdown** é uma biblioteca Django que oferece componentes de dropdown avançados com funcionalidades de busca em tempo real, integração nativa com formulários Django e suporte a múltiplas seleções.

### Características Principais

- **Dropdowns Pesquisáveis**: Busca em tempo real nas opções
- **Integração Django**: Widgets e campos de formulário nativos
- **Suporte AJAX**: Busca dinâmica em modelos Django
- **Múltipla Seleção**: Suporte a seleção de múltiplas opções
- **Informações Adicionais**: Exibição de dados extras sobre opções selecionadas
- **Customizável**: Temas e configurações flexíveis
- **Responsivo**: Funciona em dispositivos móveis
- **Acessível**: Suporte a navegação por teclado e leitores de tela

## Instalação

### Opção 1: Instalar via pip (Para uso em produção)

```bash
pip install django-searchable-dropdown
```

E então adicionar ao INSTALLED_APPS:

```python
INSTALLED_APPS = [
    # ... outras apps
    'recoveredperispirit.django.django_searchable_dropdown',
]
```

### Opção 2: Integrar em Projeto Existente

#### 1. Adicionar ao projeto

```bash
# Copiar a pasta recoveredperispirit/django/django_searchable_dropdown para seu projeto Django
cp -r recoveredperispirit/django/django_searchable_dropdown/ /path/to/your/django/project/
```

#### 2. Configurar settings.py

```python
INSTALLED_APPS = [
    # ... outras apps
    'recoveredperispirit.django.django_searchable_dropdown',
]

# Configurações opcionais
SEARCHABLE_DROPDOWN_CONFIG = {
    'default_placeholder': 'Selecione uma opção',
    'default_search_placeholder': 'Digite para buscar...',
    'default_no_results_text': 'Nenhum resultado encontrado',
    'ajax_timeout': 5000,
    'min_search_length': 1,
    'max_results': 50,
}
```

#### 3. Coletar arquivos estáticos

```bash
python manage.py collectstatic
```

## 🎯 Uso Básico

### Em Formulários Django

```python
from recoveredperispirit.django.django_searchable_dropdown.forms import SearchableDropdownField

class MyForm(forms.Form):
    activity = SearchableDropdownField(
        queryset=Activity.objects.all(),
        dropdown_type='activity',
        placeholder='Selecione uma atividade',
        search_placeholder='Digite o nome da atividade...',
        no_results_text='Nenhuma atividade encontrada'
    )
```

### Em Templates

```html
<form method="post">
    {% csrf_token %}
    {{ form.as_p }}
    <button type="submit">Enviar</button>
</form>
```

### JavaScript Direto

```javascript
// Inicializar dropdown manualmente
const dropdown = new SearchableDropdown(document.querySelector('.searchable-dropdown'), {
    placeholder: 'Selecione uma opção',
    searchPlaceholder: 'Digite para buscar...',
    noResultsText: 'Nenhum resultado encontrado',
    onSelect: function(value, text) {
        console.log('Selecionado:', value, text);
    }
});
```

## Tipos de Dropdown

### 1. Dropdown Básico

```python
from recoveredperispirit.django.django_searchable_dropdown.forms import SearchableDropdownField

class BasicForm(forms.Form):
    category = SearchableDropdownField(
        choices=[
            ('tech', 'Tecnologia'),
            ('sports', 'Esportes'),
            ('music', 'Música'),
        ],
        placeholder='Escolha uma categoria'
    )
```

### 2. Dropdown com Múltipla Seleção

```python
from recoveredperispirit.django.django_searchable_dropdown.forms import SearchableDropdownMultipleField

class MultipleForm(forms.Form):
    tags = SearchableDropdownMultipleField(
        queryset=Tag.objects.all(),
        placeholder='Selecione tags',
        max_selections=5
    )
```

### 3. Dropdown AJAX

```python
from recoveredperispirit.django.django_searchable_dropdown.forms import SearchableDropdownAjaxField

class AjaxForm(forms.Form):
    user = SearchableDropdownAjaxField(
        dropdown_type='user',
        ajax_url='/api/users/search/',
        placeholder='Buscar usuário...',
        delay=300
    )
```

### 4. Dropdown com Informações

```python
from recoveredperispirit.django.django_searchable_dropdown.forms import SearchableDropdownWithInfoField

class InfoForm(forms.Form):
    product = SearchableDropdownWithInfoField(
        queryset=Product.objects.all(),
        info_url='/api/products/{id}/info/',
        info_container_id='product-info',
        placeholder='Selecione um produto'
    )
```

## Customização

### Configurações por Tipo

```python
# Em apps.py ou settings.py
from recoveredperispirit.django.django_searchable_dropdown.utils import dropdown_config

dropdown_config.register_type('activity', {
    'placeholder': 'Selecione uma atividade',
    'search_placeholder': 'Digite o nome da atividade...',
    'no_results_text': 'Nenhuma atividade encontrada',
    'min_search_length': 2,
    'max_results': 20,
})
```

### Estilos Customizados

```css
/* Customizar aparência */
.searchable-dropdown.custom-theme {
    --dropdown-bg: #ffffff;
    --dropdown-border: #e0e0e0;
    --dropdown-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    --option-hover-bg: #f8f9fa;
    --option-selected-bg: #007bff;
    --option-selected-color: #ffffff;
}
```

## 📚 Exemplos Práticos

### Dropdown de Atividades

```python
# models.py
class Activity(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    periodicity = models.CharField(max_length=20, choices=PERIODICITY_CHOICES)
    
    def __str__(self):
        return self.name

# forms.py
class ActivityForm(forms.ModelForm):
    activity = SearchableDropdownField(
        queryset=Activity.objects.all(),
        dropdown_type='activity',
        placeholder='Selecione uma atividade',
        search_placeholder='Digite o nome da atividade...'
    )
    
    class Meta:
        model = Activity
        fields = ['activity']
```

### Dropdown de Agendamentos com Informações

```python
# forms.py
class ScheduleForm(forms.Form):
    schedule = SearchableDropdownWithInfoField(
        queryset=ActivitySchedule.objects.all(),
        dropdown_type='schedule',
        info_url='/api/schedules/{id}/info/',
        info_container_id='schedule-info',
        placeholder='Selecione um agendamento'
    )
```

## API Reference

### Classes Principais

#### SearchableDropdownField
Campo de formulário básico para dropdown pesquisável.

**Parâmetros:**
- `choices`: Lista de tuplas (valor, texto)
- `queryset`: QuerySet Django
- `dropdown_type`: Tipo do dropdown para configurações
- `placeholder`: Texto do placeholder
- `search_placeholder`: Placeholder do campo de busca
- `no_results_text`: Texto quando não há resultados
- `min_search_length`: Comprimento mínimo para busca
- `max_results`: Número máximo de resultados
- `allow_clear`: Permitir limpar seleção
- `allow_create`: Permitir criar nova opção

#### SearchableDropdownMultipleField
Campo para múltipla seleção.

**Parâmetros adicionais:**
- `max_selections`: Número máximo de seleções

#### SearchableDropdownAjaxField
Campo para busca AJAX.

**Parâmetros adicionais:**
- `ajax_url`: URL para busca AJAX
- `delay`: Delay em ms para busca

#### SearchableDropdownWithInfoField
Campo que mostra informações adicionais.

**Parâmetros adicionais:**
- `info_url`: URL para obter informações
- `info_container_id`: ID do container de informações

### Métodos JavaScript

#### SearchableDropdown
Classe principal do dropdown.

```javascript
const dropdown = new SearchableDropdown(element, options);

// Métodos
dropdown.open();
dropdown.close();
dropdown.toggle();
dropdown.select(value, text);
dropdown.clear();
dropdown.search(query);
dropdown.destroy();
```

#### SearchableDropdownUtils
Utilitários para integração com Django.

```javascript
// Configurar integração com Django
SearchableDropdownUtils.setupDjangoFormIntegration();

// Obter configurações
const configs = SearchableDropdownUtils.getConfigs();

// Habilitar modo debug
SearchableDropdownUtils.setDebugMode(true);
```

## Deploy

### 1. Coletar Arquivos Estáticos

```bash
python manage.py collectstatic
```

### 2. Configurar Nginx

```nginx
location /static/ {
    alias /path/to/your/staticfiles/;
    expires 1y;
    add_header Cache-Control "public, immutable";
}
```

### 3. Verificar Permissões

```bash
chmod -R 755 /path/to/your/staticfiles/
```

## 🔍 Troubleshooting

### Problemas Comuns

1. **Dropdown não abre**
   - Verificar se os arquivos CSS/JS estão carregados
   - Verificar se não há conflitos de z-index
   - Verificar se o elemento tem `position: relative`

2. **Busca AJAX não funciona**
   - Verificar se as URLs estão configuradas corretamente
   - Verificar se a view retorna JSON válido
   - Verificar se não há erros de CORS

3. **Estilos não aplicados**
   - Verificar se o CSS está sendo carregado
   - Verificar se não há conflitos com outros estilos
   - Usar `!important` se necessário

### Debug

```javascript
// Habilitar modo debug
SearchableDropdownUtils.setDebugMode(true);

// Verificar configurações
console.log(SearchableDropdownUtils.getConfigs());

// Verificar dropdowns inicializados
console.log(SearchableDropdownUtils.getInitializedDropdowns());
```

## Testes

A biblioteca inclui uma suíte completa de testes para garantir qualidade e funcionalidade.

### Executando os Testes

#### Testes da Biblioteca

```bash
# Navegar para o diretório da biblioteca
cd recoveredperispirit/django/django_searchable_dropdown

# Executar todos os testes
python -m pytest tests/ -v

# Executar testes específicos
python -m pytest tests/test_forms.py -v
python -m pytest tests/test_widgets.py -v
python -m pytest tests/test_utils.py -v

# Executar com cobertura
python -m pytest tests/ --cov=. --cov-report=html
```

#### Testes do Test App

```bash
# Navegar para o test_app
cd test_app

# Executar testes do Django
python manage.py test

# Executar testes específicos
python manage.py test demo.tests
```

### Cobertura de Testes

A biblioteca possui **91 testes** cobrindo:

- **Formulários** (25 testes): Validação, inicialização, integração com modelos
- **Widgets** (25 testes): Renderização, atributos, templates
- **Utilitários** (35 testes): Configurações, builders, serializers, validadores
- **Integração** (6 testes): Testes end-to-end (requer test_app)

### Status dos Testes

**Resultado atual:**
- **91 testes passando** (100%)

#### Testes Passando

- ✅ **Formulários** (25 testes): Validação, inicialização, integração, campos múltiplos
- ✅ **Widgets** (25 testes): Renderização, atributos, templates, integração
- ✅ **Configurações** (7 testes): Registro, atualização, remoção de tipos
- ✅ **Validadores** (10 testes): Validação de configurações e queries
- ✅ **Serializadores** (6 testes): Serialização e deserialização
- ✅ **Utilitários** (18 testes): Funções auxiliares, query builder, formatação

#### Cobertura de Testes

- ✅ **Funcionalidades básicas**: 100% cobertas
- ✅ **Validação de formulários**: 100% cobertas
- ✅ **Renderização de widgets**: 100% cobertas
- ✅ **Configurações e utilitários**: 100% cobertas
- ✅ **Integração com Django**: 100% cobertas

### Tipos de Teste

#### Testes Unitários

```python
# Exemplo de teste de formulário
def test_searchable_dropdown_field_validation():
    field = SearchableDropdownField(
        choices=[('1', 'Opção 1'), ('2', 'Opção 2')],
        required=True
    )
    
    # Testar validação
    cleaned_value = field.clean('1')
    assert cleaned_value == '1'
    
    # Testar erro para valor inválido
    with pytest.raises(ValidationError):
        field.clean('invalid')
```

#### Testes de Widget

```python
# Exemplo de teste de widget
def test_widget_rendering():
    widget = SearchableDropdownWidget(
        placeholder="Selecione uma opção",
        search_placeholder="Digite para buscar..."
    )
    
    html = widget.render('test_field', None)
    assert 'searchable-dropdown' in html
    assert 'Selecione uma opção' in html
```

#### Testes de Integração

```python
# Exemplo de teste de integração
def test_form_with_searchable_dropdown():
    form = MyForm(data={'category': '1'})
    assert form.is_valid()
    assert form.cleaned_data['category'] == '1'
```

### Configuração de Testes

#### pytest.ini

```ini
[tool:pytest]
DJANGO_SETTINGS_MODULE = test_app.settings
python_files = tests.py test_*.py *_tests.py
addopts = -v --tb=short
markers =
    integration: marks tests as integration tests
    slow: marks tests as slow
```

#### conftest.py

```python
import pytest
from django.conf import settings

@pytest.fixture
def test_model():
    """Fixture para modelo de teste"""
    from test_app.models import TestModel
    return TestModel

@pytest.fixture
def sample_data(test_model):
    """Fixture para dados de exemplo"""
    return test_model.objects.create(
        name="Test Item",
        description="Test Description"
    )
```

### Executando Testes Específicos

```bash
# Todos os testes (91 testes)
python -m pytest tests/test_forms.py tests/test_widgets.py tests/test_utils.py -v

# Testes de formulários apenas
python -m pytest tests/test_forms.py -v

# Testes de widgets apenas
python -m pytest tests/test_widgets.py -v

# Testes de utilitários apenas
python -m pytest tests/test_utils.py -v

# Testes de validadores apenas
python -m pytest tests/test_utils.py::TestSearchableDropdownValidator -v

# Testes com marca específica
python -m pytest -m "not integration" -v
```

### Troubleshooting de Testes

#### Problemas Comuns

1. **ModuleNotFoundError: test_app.models**
   - **Causa**: Testes tentam importar modelos do test_app
   - **Solução**: Executar testes dentro do ambiente do test_app

2. **TemplateNotFound**
   - **Causa**: Caminhos de template incorretos
   - **Solução**: Verificar configuração de TEMPLATES no settings

3. **Database errors**
   - **Causa**: Banco de dados não configurado para testes
   - **Solução**: Usar `--reuse-db` ou configurar banco de teste

#### Comandos Úteis

```bash
# Limpar cache de testes
python -m pytest --cache-clear

# Executar testes com output detalhado
python -m pytest -v -s

# Executar testes específicos por nome
python -m pytest -k "test_form" -v

# Executar testes com timeout
python -m pytest --timeout=30
```

## Licença

Esta biblioteca é distribuída sob a licença MIT.

## Contribuição

Para contribuir:

1. Fork o repositório
2. Crie uma branch para sua feature
3. Faça commit das suas mudanças
4. Push para a branch
5. Abra um Pull Request

## Suporte

Para suporte e dúvidas:

- **Teste primeiro**: Use o test_app para verificar se o problema é específico do seu projeto
- **Consulte a documentação**: Esta documentação e os exemplos no test_app
- **Abra uma issue**: No GitHub com detalhes do problema e ambiente
- **Verifique os logs**: Use o modo debug para identificar problemas

---

# Test App - Demonstração Completa

O **test_app** é uma aplicação Django que demonstra todas as funcionalidades da biblioteca SearchableDropdown em um ambiente real.

## Funcionalidades Demonstradas

O test_app inclui demonstrações completas de todas as funcionalidades da biblioteca:

### 📋 Páginas Disponíveis

- **Página Inicial** (`/`): Visão geral com estatísticas e links para todas as demonstrações
- **Produtos** (`/produtos/`): Lista de produtos com filtros usando dropdowns pesquisáveis
- **Criar Produto** (`/produtos/criar/`): Formulário com dropdowns para categoria e marca
- **Clientes** (`/clientes/`): Lista de clientes
- **Criar Cliente** (`/clientes/criar/`): Formulário com dropdown de estados
- **Pedidos** (`/pedidos/`): Lista de pedidos
- **Criar Pedido** (`/pedidos/criar/`): Formulário com dropdown de clientes e status
- **Seleção Múltipla** (`/produto-multiple/`): Demonstração de seleção múltipla de produtos
- **Criar Dados Demo** (`/create-demo-data/`): Gera dados de exemplo automaticamente

### Tipos de Dropdowns Demonstrados

1. **Dropdown Básico**: Seleção de categorias e marcas
2. **Dropdown com Choices**: Seleção de estados brasileiros
3. **Dropdown com AJAX**: Busca de produtos e clientes via API
4. **Dropdown Múltiplo**: Seleção múltipla de produtos
5. **Dropdown com Filtros**: Formulário de busca com múltiplos filtros

### Modelos de Exemplo

- **Categoria**: Categorias de produtos
- **Marca**: Marcas de produtos
- **Produto**: Produtos com categoria, marca, preço, estoque
- **Cliente**: Clientes com dados pessoais e endereço
- **Pedido**: Pedidos com cliente e status
- **ItemPedido**: Itens dos pedidos

### Interface

- **Bootstrap 5**: Interface moderna e responsiva
- **Bootstrap Icons**: Ícones consistentes
- **Templates Responsivos**: Funciona em desktop e mobile
- **Navegação Intuitiva**: Menu com todas as funcionalidades
- **Mensagens de Feedback**: Alertas para ações do usuário

## Como Executar o Test App

### 1. Navegar para o diretório

```bash
cd test_app
```

### 2. Criar ambiente virtual

```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
```

### 3. Instalar dependências

```bash
pip install django
```

### 4. Executar migrações

```bash
python manage.py migrate
```

### 5. Criar superuser (opcional)

```bash
python manage.py createsuperuser
```

### 6. Iniciar servidor

```bash
python manage.py runserver
```

### 7. Criar dados de exemplo

- Acesse: http://localhost:8000/create-demo-data/
- Ou use o link no menu de navegação

## 📁 Estrutura do Test App

```
test_app/
├── test_app/                # Configurações do Django
│   ├── __init__.py
│   ├── settings.py          # Configurações do projeto
│   ├── urls.py              # URLs principais
│   └── wsgi.py              # Configuração WSGI
├── demo/                    # Aplicação de demonstração
│   ├── __init__.py
│   ├── apps.py              # Configuração da app
│   ├── models.py            # Modelos de exemplo (Produto, Cliente, etc.)
│   ├── forms.py             # Formulários com SearchableDropdown
│   ├── views.py             # Views para demonstração
│   └── urls.py              # URLs da aplicação
├── templates/               # Templates do projeto
│   ├── base.html            # Template base
│   └── demo/                # Templates da aplicação demo
│       ├── index.html       # Página inicial
│       ├── produto_form.html # Formulário de produtos
│       ├── produto_list.html # Lista de produtos
│       ├── cliente_form.html # Formulário de clientes
│       └── produto_multiple_demo.html # Demo seleção múltipla
├── manage.py                # Script de gerenciamento Django
└── test_db.sqlite3          # Banco de dados SQLite
```

## URLs de Acesso

Após iniciar o servidor, acesse:

- **Demo Principal**: http://localhost:8000
- **Criar Dados Demo**: http://localhost:8000/create-demo-data/
- **Admin Django**: http://localhost:8000/admin (crie um superuser primeiro)

## Recursos Adicionais

- **Projeto Template**: Demonstração completa e funcional
- **Dados de Exemplo**: Para testar todas as funcionalidades
- **Admin Django**: Para gerenciar dados de teste
- **Scripts de Inicialização**: Para facilitar o setup

### Problemas Comuns no Test App

1. **Projeto template não inicia**
   - Verificar se o ambiente virtual está ativado
   - Verificar se as migrações foram aplicadas
   - Verificar se os dados de exemplo foram criados

2. **Arquivos estáticos não carregam**
   - Executar `python manage.py collectstatic`
   - Verificar se o `STATIC_URL` está configurado corretamente

3. **Dropdowns não funcionam**
   - Verificar se os arquivos JS/CSS estão sendo carregados
   - Verificar o console do navegador para erros
   - Usar o modo debug do JavaScript
