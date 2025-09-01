from scapy.all import sniff, IP

protocol_names = {
    6: "TCP",
    17: "UDP",
    1: "ICMP"
}


def packet_callback(packet):
    if IP in packet:
        src = packet[IP].src
        dst = packet[IP].dst
        proto_num = packet[IP].proto
        proto_name = protocol_names.get(proto_num, "other")

        print(
            f"source: {src:<20} --> destination: {dst:<20} --> | protocol: {proto_name:<5} ({proto_num})")


# interface
sniff(iface="Wi-Fi", prn=packet_callback, count=100)


#  done
