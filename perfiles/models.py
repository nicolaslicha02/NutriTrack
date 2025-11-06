from django.db import models

class Perfil(models.Model):
    SEXO_CHOICES = [
        ('M', 'Masculino'),
        ('F', 'Femenino'),
    ]

    ACTIVIDAD_CHOICES = [
        ('sedentario', 'Sedentario'),
        ('ligero', 'Actividad ligera'),
        ('moderado', 'Actividad moderada'),
        ('intenso', 'Actividad intensa'),
    ]

    OBJETIVO_CHOICES = [
        ('mantener', 'Mantener peso'),
        ('bajar', 'Bajar peso'),
        ('subir', 'Subir peso'),
    ]

    nombre = models.CharField(max_length=100)
    edad = models.IntegerField()
    peso = models.FloatField(help_text="kg")
    altura_cm = models.FloatField(help_text="cm")
    sexo = models.CharField(max_length=1, choices=SEXO_CHOICES)
    actividad = models.CharField(max_length=20, choices=ACTIVIDAD_CHOICES)
    objetivo = models.CharField(max_length=20, choices=OBJETIVO_CHOICES)

    def __str__(self):
        return self.nombre

    # ---------- IMC ----------
    @property
    def imc(self):
        altura_m = self.altura_cm / 100
        if altura_m <= 0:
            return 0
        return self.peso / (altura_m ** 2)

    @property
    def imc_categoria(self):
        """
        Clasificación:
        < 18.5   -> Bajo peso
        18.5-24.9 -> Normopeso
        25-29.9  -> Sobrepeso
        >= 30    -> Obesidad
        """
        valor = self.imc
        if valor == 0:
            return "Sin datos"
        if valor < 18.5:
            return "Bajo peso"
        elif valor < 25:
            return "Normopeso"
        elif valor < 30:
            return "Sobrepeso"
        else:
            return "Obesidad"

    @property
    def imc_badge_class(self):
        """Clase de Bootstrap para colorear el IMC."""
        valor = self.imc
        if valor < 18.5:
            return "bg-info"      # celeste
        elif valor < 25:
            return "bg-success"   # verde
        elif valor < 30:
            return "bg-warning"   # amarillo
        else:
            return "bg-danger"    # rojo

    # ---------- TMB / TDEE / calorías objetivo ----------
    @property
    def tmb(self):
        # Mifflin-St Jeor
        if self.sexo == 'M':
            return 10 * self.peso + 6.25 * self.altura_cm - 5 * self.edad + 5
        else:
            return 10 * self.peso + 6.25 * self.altura_cm - 5 * self.edad - 161

    @property
    def tdee(self):
        # factor según actividad
        factores = {
            'sedentario': 1.2,
            'ligero': 1.375,
            'moderado': 1.55,
            'intenso': 1.725,
        }
        return self.tmb * factores.get(self.actividad, 1.2)

    @property
    def calorias_objetivo(self):
        if self.objetivo == 'mantener':
            return self.tdee
        elif self.objetivo == 'bajar':
            return self.tdee - 500
        elif self.objetivo == 'subir':
            return self.tdee + 300
        return self.tdee
