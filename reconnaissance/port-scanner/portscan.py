#!/usr/bin/python3

import socket,sys

if sys.argv[1] == "-help":
   print(f"Abra o terminal no modo Admin e  digite : chmod +x {sys.argv[0]}")
   print(f"Estando no terminal no modo Admin digite: python3 {sys.argv[0]} 192.0.0.1")
   exit()

if sys.argv[1] != "-help":	
  
  ip = sys.argv[1]

  for porta in range(1,65535):
   s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   if s.connect_ex((ip, porta)) == 0:
     print (f"[+]Porta: {porta} aberta ")
     s.close()
	
