from django.db import models
from perfiles.models import Perfil   
from django.utils import timezone


class Alimento(models.Model):
    nombre = models.CharField(max_length=100)
    categoria = models.CharField(max_length=50, blank=True, null=True)

    prot_100 = models.FloatField(help_text="Proteínas por 100 g")
    carb_100 = models.FloatField(help_text="Carbohidratos por 100 g")
    grasa_100 = models.FloatField(help_text="Grasas por 100 g")
    alcohol_100 = models.FloatField(
        default=0,
        help_text="Alcohol puro por 100 g o 100 ml"
    )

    prioritario = models.BooleanField(default=False)

    def __str__(self):
        return self.nombre

    @property
    def kcal_100(self):
        """Calorías totales por 100 g."""
        return (
            self.prot_100 * 4 +
            self.carb_100 * 4 +
            self.grasa_100 * 9 +
            self.alcohol_100 * 7
        )

    @property
    def kcal_vacias_100(self):
        """Calorías vacías (solo del alcohol) por 100 g."""
        return self.alcohol_100 * 7


class RegistroConsumo(models.Model):
    perfil = models.ForeignKey(Perfil, on_delete=models.CASCADE)
    alimento = models.ForeignKey(Alimento, on_delete=models.CASCADE)
    gramos = models.FloatField()
    fecha = models.DateField(default=timezone.now)

    def __str__(self):
        return f"{self.perfil.nombre} - {self.alimento.nombre} ({self.gramos} g)"

    @property
    def factor(self):
        # regla de 3 simple: cuántas veces “100 g” hay en lo que comió
        return self.gramos / 100.0

    # 🔹 Estos son los macros calculados según los gramos
    @property
    def prot(self):
        return self.alimento.prot_100 * self.factor

    @property
    def carb(self):
        return self.alimento.carb_100 * self.factor

    @property
    def grasa(self):
        return self.alimento.grasa_100 * self.factor

    @property
    def alcohol(self):
        return self.alimento.alcohol_100 * self.factor

    # 🔹 Calorías totales y calorías vacías
    @property
    def kcal(self):
        return self.alimento.kcal_100 * self.factor

    @property
    def kcal_vacias(self):
        return self.alimento.kcal_vacias_100 * self.factor
