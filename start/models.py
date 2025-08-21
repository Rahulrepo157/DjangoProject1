from django.db import models

# Create your models here.
# materials/models.py
from django.db import models


class Material(models.Model):
    # Core Identity
    name = models.CharField(max_length=100, unique=True)  # e.g., "AISI 1045 Steel"
    designation = models.CharField(max_length=50, blank=True)  # e.g., "AISI 1045"
    composition = models.JSONField(default=dict)  # e.g., {"Fe": "Balance", "C": 0.45, "Mn": 0.75}

    # Mechanical Properties
    yield_strength = models.FloatField(help_text="in MPa")
    uts = models.FloatField(help_text="Ultimate Tensile Strength in MPa")
    elongation = models.FloatField(help_text="Ductility as % Elongation")
    hardness_hb = models.IntegerField(help_text="Hardness in Brinell")

    # Durability
    fatigue_limit = models.FloatField(null=True, blank=True, help_text="in MPa")

    # Data for Plots (store as JSON strings or text)
    stress_strain_data = models.JSONField(default=dict, help_text='{"strain": [...], "stress": [...]}')
    sn_curve_data = models.JSONField(default=dict, help_text='{"cycles": [...], "stress": [...]}')

    def __str__(self):
        return self.name
