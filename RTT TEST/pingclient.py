import time
from socket import *
def run_ping_test(target_ip='127.0.0.1', target_port=12000, ping_count=100):

    clientSocket = socket(AF_INET, SOCK_DGRAM)
    clientSocket.settimeout(1.0)

    previous_rtt = None
    rtt_values = []
    jitter_values = []
    print('Starting Network performance test ... \n')
    for sequence_number in range(1, ping_count + 1):
        start_time = time.time()
        message = f'Ping {sequence_number} {start_time}'

        try:
            clientSocket.sendto(message.encode(), (target_ip, target_port))
            modifiedMessage, serverAddress = clientSocket.recvfrom(2048)
            end_time = time.time()
            rtt = end_time - start_time
            rtt_values.append (rtt)
            if previous_rtt is not None:
                jitter = abs(rtt - previous_rtt)
                jitter_values.append(jitter)
            else:
                jitter = 0.0
                jitter_values.append(jitter)
            previous_rtt = rtt

            print(f"Reply from {target_ip}: seq = {sequence_number} time = {rtt * 1000}ms jitter = {jitter * 1000}ms")

        except timeout:
            print(f"Request timed out for seq = {sequence_number}")
            previous_rtt = None
        except ConnectionResetError:
            
            print(f"Destination unreachable for seq={sequence_number} (Server is offline)")
            previous_rtt = None
        
    clientSocket.close()
    return rtt_values, jitter_values
if __name__ == '__main__':
    run_ping_test(ping_count=10)

 

