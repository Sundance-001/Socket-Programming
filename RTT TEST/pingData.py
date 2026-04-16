import matplotlib.pyplot as plt

# Import the network function we built in the other file
from pingclient import run_ping_test

def analyze_and_plot():
    total_packets = 100
    
    # 1. TRIGGER THE CLIENT
    # This runs the ping loop and catches the returned data arrays
    print("--- INITIALIZING PING CLIENT ---")
    rtt_values, jitter_values = run_ping_test(ping_count=total_packets)

    # 2. CALCULATE TERMINAL STATISTICS
    print("\n--- FINAL PING STATISTICS ---")
    packets_received = len(rtt_values)
    packet_loss = ((total_packets - packets_received) / total_packets) * 100

    print(f"{total_packets} packets transmitted, {packets_received} received, {packet_loss:.0f}% packet loss")

    if packets_received > 0:
        avg_rtt = sum(rtt_values) / len(rtt_values)
        print(f"Average RTT: {avg_rtt * 1000:.2f}ms")
    else:
        print("Average RTT: N/A (100% Packet Loss)")
        print("\nAborting graph generation due to 100% packet loss.")
        return # Exit the program early since there is no data to graph

    if len(jitter_values) > 0:
        avg_jitter = sum(jitter_values) / len(jitter_values)
        print(f"Average Jitter: {avg_jitter * 1000:.2f}ms")
    else:
        print("Average Jitter: N/A (Not enough packets received)")


    # 3. GENERATE MATPLOTLIB DASHBOARD
    print("\nGenerating network performance graphs...")
    
    # Convert seconds to milliseconds
    rtt_ms = [val * 1000 for val in rtt_values]
    jitter_ms = [val * 1000 for val in jitter_values]
    
    packet_sequence = range(1, len(rtt_ms) + 1)

    plt.figure(figsize=(10, 6))

    # --- TOP GRAPH: RTT ---
    plt.subplot(2, 1, 1)
    plt.plot(packet_sequence, rtt_ms, marker='o', color='blue', label='RTT')
    plt.axhline(y=avg_rtt * 1000, color='red', linestyle='--', linewidth=2, label=f'Mean RTT: {avg_rtt * 1000:.2f}ms')
    plt.title('Network Performance Analytics')
    plt.ylabel('Latency (ms)')
    plt.grid(True, linestyle=':', alpha=0.7)
    plt.legend()

    # --- BOTTOM GRAPH: JITTER ---
    plt.subplot(2, 1, 2)
    plt.plot(packet_sequence, jitter_ms, marker='x', color='green', label='Jitter')
    plt.axhline(y=avg_jitter * 1000, color='orange', linestyle='--', linewidth=2, label=f'Mean Jitter: {avg_jitter * 1000:.2f}ms')
    plt.xlabel('Successful Packet Count')
    plt.ylabel('Jitter (ms)')
    plt.grid(True, linestyle=':', alpha=0.7)
    plt.legend()

    plt.tight_layout()
    plt.show()

# Run the orchestrator
if __name__ == '__main__':
    analyze_and_plot()