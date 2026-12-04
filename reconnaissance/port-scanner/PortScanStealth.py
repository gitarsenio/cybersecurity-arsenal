from scapy.all import *
import sys

src_port = RandShort()

if(sys.argv[1] == "-help"):
	print(f"\nInstale o python3\n")
	print(f"\nDigite {sys.argv[0]} -dependency para instalar o scapy")
	print(f"\nDigite {sys.argv[0]} ip_destino")
	exit()



elif(sys.argv[1] == "-dependency"):
	guia = """
	================================================================================
					GUIA DE INSTALAÇÃO E USO DO SCAPY (PYTHON)
	================================================================================

	[1] LINUX (Debian, Ubuntu, Kali, Mint, Fedora, Arch)
		• Dependência extra : Nenhuma (usa sockets nativos do kernel)
		• Instalação        : sudo apt update && sudo apt install python3-scapy
							(Fedora: sudo dnf install python3-scapy)
							(Arch:   sudo pacman -S python-scapy)
		• Como executar     : sudo python3 seu_script.py   |   sudo scapy

	--------------------------------------------------------------------------------

	[2] WINDOWS
		• Dependência extra : Driver Npcap -> https://npcap.com
							* Marque "Install Npcap in WinPcap API-compatible Mode"
		• Instalação        : pip install scapy
		• Como executar     : Abra o Terminal ou o editor como ADMINISTRADOR

	--------------------------------------------------------------------------------

	[3] macOS
		• Dependência extra : libpcap (já vem nativa no sistema)
		• Instalação        : pip3 install scapy   |   brew install scapy
		• Como executar     : sudo python3 seu_script.py   |   sudo scapy

	--------------------------------------------------------------------------------

	[4] CÓDIGO DE TESTE RÁPIDO (Salve como teste_scapy.py)

		from scapy.all import IP, ICMP, sr1

		pacote = IP(dst="8.8.8.8") / ICMP()
		resposta = sr1(pacote, timeout=2, verbose=0)

		if resposta:
			print(f"Sucesso! Resposta recebida de {resposta.src}")
		else:
			print("Sem resposta. Verifique a rede ou permissões de admin.")

	================================================================================
	"""

	print(guia)	
	exit()
ip_v = sys.argv[1]

#port_v = int(sys.argv[2])

for port_v in range(1,65530):
	def tcp_stealth_scan(dst_ip, dst_port):
		stealth_scan_resp = sr1(IP(dst=dst_ip)/TCP(sport=src_port,dport=dst_port,flags='S'),timeout=10)
		if(stealth_scan_resp is None):
			print(f"[#] Port {dst_port}is filtered !")
		elif(stealth_scan_resp.haslayer(TCP)):
			if(stealth_scan_resp.getlayer(TCP).flags == 0*12):
				send_rst = sr(IP(dst=dst_ip)/TCP(sport=src_port,dport=dst_port,flags='R'),timeout=10)
				print(f"[+] Port {dst_port} is open!!")
			elif(stealth_scan_resp.getlayer(TCP).flags == 0*14):
				print(f"[-] Port {dst_port} is closed!!")
			elif(stealth_scan_resp.haslayer(ICMP)):
				if(int(stealth_scan_resp.getlayer(ICMP).type) == 3 and int(stealth_scan_resp.getlayer(ICMP).code) in [1,2,3,9,10,13]):
					print(f"[#] Port {dst_port} is filtered!!")

	tcp_stealth_scan(ip_v,port_v)
	




