from django.shortcuts import render, redirect
from .models import Player, Team, Purchase

def auction_home(request):
    teams = Team.objects.all()
    purchases = Purchase.objects.all()

    # Player counts per team
    team_player_count = {
        team.id: Purchase.objects.filter(team=team).count()
        for team in teams
    }

    # Main auction player
    main_player = Player.objects.filter(
        is_sold=False,
        in_unsold_auction=False
    ).first()

    # Unsold auction player
    unsold_player = Player.objects.filter(
        is_sold=False,
        in_unsold_auction=True
    ).first()

    player_to_show = main_player if main_player else unsold_player
    main_auction_over = main_player is None

    if request.method == "POST" and player_to_show:
        action = request.POST.get("action")

        if action == "buy":
            team_id = request.POST.get("team_id")
            bid_amount = int(request.POST.get("bid_amount"))
            team = Team.objects.get(id=team_id)

            current_count = Purchase.objects.filter(team=team).count()

            if current_count < team.max_players and team.remaining_purse >= bid_amount:
                team.remaining_purse -= bid_amount
                team.save()

                player_to_show.is_sold = True
                player_to_show.save()

                Purchase.objects.create(
                    player=player_to_show,
                    team=team,
                    buy_price=bid_amount
                )

        elif action == "unsold" and not main_auction_over:
            player_to_show.in_unsold_auction = True
            player_to_show.save()

        return redirect("auction_home")

    context = {
        "player": player_to_show,
        "teams": teams,
        "purchases": purchases,
        "unsold_players": Player.objects.filter(
            is_sold=False,
            in_unsold_auction=True
        ),
        "main_auction_over": main_auction_over,
        "team_player_count": team_player_count,
    }

    return render(request, "auction/auction_home.html", context)
