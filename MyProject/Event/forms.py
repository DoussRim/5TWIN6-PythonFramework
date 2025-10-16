from django.forms import ModelForm,DateInput,Textarea,TextInput
from .models import Event
from django import forms
class DateInput(forms.DateInput):
    input_type='date'
class EventForm(ModelForm):
    class Meta:
        model=Event
        fields="__all__"
        exclude=['state']
        widgets={'evt_date':DateInput(),
                 'title':TextInput(attrs={'class':'form-control'}),
                 'description':Textarea(
                     attrs={'col':10,'row':10,'class':'form-control'}
                 )}
        