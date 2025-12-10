from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Usuario, Pet, FotoPet, Mensagem, TextoInformativo
from .forms import CadastroUsuarioForm, LoginForm, CadastroPetForm, MensagemForm, BuscaPetForm


def pagina_inicial(request):
    """Página inicial com busca e pets disponíveis"""
    form = BuscaPetForm(request.GET or None)
    pets = Pet.objects.filter(disponivel=True).select_related('usuario').prefetch_related('fotos')
    
    # Aplicar filtros se houver
    if form.is_valid():
        localizacao = form.cleaned_data.get('localizacao')
        idade = form.cleaned_data.get('idade')
        porte = form.cleaned_data.get('porte')
        sexo = form.cleaned_data.get('sexo')
        
        if localizacao:
            pets = pets.filter(localizacao=localizacao)
        if idade:
            pets = pets.filter(idade=idade)
        if porte:
            pets = pets.filter(porte=porte)
        if sexo:
            pets = pets.filter(sexo=sexo)
    
    # Limitar a 9 pets na página inicial
    pets = pets[:9]
    
    context = {
        'form': form,
        'pets': pets,
    }
    return render(request, 'pagina_inicial.html', context)


def sobre(request):
    """Página sobre o projeto"""
    return render(request, 'pagina_sobre.html')


def ajuda(request):
    """Página de doações/ajuda"""
    return render(request, 'ajuda.html')


def cadastro(request):
    """Cadastro de novos usuários"""
    if request.method == 'POST':
        form = CadastroUsuarioForm(request.POST)
        if form.is_valid():
            try:
                user = form.save()
                messages.success(request, 'Cadastro realizado com sucesso!')
                return redirect('cadastro_sucesso')
            except Exception as e:
                # Captura erros inesperados (como IntegrityError)
                messages.error(request, f'Erro ao cadastrar: {str(e)}. Por favor, verifique os dados e tente novamente.')
    else:
        form = CadastroUsuarioForm()
    
    return render(request, 'cadastro.html', {'form': form})


def cadastro_sucesso(request):
    """Página de confirmação de cadastro"""
    return render(request, 'cadastro_sucesso.html')


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)

        if form.is_valid():
            email = form.cleaned_data['email']
            senha = form.cleaned_data['senha']

            user = authenticate(request, email=email, password=senha)

            if user:
                login(request, user)
                messages.success(request, f"Bem-vindo(a), {user.first_name}!")
                return redirect('conta_logada')
            else:
                messages.error(request, "E-mail ou senha incorretos.")
    else:
        form = LoginForm()

    return render(request, 'login.html', {'form': form})



@login_required
def logout_view(request):
    """Logout de usuários"""
    logout(request)
    messages.info(request, 'Você saiu da sua conta.')
    return redirect('pagina_inicial')


@login_required
def conta_logada(request):
    """Painel do usuário logado"""
    usuario = request.user
    
    # Contar pets e mensagens
    total_pets = Pet.objects.filter(usuario=usuario).count()
    mensagens_nao_lidas = Mensagem.objects.filter(
        pet__usuario=usuario,
        lida=False
    ).count()
    
    context = {
        'usuario': usuario,
        'total_pets': total_pets,
        'mensagens_nao_lidas': mensagens_nao_lidas,
    }
    return render(request, 'minhaConta.html', context)


@login_required
def cadastrar_pet(request):
    """Cadastro de novo pet"""
    if request.method == 'POST':
        form = CadastroPetForm(request.POST, request.FILES)
        if form.is_valid():
            pet = form.save(commit=False)
            pet.usuario = request.user
            pet.save()
            
            # Processar múltiplas fotos
            fotos = request.FILES.getlist('fotos')
            for i, foto in enumerate(fotos):
                FotoPet.objects.create(
                    pet=pet,
                    imagem=foto,
                    principal=(i == 0)  # Primeira foto é a principal
                )
            
            messages.success(request, f'Pet {pet.nome_pet} cadastrado com sucesso!')
            return redirect('meus_pets')
        else:
            # Manter dados preenchidos em caso de erro
            context = {
                'form': form,
                'old': request.POST,
            }
            return render(request, 'cadastro_pet.html', context)
    else:
        form = CadastroPetForm()
        
        # Buscar pets recentes para exibir
        recentes = Pet.objects.filter(
            disponivel=True
        ).prefetch_related('fotos').order_by('-data_cadastro')[:6]
        
        context = {
            'form': form,
            'recentes': recentes,
        }
        return render(request, 'cadastro_pet.html', context)


