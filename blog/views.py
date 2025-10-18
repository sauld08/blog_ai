from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.forms import UserCreationForm
from django.views import View
from django.shortcuts import render

from .models import Post
from .forms import PostForm


class PostListView(ListView):
    """Lista pública de publicaciones. Cualquiera puede verlas."""
    model = Post
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'
    paginate_by = 10


class PostDetailView(DetailView):
    """Detalle de una publicación."""
    model = Post
    template_name = 'blog/post_detail.html'


class PostCreateView(LoginRequiredMixin, CreateView):
    """Crear una nueva publicación. Solo usuarios autenticados."""
    model = Post
    form_class = PostForm
    template_name = 'blog/post_form.html'

    def form_valid(self, form):
        # Asignar el autor logueado antes de guardar
        form.instance.author = self.request.user
        return super().form_valid(form)


class AuthorRequiredMixin(UserPassesTestMixin):
    """Mixin que verifica que el usuario sea el autor del objeto."""

    def test_func(self):
        obj = self.get_object()
        return obj.author == self.request.user


class PostUpdateView(LoginRequiredMixin, AuthorRequiredMixin, UpdateView):
    """Editar publicación. Solo el autor puede editar."""
    model = Post
    form_class = PostForm
    template_name = 'blog/post_form.html'


class PostDeleteView(LoginRequiredMixin, AuthorRequiredMixin, DeleteView):
    """Eliminar publicación. Solo el autor puede eliminar."""
    model = Post
    template_name = 'blog/post_confirm_delete.html'
    success_url = reverse_lazy('blog:post_list')


class SignUpView(View):
    """Registro de usuarios mediante UserCreationForm."""

    def get(self, request):
        form = UserCreationForm()
        return render(request, 'registration/signup.html', {'form': form})

    def post(self, request):
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
        return render(request, 'registration/signup.html', {'form': form})
