from django.shortcuts import render, redirect
from .models import Post
from django.utils import timezone
from .forms import PostForm
from rest_framework import permissions, viewsets
from .serializers import PostSerializer

def post_list(request):
    posts = Post.objects.filter(text__contains = "giocatore")
    return render(request, 'blog/post_list.html', {"posts": posts})


def post_new(request):
    if request.method == "POST":
        # 1. TRADUZIONE: passi i dati grezzi del browser (request.POST) dentro lo stampo
        form = PostForm(request.POST)
        
        # 2. CONTROLLO: verifichi che titolo e testo rispettino le regole del Model
        if form.is_valid():
            # 3. CREAZIONE OGGETTO: la form genera l'istanza Post in RAM
            post = form.save(commit=False)
            post.author = request.user
            post.published_date = timezone.now()
            
            # 4. SALVATAGGIO: scrivi l'oggetto nel database db.sqlite3
            post.save()
            return redirect('post_detail', pk=post.pk)
    else:
        # Quando apri la pagina per la prima volta (richiesta GET), 
        # crei una form vuota da mostrare all'utente
        form = PostForm()

    return render(request, 'blog/post_edit.html', {'form': form})

# per far funzionare bisogna modificare anche il template


class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.filter(text__contains = "giocatore")
    serializer_class = PostSerializer
