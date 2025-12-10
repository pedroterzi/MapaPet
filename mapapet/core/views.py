from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect
from .forms import CadastroForm
from .models import Usuario
from .forms import LoginForm
from django.contrib import messages

def cadastro_view(request):
    if request.method == "POST":
        form = CadastroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('cadastro_sucesso')
    else:
        form = CadastroForm()

    return render(request, "cadastro.html", {"form": form})


def cadastro_sucesso(request):
    return render(request, "cadastro_sucesso.html")


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            senha = form.cleaned_data['senha']
            try:
                user = Usuario.objects.get(email=email, senha=senha)
                return redirect('index')  
            except Usuario.DoesNotExist:
                messages.error(request, "Usuário ou senha inválidos.")
    else:
        form = LoginForm()

    return render(request, 'login.html', {'form': form})

from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Pet, PetFoto


def cadastro_pet(request):
    """
    View de cadastro de pets:
    - valida os campos do formulário
    - exige pelo menos uma foto
    - salva Pet + PetFoto (1:N)
    - mostra mensagens de erro/sucesso
    - lista pets cadastrados recentemente
    """

    # Pets cadastrados recentemente (para Tarefa 3)
    recentes = Pet.objects.order_by("-criado_em")[:6]

    if request.method == "POST":
        # ----- PEGANDO OS CAMPOS DO FORM (somente do pet) -----
        nome_pet = request.POST.get("nome_pet", "").strip()
        raca     = request.POST.get("raca", "").strip()
        idade    = request.POST.get("idade", "").strip()
        porte    = request.POST.get("porte", "").strip()
        sexo     = request.POST.get("sexo", "").strip()
        vacinado = request.POST.get("vacinado", "").strip()
        castrado = request.POST.get("castrado", "").strip()
        vermifugado = request.POST.get("vermifugado", "").strip()
        temperamento = request.POST.get("temperamento", "").strip()
        descricao    = request.POST.get("descricao", "").strip()

        # várias fotos (name="fotos" + multiple no HTML)
        fotos = request.FILES.getlist("fotos")

        erros = False

        # ----- VALIDAÇÕES BÁSICAS -----
        if not nome_pet:
            erros = True
            messages.error(request, "Informe o nome do pet.")

        if not raca:
            erros = True
            messages.error(request, "Informe a raça do pet.")

        if not idade:
            erros = True
            messages.error(request, "Selecione a idade do pet.")

        if not porte:
            erros = True
            messages.error(request, "Selecione o porte do pet.")

        if not sexo:
            erros = True
            messages.error(request, "Selecione o sexo do pet.")

        if not vacinado:
            erros = True
            messages.error(request, "Informe se o pet é vacinado.")

        if not castrado:
            erros = True
            messages.error(request, "Informe se o pet é castrado.")

        if not fotos:
            erros = True
            messages.error(request, "Envie pelo menos uma foto do pet.")

        # Se deu erro → volta pro template com os valores preenchidos
        if erros:
            context = {
                "old": request.POST,
                "recentes": recentes,
            }
            return render(request, "appmapapet/cadastro_pet.html", context)

        # ----- SALVA O PET -----
        # usa a primeira foto como capa do Pet
        pet = Pet.objects.create(
            nome_pet=nome_pet,
            raca=raca,
            idade=idade,
            porte=porte,
            sexo=sexo,
            vacinado=vacinado,
            castrado=castrado,
            vermifugado=vermifugado,  # 👉 novo campo
            temperamento=temperamento,
            descricao=descricao,
            foto=fotos[0],  # capa
        )

        # ----- SALVA FOTOS EXTRAS (1:N) -----
        for arquivo in fotos:
            PetFoto.objects.create(pet=pet, imagem=arquivo)

        messages.success(request, "Pet cadastrado com sucesso!")
        return redirect("cadastro_pet")

    # GET → mostra o formulário vazio + pets recentes
    context = {
        "recentes": recentes,
        "old": {},  # pra evitar qualquer problema de variável no template
    }
    return render(request, "appmapapet/cadastro_pet.html", context)

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import PetForm
from .models import Pet, CentroAdocao, Mensagem


@login_required
def conta_logada(request):
    centro = CentroAdocao.objects.get(usuario=request.user)
    return render(request, 'minhaConta.html', {"centro": centro})


@login_required
def painel(request):
    centro = CentroAdocao.objects.get(usuario=request.user)
    return render(request, "minhaConta.html", {"centro": centro})


@login_required
def lista_pets(request):
    centro = CentroAdocao.objects.get(usuario=request.user)
    pets = centro.pets.all()
    return render(request, "lista_pets.html", {"pets": pets})


@login_required
def adicionar_pet(request):
    centro = CentroAdocao.objects.get(usuario=request.user)

    if request.method == "POST":
        form = PetForm(request.POST)
        if form.is_valid():
            pet = form.save(commit=False)
            pet.centro = centro
            pet.save()
            return redirect("lista_pets")
    else:
        form = PetForm()

    return render(request, "adicionar_pet.html", {"form": form})


@login_required
def meus_pets(request):
    centro = CentroAdocao.objects.get(usuario=request.user)
    pets = Pet.objects.filter(centro=centro)
    return render(request, "meus_pets.html", {"pets": pets})


@login_required
def mensagens(request):
    centro = CentroAdocao.objects.get(usuario=request.user)
    mensagens = Mensagem.objects.filter(pet__centro=centro)
    return render(request, "mensagens.html", {"mensagens": mensagens})

from django.shortcuts import render, redirect
from.models import Animal, Usuario, TextoAlimentacao
from .forms import AnimalForm, UsuarioForm


# Create your views here.
def main_page(request):
    nomes = Animal.objects.all()
    autor = 'Rodrigo Valente'
    context = {
        "autor": autor,
        'nomes':nomes
        #"filmes" = [

#{ "titulo": "O Sexto Sentido", "img": "https://m.media-amazon.com/images/I/41P3O-6xKSL.jpg" },
#{ "titulo": "O Grande Truque", "img": "https://m.media-amazon.com/images/I/41P3O-6xKSL.jpg" },

#]
    }
    return render(request, "index.html", context)

def alimentacao(request):
    texto = TextoAlimentacao.objects.first()  # pega o primeiro registro
    context = {
        "texto": texto
    }
    return render(request, "alimentacao.html", context)

def rotina(request):
    return render(request, "rotina.html")