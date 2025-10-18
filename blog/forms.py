from django import forms
from .models import Post


class PostForm(forms.ModelForm):
    """Formulario para crear/editar publicaciones."""

    class Meta:
        model = Post
        fields = ['title', 'subtitle', 'body', 'image']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'subtitle': forms.TextInput(attrs={'class': 'form-control'}),
            'body': forms.Textarea(attrs={'class': 'form-control', 'rows': 6}),
        }
