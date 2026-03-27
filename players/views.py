from django.shortcuts import render, get_object_or_404, redirect
from .models import VolleyPlayer
from .forms import VolleyPlayerForm


def player_list(request):
    players = VolleyPlayer.objects.all().order_by('name')
    return render(request, 'players/player_list.html', {'players': players})


def player_detail(request, pk):
    player = get_object_or_404(VolleyPlayer, pk=pk)
    return render(request, 'players/player_detail.html', {'player': player})


def player_add(request):
    if request.method == 'POST':
        form = VolleyPlayerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('player_list')
    else:
        form = VolleyPlayerForm()
    return render(request, 'players/player_form.html', {'form': form, 'action': 'Add'})


def player_edit(request, pk):
    player = get_object_or_404(VolleyPlayer, pk=pk)
    if request.method == 'POST':
        form = VolleyPlayerForm(request.POST, instance=player)
        if form.is_valid():
            form.save()
            return redirect('player_list')
    else:
        form = VolleyPlayerForm(instance=player)
    return render(request, 'players/player_form.html', {'form': form, 'action': 'Edit'})


def player_delete(request, pk):
    player = get_object_or_404(VolleyPlayer, pk=pk)
    if request.method == 'POST':
        player.delete()
        return redirect('player_list')
    return render(request, 'players/player_confirm_delete.html', {'player': player})
