from django.shortcuts import render

def lista(request):
    return render(request, 'filmes/lista.html')

def detalhe(request):
    return render(request, 'filmes/detalhe.html')