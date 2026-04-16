import random 
from socket import *

serverPort = 12000
serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind(('', serverPort))
print('Ping server runing. \n Simulating a 30% packet loss')
while True:
    message, clientAddress = serverSocket.recvfrom(2048)
    rand = random.randint(0, 100)
    if rand < 30:
        print('packet lost...')
        continue
    serverSocket.sendto(message, clientAddress)