@login_required
def meus_pets(request):
    """Lista de pets do usuário"""
    pets = Pet.objects.filter(usuario=request.user).prefetch_related('fotos').order_by('-data_cadastro')
    
    context = {
        'pets': pets,
    }
    return render(request, 'meus_pets.html', context)


@login_required
def deletar_pet(request, pet_id):
    """Deletar um pet (apenas se for do usuário logado)"""
    pet = get_object_or_404(Pet, id=pet_id)
    
    # Verificar se o pet pertence ao usuário logado
    if pet.usuario != request.user:
        messages.error(request, 'Você não tem permissão para excluir este pet.')
        return redirect('meus_pets')
    
    nome_pet = pet.nome_pet
    
    # Deletar o pet (as fotos serão deletadas automaticamente devido ao CASCADE)
    pet.delete()
    
    messages.success(request, f'Pet {nome_pet} excluído com sucesso!')
    return redirect('meus_pets')


@login_required
def mensagens(request):
    """Mensagens recebidas sobre os pets"""
    msgs = Mensagem.objects.filter(
        pet__usuario=request.user
    ).select_related('pet').order_by('-data')
    
    # Marcar como lidas
    msgs.update(lida=True)
    
    context = {
        'mensagens': msgs,
    }
    return render(request, 'mensagens.html', context)


def perfil_pet(request, pet_id):
    """Página de perfil individual do pet"""
    # Verificar se o usuário é o dono do pet
    is_owner = request.user.is_authenticated
    
    # Se for o dono, pode ver mesmo se não estiver disponível
    if is_owner:
        pet = get_object_or_404(
            Pet.objects.prefetch_related('fotos').select_related('usuario'),
            id=pet_id,
            usuario=request.user
        )
        is_owner = True
    else:
        # Se não for o dono, só pode ver se estiver disponível
        pet = get_object_or_404(
            Pet.objects.prefetch_related('fotos').select_related('usuario'),
            id=pet_id,
            disponivel=True
        )
        is_owner = False
    
    if request.method == 'POST':
        form = MensagemForm(request.POST)
        if form.is_valid():
            mensagem = form.save(commit=False)
            mensagem.pet = pet
            mensagem.save()
            messages.success(request, 'Mensagem enviada com sucesso!')
            return redirect('perfil_pet', pet_id=pet.id)
        else:
            # Se o formulário não for válido, mostrar erros
            messages.error(request, 'Por favor, corrija os erros no formulário.')
    else:
        form = MensagemForm()
    
    context = {
        'pet': pet,
        'form': form,
        'is_owner': is_owner,
    }
    return render(request, 'perfil_pet.html', context)


def contato(request):
    """Página de contato geral"""
    # Buscar usuários do tipo ONG para o select
    usuarios_ong = Usuario.objects.filter(tipo='ONG')
    
    if request.method == 'POST':
        nome = request.POST.get('nome')
        email = request.POST.get('email')
        centro = request.POST.get('centro')
        mensagem_texto = request.POST.get('mensagem')
        
        # Aqui você pode processar o envio de email ou salvar no banco
        messages.success(request, 'Mensagem enviada com sucesso!')
        return redirect('contato')
    
    context = {
        'usuarios_ong': usuarios_ong,
    }
    return render(request, 'pagina_contato.html', context)


def alimentacao(request):
    """Página informativa sobre alimentação"""
    texto = TextoInformativo.objects.filter(secao='alimentacao').first()
    
    context = {
        'texto': texto,
    }
    return render(request, 'alimentacao.html', context)


def rotina(request):
    """Página informativa sobre rotina"""
    texto = TextoInformativo.objects.filter(secao='rotina').first()
    
    context = {
        'texto': texto,
    }
    return render(request, 'rotina.html', context)