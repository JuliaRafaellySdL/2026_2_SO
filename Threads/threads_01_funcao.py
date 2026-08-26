import threading
import time

def minha_funcao():
    print("Thread iniciada!")
    time.sleep(2) #pausar execução do programa por 2 segundos
    print("Thread finalizada!")

#Criar a thread
thread=threading.Thread(target=minha_funcao)

#Iniciar a thread
thread.start()

#Aguardar a thred terminar
thread.join()

print("Programa principal finalizado!")
