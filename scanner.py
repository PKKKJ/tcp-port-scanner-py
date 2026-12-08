#!/usr/bin/env python3
import socket

host = input('Digite o IP que deseja testar: ')


def testar_porta(porta):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    resultado = s.connect_ex((host, porta))
    s.close()
    if resultado == 0:
        print(f'porta {porta}: aberta')
    else:
        print(f'porta {porta}: fechada')


def testar_portas():
    estilo = int(input('Como deseja varrer? 1) X até Y  2) X,Y,Z: '))
    if estilo == 1:
        inicio = int(input('Digite o X: '))
        fim = int(input('Digite o Y: '))
        for porta in range(inicio, fim + 1):
            testar_porta(porta)
    elif estilo == 2:
        lista = input('Digite as portas separadas por vírgula: ')
        for item in lista.split(','):
            testar_porta(int(item))


testar_portas()
