from django.shortcuts import render

def inicio(requerest):
    return render(requerest, 'inicio.html')

def projetos(requerest):
    return render(requerest, 'projetos.html')
