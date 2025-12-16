from django.contrib import messages
from django.contrib.auth import logout, authenticate, login
from django.contrib.auth.models import User
from django.db.models.fields import json
from django.shortcuts import render, redirect, get_object_or_404

from observatoire.forms import UserForm, ObservateurForm
from .models import Observateur, Region, Prefecture, Commune


def add_observateur(request):
    if request.method == 'POST':
        form = ObservateurForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ObservateurForm()
    return render(request, 'observatoire/add_personnel.html', {'form': form})


def update_observateur(request, pk):
    person = Observateur.objects.get(id=pk)
    form = ObservateurForm(instance=person)
    if request.method == 'POST':
        form = ObservateurForm(request.POST, instance=person)
        if form.is_valid():
            form.save()
            return redirect('home')
    context = {'form': form}
    return render(request, 'observatoire/update_personnel.html', context)


def delete_observateur(request, pk):
    person = Observateur.objects.get(id=pk)
    if request.method == 'POST':
        person.delete()
        return redirect('home')
    context = {'person': person}
    return render(request, 'observatoire/delete_personnel.html', context)


# --------------  Personnel ------------------------
def search(request):
    query = request.GET.get('query')
    if not query:
        persons = Observateur.objects.all()
    else:
        persons = Observateur.objects.filter(telephone__icontains=query)
        if not persons.exists():
            persons = Observateur.objects.filter(telephone__icontains=query)
    title = "Résultats pour la requête %s" % query
    context = {'persons': persons, 'title': title}
    return render(request, 'observatoire/search.html', context)


def list_observateur(request):
    persons = Observateur.objects.all().order_by('nom')
    total_person = persons.count()
    hommes = Observateur.objects.filter(sexe='Homme')
    total_homme = hommes.count()
    femmes = Observateur.objects.filter(sexe='Femme')
    total_femme = femmes.count()
    context = {
        'persons': persons, 'total_person': total_person,
        'total_homme': total_homme, 'total_femme': total_femme
        }
    return render(request, 'person/list_personnel.html', context)


def detail_observateur(request, pk):
    person = get_object_or_404(Observateur, id=pk)
    conge = person.conge_set.all()
    total_conge = conge.count()
    autorisation = person.autorisation_set.all()
    total_autorisation = autorisation.count()
    mobilite = person.mobilite_set.all()
    total_mobilite = mobilite.count()
    context = {
        'person': person, 'picture': person.picture,
        'conge': conge, 'autorisation': autorisation, 'mobilite': mobilite,
        'total_conge': total_conge, 'total_autorisation': total_autorisation, 'total_mobilite': total_mobilite,
        }
    return render(request, 'person/detail_personnel.html', context)


def import_data(request):
    if request.method == 'POST' and request.FILES['json_file']:
        json_file = request.FILES['json_file']
        data = json.load(json_file)
        for item in data:
            person = Observateur(
                id=item['id'],
                telephone=item['telephone'],
                nom=item['nom'],
                prenom=item['prenom'],
                region=item['region'],
                prefecture=item['prefecture'],
                commune=item['commune'],
                photo_filename=item['photo_filename'],
                )
            person.save()
            #person.commit()
        return render(request, 'success.html')
    return render(request, 'format.html')
