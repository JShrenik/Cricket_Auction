from django.db import models

class Player(models.Model):
    ROLE_CHOICES = (
        ('Batsman', 'Batsman'),
        ('Bowler', 'Bowler'),
        ('Allrounder', 'Allrounder'),
        ('Wicketkeeper', 'Wicketkeeper'),
    )

    name = models.CharField(max_length=100)
    age = models.IntegerField()
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    base_price = models.IntegerField()

    is_sold = models.BooleanField(default=False)
    in_unsold_auction = models.BooleanField(default=False)

    def __str__(self):
        return self.name


class Team(models.Model):
    name = models.CharField(max_length=100)
    total_purse = models.IntegerField()
    remaining_purse = models.IntegerField()
    max_players = models.IntegerField(default=15)

    def __str__(self):
        return self.name


class Purchase(models.Model):
    player = models.ForeignKey(Player, on_delete=models.CASCADE)
    team = models.ForeignKey(Team, on_delete=models.CASCADE)
    buy_price = models.IntegerField()

    def __str__(self):
        return f"{self.player.name} → {self.team.name}"
