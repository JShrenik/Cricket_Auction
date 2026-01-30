from django.apps import AppConfig

class AuctionConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'auction'

    def ready(self):
        from django.db.utils import OperationalError
        try:
            from .models import Player, Purchase, Team

            Player.objects.update(
                is_sold=False,
                in_unsold_auction=False
            )

            Purchase.objects.all().delete()

            for team in Team.objects.all():
                team.remaining_purse = team.total_purse
                team.save()

        except OperationalError:
            pass
