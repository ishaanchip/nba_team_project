from django import forms
from .models import NBATeam, NBAPlayer



class NBATeamForm(forms.ModelForm):
    class Meta:
        model = NBATeam
        fields = "__all__"

class NBAPlayerForm(forms.ModelForm):
    class Meta:
        model = NBAPlayer
        fields = "__all__"