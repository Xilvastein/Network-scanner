import socket

print("=== NETWORK SCANNER ===")

host = input("Digite o IP: ")

portas = [21, 22, 23, 25, 53, 80, 110, 135, 139, 143, 443, 445, 3389]

print(f"\nEscaneando {host}...\n")

for porta in portas:

    scanner = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    scanner.settimeout(1)

    resultado = scanner.connect_ex(
        (host, porta)
    )

    if resultado == 0:
        print(f"[ABERTA] Porta {porta}")

    scanner.close()

print("\nEscaneamento finalizado.")