from django.db import models
from django.contrib.auth.models import User

class Tarea(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)  # quién creó la tarea
    titulo = models.CharField(max_length=100)
    descripcion = models.TextField()
    creada = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.titulo} ({self.usuario.username})"
