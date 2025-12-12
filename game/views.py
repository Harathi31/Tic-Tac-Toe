from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from .models import Game
from django.views.decorators.csrf import csrf_exempt
import json

def index(request):
    # Show recent games + Start Game button
    recent = Game.objects.order_by('-updated_at')[:6]
    return render(request, 'game/index.html', {'recent': recent})

def game_view(request, game_id):
    game = get_object_or_404(Game, pk=game_id)
    board = list(game.board)
    return render(request, 'game/board.html', {'game': game, 'board': board})

def api_create_game(request):
    game = Game.objects.create()
    return JsonResponse({
        'game_id': game.id,
        'board': list(game.board)
    })

@csrf_exempt
def api_make_move(request):
    data = json.loads(request.body)
    game = Game.objects.get(pk=data['game_id'])
    index = int(data['index'])
    player = data['player']

    ok, msg = game.make_move(index, player)

    return JsonResponse({
        'success': ok,
        'message': msg,
        'board': list(game.board),
        'winner': game.winner,
        'current_turn': game.current_turn
    })
