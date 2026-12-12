from django.db import models

# Create your models here.


class NBATeam(models.Model):
    conference = models.CharField()
    division = models.CharField()
    city = models.CharField()
    name = models.CharField()
    abbrev = models.CharField()
    def get_absolute_url(self):
        return "/nba"

class NBAPlayer(models.Model):
    name = models.CharField()
    nba_team = models.ForeignKey(NBATeam, on_delete=models.CASCADE)