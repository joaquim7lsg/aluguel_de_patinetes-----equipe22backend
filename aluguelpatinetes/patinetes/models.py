from django.db import models


class Patinete(models.Model):
    codigo = models.CharField(
        max_length=20,
        unique=True,
        error_messages={"unique": "Já existe um patinete com este código."},
    )
    modelo = models.CharField(max_length=100)
    bateria_percentual = models.IntegerField(default=100)
    em_uso = models.BooleanField(default=False)
    localizacao = models.CharField(max_length=200)
    total_km = models.DecimalField(max_digits=8, decimal_places=1, default=0)
    data_cadastro = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["codigo"]

    def __str__(self):
        return f"{self.codigo} - {self.modelo}"