from django.shortcuts import render
from .models import NBATeam
from .forms import NBATeamForm
from django.views.generic import ListView
from django.views.generic.edit import CreateView, DeleteView, UpdateView

# Create your views here.
def home(request):
    context = {
        "leader":"Adam Silver",
        "nba_szn":"2030"
    }
    return render(request, "nba_team/home.html", context)


class NBATeamView(ListView):
    model = NBATeam
    template_name = "nba_team/team_list.html"


class NBATeamCreateView(CreateView):
    model = NBATeam
    template_name = "nba_team/team_create_form.html"
    form_class = NBATeamForm

class NBATeamUpdateView(UpdateView):
    model = NBATeam
    template_name = "nba_team/team_update_form.html"
    form_class = NBATeamForm
    success_url = "/nba"