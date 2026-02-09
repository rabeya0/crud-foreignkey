from django import forms
from event.models import *
class EventModelform(forms.ModelForm):
    class Meta:
        model=EventModel
        fields='__all__'
        exclude=["created_by"]
        widgets={
            'event_date':forms.DateInput(attrs={'type':'date'})
        }