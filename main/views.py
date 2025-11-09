from django.shortcuts import render
import requests


url = 'https://swapi.dev/api/people/'
response = requests.get(url).json()['results'][0:10]

characters = []

char_count = 0
for i, char in enumerate(response):
    characters.append({
        'id': i,
        'name': char['name'],
        'mass': char['mass'],
        'hair_color': char['hair_color'],
        'skin_color': char['skin_color'],
        'gender': char['gender'],
    })


def index(request):
    return render(request, 'main/index.html', {'characters': characters})


def details(request, char_id):
    char = characters[char_id]
    return render(request, 'main/details.html', {'char': char})
