from scapy.all import sniff, IP


def packet_callback(packet):
    print("\n==============================")

    if packet.haslayer(IP):
        ip_layer = packet[IP]

        print("Source IP      :", ip_layer.src)
        print("Destination IP :", ip_layer.dst)

        if ip_layer.proto == 6:
            protocol = "TCP"
        elif ip_layer.proto == 17:
            protocol = "UDP"
        elif ip_layer.proto == 1:
            protocol = "ICMP"
        else:
            protocol = "Other"

        print("Protocol       :", protocol)

        print("Packet Data    :", bytes(packet)[:50])

    else:
        print("Non-IP Packet Captured")


print("Starting Packet Capture...")
print("Capturing 10 packets...")

sniff(prn=packet_callback, count=10)

print("\nPacket capture completed.")