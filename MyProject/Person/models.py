from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MaxLengthValidator,MinLengthValidator
from django.core.exceptions import ValidationError
# Create your models here.
def Verif_cin(value):
    if len(str(value))!=8:
        # return "Your cin ...."
        raise ValidationError("Your cin munst have 8 integer!")
    return value
def Verif_email(value):
    if (str(value).endswith("@esprit.tn")==False):
        raise ValidationError("Your email {m} must ends with @esprit.tn !",
                              params={'m':value})
    return value
class Person(AbstractUser):
    # cin=models.IntegerField(primary_key=True,validators=[MaxLengthValidator(8),MinLengthValidator(8)])
    cin=models.IntegerField(primary_key=True,validators=[Verif_cin])
    email=models.EmailField(unique=True,validators=[Verif_email])
    def __str__(self):
        return f"L'email de la pesronne est : {self.email}"
    class Meta:
        # verbose_name="Personne"
        verbose_name_plural="Personne"