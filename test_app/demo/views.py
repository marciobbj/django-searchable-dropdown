"""
Views para demonstrar o django-searchable-dropdown
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Categoria, Marca, Produto, Cliente, Pedido, ItemPedido
from .forms import (
    ProdutoForm, ClienteForm, PedidoForm, ItemPedidoForm, 
    ProdutoMultipleForm, SearchForm, AjaxDemoForm, WithInfoDemoForm
)


def index(request):
    """Página inicial com links para todas as demonstrações"""
    context = {
        'total_produtos': Produto.objects.count(),
        'total_clientes': Cliente.objects.count(),
        'total_pedidos': Pedido.objects.count(),
        'total_categorias': Categoria.objects.count(),
    }
    return render(request, 'demo/index.html', context)


def produto_list(request):
    """Lista de produtos com formulário de busca"""
    form = SearchForm(request.GET or None)
    produtos = Produto.objects.filter(ativo=True)
    
    if form.is_valid():
        if form.cleaned_data.get('categoria'):
            produtos = produtos.filter(categoria=form.cleaned_data['categoria'])
        if form.cleaned_data.get('marca'):
            produtos = produtos.filter(marca=form.cleaned_data['marca'])
        if form.cleaned_data.get('preco_min'):
            produtos = produtos.filter(preco__gte=form.cleaned_data['preco_min'])
        if form.cleaned_data.get('preco_max'):
            produtos = produtos.filter(preco__lte=form.cleaned_data['preco_max'])
    
    paginator = Paginator(produtos, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'form': form,
        'page_obj': page_obj,
        'produtos': page_obj,
    }
    return render(request, 'demo/produto_list.html', context)


def produto_create(request):
    """Criar novo produto"""
    if request.method == 'POST':
        form = ProdutoForm(request.POST)
        if form.is_valid():
            produto = form.save()
            messages.success(request, f'Produto "{produto.nome}" criado com sucesso!')
            return redirect('demo:produto_list')
    else:
        form = ProdutoForm()
    
    context = {
        'form': form,
        'title': 'Criar Produto',
        'action': 'Criar'
    }
    return render(request, 'demo/produto_form.html', context)


def produto_update(request, pk):
    """Atualizar produto existente"""
    produto = get_object_or_404(Produto, pk=pk)
    
    if request.method == 'POST':
        form = ProdutoForm(request.POST, instance=produto)
        if form.is_valid():
            produto = form.save()
            messages.success(request, f'Produto "{produto.nome}" atualizado com sucesso!')
            return redirect('demo:produto_list')
    else:
        form = ProdutoForm(instance=produto)
    
    context = {
        'form': form,
        'produto': produto,
        'title': 'Editar Produto',
        'action': 'Atualizar'
    }
    return render(request, 'demo/produto_form.html', context)


def cliente_list(request):
    """Lista de clientes"""
    clientes = Cliente.objects.all()
    paginator = Paginator(clientes, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'clientes': page_obj,
    }
    return render(request, 'demo/cliente_list.html', context)


def cliente_create(request):
    """Criar novo cliente"""
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            cliente = form.save()
            messages.success(request, f'Cliente "{cliente.nome}" criado com sucesso!')
            return redirect('demo:cliente_list')
    else:
        form = ClienteForm()
    
    context = {
        'form': form,
        'title': 'Criar Cliente',
        'action': 'Criar'
    }
    return render(request, 'demo/cliente_form.html', context)


def cliente_update(request, pk):
    """Atualizar cliente existente"""
    cliente = get_object_or_404(Cliente, pk=pk)
    
    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            cliente = form.save()
            messages.success(request, f'Cliente "{cliente.nome}" atualizado com sucesso!')
            return redirect('demo:cliente_list')
    else:
        form = ClienteForm(instance=cliente)
    
    context = {
        'form': form,
        'cliente': cliente,
        'title': 'Editar Cliente',
        'action': 'Atualizar'
    }
    return render(request, 'demo/cliente_form.html', context)


def pedido_list(request):
    """Lista de pedidos"""
    pedidos = Pedido.objects.all()
    paginator = Paginator(pedidos, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'pedidos': page_obj,
    }
    return render(request, 'demo/pedido_list.html', context)


def pedido_create(request):
    """Criar novo pedido"""
    if request.method == 'POST':
        form = PedidoForm(request.POST)
        if form.is_valid():
            pedido = form.save()
            messages.success(request, f'Pedido #{pedido.id} criado com sucesso!')
            return redirect('demo:pedido_list')
    else:
        form = PedidoForm()
    
    context = {
        'form': form,
        'title': 'Criar Pedido',
        'action': 'Criar'
    }
    return render(request, 'demo/pedido_form.html', context)


def pedido_update(request, pk):
    """Atualizar pedido existente"""
    pedido = get_object_or_404(Pedido, pk=pk)
    
    if request.method == 'POST':
        form = PedidoForm(request.POST, instance=pedido)
        if form.is_valid():
            pedido = form.save()
            messages.success(request, f'Pedido #{pedido.id} atualizado com sucesso!')
            return redirect('demo:pedido_list')
    else:
        form = PedidoForm(instance=pedido)
    
    context = {
        'form': form,
        'pedido': pedido,
        'title': 'Editar Pedido',
        'action': 'Atualizar'
    }
    return render(request, 'demo/pedido_form.html', context)


def produto_multiple_demo(request):
    """Demonstração de seleção múltipla de produtos"""
    if request.method == 'POST':
        form = ProdutoMultipleForm(request.POST)
        
        # Verificar se há produtos selecionados mesmo se o formulário não for válido
        produtos_data = request.POST.getlist('produtos')
        
        if form.is_valid():
            produtos = form.cleaned_data.get('produtos', [])
            categoria = form.cleaned_data.get('categoria')
            
            if produtos:
                messages.success(request, f'{len(produtos)} produtos selecionados!')
            else:
                messages.info(request, 'Nenhum produto foi selecionado.')
            
            return redirect('demo:produto_multiple_demo')
        else:
            # Se o formulário não é válido, mas tem produtos, mostrar quantos foram processados
            if produtos_data and len(produtos_data) > 0:
                messages.warning(request, f'{len(produtos_data)} produtos foram selecionados, mas há erros no formulário.')
            else:
                messages.error(request, 'Erro no formulário. Verifique os dados.')
    else:
        form = ProdutoMultipleForm()
    
    context = {
        'form': form,
        'title': 'Seleção Múltipla de Produtos'
    }
    return render(request, 'demo/produto_multiple_demo.html', context)


def ajax_demo(request):
    """Demonstração do SearchableDropdownAjaxWidget"""
    if request.method == 'POST':
        form = AjaxDemoForm(request.POST)
        
        if form.is_valid():
            produto = form.cleaned_data.get('produto_ajax')
            cliente = form.cleaned_data.get('cliente_ajax')
            categoria = form.cleaned_data.get('categoria_filtro')
            
            if produto:
                messages.success(request, f'Produto selecionado: {produto.nome}')
            if cliente:
                messages.success(request, f'Cliente selecionado: {cliente.nome}')
            if categoria:
                messages.info(request, f'Filtro aplicado: {categoria.nome}')
            
            return redirect('demo:ajax_demo')
        else:
            messages.error(request, 'Erro no formulário. Verifique os dados.')
    else:
        form = AjaxDemoForm()
    
    context = {
        'form': form,
        'title': 'Demonstração AJAX'
    }
    return render(request, 'demo/ajax_demo.html', context)


def with_info_demo(request):
    """Demonstração do SearchableDropdownWithInfoWidget"""
    if request.method == 'POST':
        form = WithInfoDemoForm(request.POST)
        
        if form.is_valid():
            produto = form.cleaned_data.get('produto_info')
            cliente = form.cleaned_data.get('cliente_info')
            categoria = form.cleaned_data.get('categoria_filtro')
            
            if produto:
                messages.success(request, f'Produto selecionado: {produto.nome}')
            if cliente:
                messages.success(request, f'Cliente selecionado: {cliente.nome}')
            if categoria:
                messages.info(request, f'Filtro aplicado: {categoria.nome}')
            
            return redirect('demo:with_info_demo')
        else:
            messages.error(request, 'Erro no formulário. Verifique os dados.')
    else:
        form = WithInfoDemoForm()
    
    context = {
        'form': form,
        'title': 'Demonstração com Informações'
    }
    return render(request, 'demo/with_info_demo.html', context)


# API Views para AJAX
def api_produtos_search(request):
    """API para busca de produtos via AJAX"""
    query = request.GET.get('q', '')
    if len(query) < 2:
        return JsonResponse({'results': []})
    
    produtos = Produto.objects.filter(
        Q(nome__icontains=query) | Q(codigo__icontains=query),
        ativo=True
    )[:20]
    
    results = [
        {
            'id': produto.id,
            'text': f"{produto.nome} - {produto.marca.nome} (R$ {produto.preco})"
        }
        for produto in produtos
    ]
    
    return JsonResponse({'results': results})


def api_clientes_search(request):
    """API para busca de clientes via AJAX"""
    query = request.GET.get('q', '')
    if len(query) < 2:
        return JsonResponse({'results': []})
    
    clientes = Cliente.objects.filter(
        Q(nome__icontains=query) | Q(email__icontains=query),
        ativo=True
    )[:20]
    
    results = [
        {
            'id': cliente.id,
            'text': f"{cliente.nome} ({cliente.email})"
        }
        for cliente in clientes
    ]
    
    return JsonResponse({'results': results})


def api_produtos_info(request):
    """API para informações detalhadas de produtos"""
    produto_id = request.GET.get('id')
    if not produto_id:
        return JsonResponse({'error': 'ID do produto não fornecido'}, status=400)
    
    try:
        produto = Produto.objects.get(id=produto_id, ativo=True)
        info = {
            'id': produto.id,
            'nome': produto.nome,
            'codigo': produto.codigo,
            'preco': str(produto.preco),
            'estoque': produto.estoque,
            'categoria': produto.categoria.nome,
            'marca': produto.marca.nome,
            'descricao': produto.descricao or 'Sem descrição',
            'ativo': produto.ativo
        }
        return JsonResponse(info)
    except Produto.DoesNotExist:
        return JsonResponse({'error': 'Produto não encontrado'}, status=404)


def api_clientes_info(request):
    """API para informações detalhadas de clientes"""
    cliente_id = request.GET.get('id')
    if not cliente_id:
        return JsonResponse({'error': 'ID do cliente não fornecido'}, status=400)
    
    try:
        cliente = Cliente.objects.get(id=cliente_id, ativo=True)
        info = {
            'id': cliente.id,
            'nome': cliente.nome,
            'email': cliente.email,
            'telefone': cliente.telefone or 'Não informado',
            'cpf': cliente.cpf or 'Não informado',
            'data_nascimento': cliente.data_nascimento.strftime('%d/%m/%Y') if cliente.data_nascimento else 'Não informado',
            'estado': cliente.estado or 'Não informado',
            'cidade': cliente.cidade or 'Não informado',
            'ativo': cliente.ativo
        }
        return JsonResponse(info)
    except Cliente.DoesNotExist:
        return JsonResponse({'error': 'Cliente não encontrado'}, status=404)


def create_demo_data(request):
    """Criar dados de demonstração"""
    from django.conf import settings
    import random
    from decimal import Decimal
    
    # Criar categorias
    categorias = [
        'Eletrônicos', 'Informática', 'Livros', 'Roupas', 'Calçados',
        'Casa e Jardim', 'Esportes', 'Brinquedos', 'Automotivo', 'Saúde'
    ]
    
    for nome in categorias:
        Categoria.objects.get_or_create(
            nome=nome,
            defaults={'descricao': f'Categoria de {nome}'}
        )
    
    # Criar marcas
    marcas = [
        ('Apple', 'Estados Unidos'),
        ('Samsung', 'Coreia do Sul'),
        ('Nike', 'Estados Unidos'),
        ('Adidas', 'Alemanha'),
        ('Microsoft', 'Estados Unidos'),
        ('Sony', 'Japão'),
        ('LG', 'Coreia do Sul'),
        ('Canon', 'Japão'),
        ('Nintendo', 'Japão'),
        ('Coca-Cola', 'Estados Unidos'),
    ]
    
    for nome, pais in marcas:
        Marca.objects.get_or_create(
            nome=nome,
            defaults={'pais_origem': pais}
        )
    
    # Criar produtos
    produtos_nomes = [
        'Smartphone Galaxy S21', 'iPhone 13 Pro', 'Notebook Dell Inspiron',
        'Mouse Logitech', 'Teclado Mecânico', 'Monitor LG 24"',
        'Fone de Ouvido Sony', 'Câmera Canon EOS', 'Console PlayStation 5',
        'Tênis Nike Air Max', 'Camiseta Adidas', 'Livro Python para Iniciantes',
        'Bicicleta Mountain Bike', 'Skate Profissional', 'Bola de Futebol',
        'Relógio Smartwatch', 'Tablet iPad', 'Impressora HP', 'Webcam HD',
        'Alto-falante Bluetooth'
    ]
    
    categorias_objs = list(Categoria.objects.all())
    marcas_objs = list(Marca.objects.all())
    
    for i in range(settings.DEMO_DATA_COUNT):
        nome = random.choice(produtos_nomes) + f" {i+1}"
        categoria = random.choice(categorias_objs)
        marca = random.choice(marcas_objs)
        preco = Decimal(str(random.uniform(10.0, 2000.0))).quantize(Decimal('0.01'))
        estoque = random.randint(0, 100)
        
        Produto.objects.get_or_create(
            codigo=f"PROD{i+1:04d}",
            defaults={
                'nome': nome,
                'categoria': categoria,
                'marca': marca,
                'preco': preco,
                'descricao': f'Descrição do produto {nome}',
                'estoque': estoque,
                'ativo': True
            }
        )
    
    # Criar clientes
    nomes = [
        'João Silva', 'Maria Santos', 'Pedro Oliveira', 'Ana Costa',
        'Carlos Ferreira', 'Lucia Rodrigues', 'Roberto Almeida',
        'Fernanda Lima', 'Ricardo Gomes', 'Patricia Martins'
    ]
    
    cidades_estados = [
        ('São Paulo', 'SP'), ('Rio de Janeiro', 'RJ'), ('Belo Horizonte', 'MG'),
        ('Salvador', 'BA'), ('Fortaleza', 'CE'), ('Brasília', 'DF'),
        ('Curitiba', 'PR'), ('Recife', 'PE'), ('Porto Alegre', 'RS'),
        ('Manaus', 'AM')
    ]
    
    for i in range(50):
        nome = random.choice(nomes) + f" {i+1}"
        email = f"{nome.lower().replace(' ', '.')}@email.com"
        cidade, estado = random.choice(cidades_estados)
        
        Cliente.objects.get_or_create(
            email=email,
            defaults={
                'nome': nome,
                'telefone': f"(11) 9{random.randint(1000, 9999)}-{random.randint(1000, 9999)}",
                'cpf': f"{random.randint(100000000, 999999999):03d}.{random.randint(100000, 999999):03d}.{random.randint(100, 999):03d}-{random.randint(10, 99):02d}",
                'estado': estado,
                'cidade': cidade,
                'ativo': True
            }
        )
    
    messages.success(request, f'Dados de demonstração criados com sucesso!')
    return redirect('demo:index')
