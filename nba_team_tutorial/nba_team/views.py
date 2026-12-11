from django.shortcuts import render

# Create your views here.
def home(request):
    context = {
        "leader":"Adam Silver",
        "nba_szn":"2030"
    }
    return render(request, "nba_team/home.html", context)