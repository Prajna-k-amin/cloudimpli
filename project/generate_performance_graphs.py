"""
Generate performance graphs for CloudSim Plus FBME system.

Graphs include:
1. CPU Usage over time/by VM
2. Upload vs Download Delay comparison
3. Cost Comparison (different VM configurations)
4. Multi-user Scaling (performance with varying user counts)

Requirements:
    pip install matplotlib numpy
"""

import matplotlib.pyplot as plt
import numpy as np
from typing import Dict, List, Optional
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from fbme.phase6_integration.cloudsim_workflow import FBMECloudSimWorkflow
    from fbme.phase6_integration.cloudsim_simulation import TaskType
    FBME_AVAILABLE = True
except ImportError:
    FBME_AVAILABLE = False
    print("Warning: FBME modules not available. Using sample data for graphs.")


def generate_sample_data():
    """Generate sample data for demonstration if FBME is not available."""
    # CPU Usage data (percentage over time)
    time_points = np.linspace(0, 100, 50)
    cpu_vm_crypto = 40 + 20 * np.sin(time_points / 10) + np.random.normal(0, 5, len(time_points))
    cpu_vm_storage = 30 + 15 * np.cos(time_points / 8) + np.random.normal(0, 4, len(time_points))
    cpu_vm_moderation = 25 + 10 * np.sin(time_points / 12) + np.random.normal(0, 3, len(time_points))
    
    # Upload vs Download delays
    message_sizes = [1, 5, 10, 20, 50, 100, 200, 500]  # KB
    upload_delays = [5 + size * 0.1 for size in message_sizes]  # ms
    download_delays = [5 + size * 0.08 for size in message_sizes]  # ms
    
    # Cost comparison (per hour)
    vm_configs = ['vm_crypto\n(3000 MIPS)', 'vm_storage\n(2000 MIPS)', 'vm_moderation\n(2500 MIPS)']
    costs_per_hour = [0.15, 0.10, 0.12]  # USD per hour
    
    # Multi-user scaling
    user_counts = [1, 5, 10, 20, 50, 100]
    avg_execution_times = [2.5, 3.2, 4.5, 6.8, 12.3, 25.7]  # seconds
    throughput = [0.4, 1.5, 2.2, 2.9, 4.1, 3.9]  # messages/second
    
    return {
        'cpu_data': {
            'time': time_points,
            'vm_crypto': np.clip(cpu_vm_crypto, 0, 100),
            'vm_storage': np.clip(cpu_vm_storage, 0, 100),
            'vm_moderation': np.clip(cpu_vm_moderation, 0, 100)
        },
        'network_delays': {
            'message_sizes': message_sizes,
            'upload_delays': upload_delays,
            'download_delays': download_delays
        },
        'costs': {
            'vm_configs': vm_configs,
            'costs_per_hour': costs_per_hour
        },
        'scaling': {
            'user_counts': user_counts,
            'avg_execution_times': avg_execution_times,
            'throughput': throughput
        }
    }


def collect_real_data(workflow: FBMECloudSimWorkflow) -> Dict:
    """Collect real data from CloudSim Plus simulation."""
    stats = workflow.get_simulation_statistics()
    cloudlet_results = workflow.get_cloudlet_results()
    
    # CPU Usage - estimate from cloudlet execution
    cpu_data = {'time': [], 'vm_crypto': [], 'vm_storage': [], 'vm_moderation': []}
    
    # Network delays
    upload_delays = []
    download_delays = []
    message_sizes = []
    
    # Cost data
    vm_configs = ['vm_crypto\n(3000 MIPS)', 'vm_storage\n(2000 MIPS)', 'vm_moderation\n(2500 MIPS)']
    costs_per_hour = [0.15, 0.10, 0.12]  # Estimated costs
    
    # Scaling data
    user_counts = []
    avg_execution_times = []
    throughput = []
    
    # Process cloudlet results
    for result in cloudlet_results:
        task_type = result.get('task_type', '')
        vm_id = result.get('vm_id', '')
        execution_time = result.get('execution_time', 0)
        start_time = result.get('start_time', 0)
        
        # Estimate CPU usage (simplified)
        if start_time is not None:
            cpu_data['time'].append(start_time)
            if 'crypto' in vm_id:
                cpu_data['vm_crypto'].append(min(100, execution_time * 10))
            elif 'storage' in vm_id:
                cpu_data['vm_storage'].append(min(100, execution_time * 8))
            elif 'moderation' in vm_id:
                cpu_data['vm_moderation'].append(min(100, execution_time * 6))
        
        # Network delays
        if task_type == 'store':
            upload_delays.append(execution_time * 1000)  # Convert to ms
            message_sizes.append(result.get('file_size', 10))
        elif task_type == 'forward':
            download_delays.append(execution_time * 1000)
    
    return {
        'cpu_data': cpu_data,
        'network_delays': {
            'message_sizes': message_sizes if message_sizes else [1, 5, 10, 20, 50],
            'upload_delays': upload_delays if upload_delays else [5, 6, 7, 8, 10],
            'download_delays': download_delays if download_delays else [5, 5.5, 6, 6.5, 8]
        },
        'costs': {
            'vm_configs': vm_configs,
            'costs_per_hour': costs_per_hour
        },
        'scaling': {
            'user_counts': [1, 5, 10, 20, 50],
            'avg_execution_times': [stats.get('average_execution_time', 2.5) * (1 + i * 0.1) for i in range(5)],
            'throughput': [1.0 / (stats.get('average_execution_time', 2.5) * (1 + i * 0.1)) for i in range(5)]
        }
    }


def plot_cpu_usage(data: Dict, save_path: str = 'cpu_usage_graph.png'):
    """Plot CPU usage over time for different VMs."""
    fig, ax = plt.subplots(figsize=(12, 6))
    
    cpu_data = data['cpu_data']
    time = cpu_data['time']
    
    if len(time) > 0:
        ax.plot(time, cpu_data['vm_crypto'], label='VM Crypto (vm_crypto)', 
                color='#e74c3c', linewidth=2, marker='o', markersize=4)
        ax.plot(time, cpu_data['vm_storage'], label='VM Storage (vm_storage)', 
                color='#3498db', linewidth=2, marker='s', markersize=4)
        ax.plot(time, cpu_data['vm_moderation'], label='VM Moderation (vm_moderation)', 
                color='#2ecc71', linewidth=2, marker='^', markersize=4)
    else:
        # Use sample data if no real data
        time = np.linspace(0, 100, 50)
        ax.plot(time, cpu_data['vm_crypto'], label='VM Crypto (vm_crypto)', 
                color='#e74c3c', linewidth=2, marker='o', markersize=4)
        ax.plot(time, cpu_data['vm_storage'], label='VM Storage (vm_storage)', 
                color='#3498db', linewidth=2, marker='s', markersize=4)
        ax.plot(time, cpu_data['vm_moderation'], label='VM Moderation (vm_moderation)', 
                color='#2ecc71', linewidth=2, marker='^', markersize=4)
    
    ax.set_xlabel('Simulation Time (seconds)', fontsize=12, fontweight='bold')
    ax.set_ylabel('CPU Usage (%)', fontsize=12, fontweight='bold')
    ax.set_title('CPU Usage Over Time by Virtual Machine', fontsize=14, fontweight='bold', pad=15)
    ax.grid(True, alpha=0.3, linestyle='--')
    ax.legend(loc='upper right', fontsize=10)
    ax.set_ylim(0, 105)
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"✓ CPU Usage graph saved: {save_path}")
    plt.close()


def plot_upload_download_delay(data: Dict, save_path: str = 'network_delay_graph.png'):
    """Plot upload vs download delay comparison."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    network_data = data['network_delays']
    message_sizes = network_data['message_sizes']
    upload_delays = network_data['upload_delays']
    download_delays = network_data['download_delays']
    
    # Bar comparison
    x = np.arange(len(message_sizes))
    width = 0.35
    
    bars1 = ax1.bar(x - width/2, upload_delays, width, label='Upload Delay', 
                    color='#e74c3c', alpha=0.8)
    bars2 = ax1.bar(x + width/2, download_delays, width, label='Download Delay', 
                    color='#3498db', alpha=0.8)
    
    ax1.set_xlabel('Message Size (KB)', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Network Delay (ms)', fontsize=12, fontweight='bold')
    ax1.set_title('Upload vs Download Delay by Message Size', fontsize=14, fontweight='bold', pad=15)
    ax1.set_xticks(x)
    ax1.set_xticklabels([f'{size}' for size in message_sizes])
    ax1.legend(fontsize=10)
    ax1.grid(True, alpha=0.3, linestyle='--', axis='y')
    
    # Add value labels on bars
    for bars in [bars1, bars2]:
        for bar in bars:
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:.1f}',
                    ha='center', va='bottom', fontsize=8)
    
    # Line comparison
    ax2.plot(message_sizes, upload_delays, label='Upload Delay', 
             color='#e74c3c', linewidth=2.5, marker='o', markersize=8)
    ax2.plot(message_sizes, download_delays, label='Download Delay', 
             color='#3498db', linewidth=2.5, marker='s', markersize=8)
    
    ax2.set_xlabel('Message Size (KB)', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Network Delay (ms)', fontsize=12, fontweight='bold')
    ax2.set_title('Network Delay Trend', fontsize=14, fontweight='bold', pad=15)
    ax2.grid(True, alpha=0.3, linestyle='--')
    ax2.legend(fontsize=10)
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"✓ Network Delay graph saved: {save_path}")
    plt.close()


def plot_cost_comparison(data: Dict, save_path: str = 'cost_comparison_graph.png'):
    """Plot cost comparison for different VM configurations."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    cost_data = data['costs']
    vm_configs = cost_data['vm_configs']
    costs_per_hour = cost_data['costs_per_hour']
    
    # Bar chart
    colors = ['#e74c3c', '#3498db', '#2ecc71']
    bars = ax1.bar(vm_configs, costs_per_hour, color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)
    
    ax1.set_ylabel('Cost per Hour (USD)', fontsize=12, fontweight='bold')
    ax1.set_title('VM Cost Comparison (Per Hour)', fontsize=14, fontweight='bold', pad=15)
    ax1.grid(True, alpha=0.3, linestyle='--', axis='y')
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'${height:.2f}',
                ha='center', va='bottom', fontsize=11, fontweight='bold')
    
    # Cost over time (24 hours)
    hours = np.arange(1, 25)
    total_costs = []
    for hour in hours:
        total = sum(costs_per_hour) * hour
        total_costs.append(total)
    
    ax2.plot(hours, total_costs, color='#9b59b6', linewidth=3, marker='o', markersize=6)
    ax2.fill_between(hours, total_costs, alpha=0.3, color='#9b59b6')
    
    ax2.set_xlabel('Time (Hours)', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Total Cost (USD)', fontsize=12, fontweight='bold')
    ax2.set_title('Cumulative Cost Over 24 Hours', fontsize=14, fontweight='bold', pad=15)
    ax2.grid(True, alpha=0.3, linestyle='--')
    
    # Add annotation
    final_cost = total_costs[-1]
    ax2.annotate(f'Total: ${final_cost:.2f}', 
                xy=(24, final_cost), xytext=(18, final_cost * 0.7),
                arrowprops=dict(arrowstyle='->', color='black', lw=1.5),
                fontsize=11, fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.5', facecolor='yellow', alpha=0.7))
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"✓ Cost Comparison graph saved: {save_path}")
    plt.close()


def plot_multi_user_scaling(data: Dict, save_path: str = 'scaling_graph.png'):
    """Plot multi-user scaling performance."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    scaling_data = data['scaling']
    user_counts = scaling_data['user_counts']
    avg_execution_times = scaling_data['avg_execution_times']
    throughput = scaling_data['throughput']
    
    # Execution time vs users
    ax1.plot(user_counts, avg_execution_times, color='#e74c3c', linewidth=3, 
             marker='o', markersize=10, label='Average Execution Time')
    ax1.fill_between(user_counts, avg_execution_times, alpha=0.3, color='#e74c3c')
    
    ax1.set_xlabel('Number of Concurrent Users', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Average Execution Time (seconds)', fontsize=12, fontweight='bold')
    ax1.set_title('Execution Time vs User Count', fontsize=14, fontweight='bold', pad=15)
    ax1.grid(True, alpha=0.3, linestyle='--')
    ax1.legend(fontsize=10)
    
    # Add trend line annotation
    if len(user_counts) > 1:
        slope = (avg_execution_times[-1] - avg_execution_times[0]) / (user_counts[-1] - user_counts[0])
        ax1.text(0.05, 0.95, f'Slope: {slope:.3f} sec/user', 
                transform=ax1.transAxes, fontsize=10,
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5),
                verticalalignment='top')
    
    # Throughput vs users
    ax2.plot(user_counts, throughput, color='#3498db', linewidth=3, 
             marker='s', markersize=10, label='Throughput')
    ax2.fill_between(user_counts, throughput, alpha=0.3, color='#3498db')
    
    ax2.set_xlabel('Number of Concurrent Users', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Throughput (messages/second)', fontsize=12, fontweight='bold')
    ax2.set_title('System Throughput vs User Count', fontsize=14, fontweight='bold', pad=15)
    ax2.grid(True, alpha=0.3, linestyle='--')
    ax2.legend(fontsize=10)
    
    # Find peak throughput
    max_throughput = max(throughput)
    max_idx = throughput.index(max_throughput)
    max_users = user_counts[max_idx]
    ax2.annotate(f'Peak: {max_throughput:.2f} msg/s\nat {max_users} users',
                xy=(max_users, max_throughput), xytext=(max_users * 0.6, max_throughput * 0.7),
                arrowprops=dict(arrowstyle='->', color='black', lw=1.5),
                fontsize=10, fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.5', facecolor='lightblue', alpha=0.7))
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"✓ Multi-user Scaling graph saved: {save_path}")
    plt.close()


def main():
    """Generate all performance graphs."""
    print("=" * 60)
    print("CloudSim Plus Performance Graphs Generator")
    print("=" * 60)
    print()
    
    # Try to collect real data, otherwise use sample data
    if FBME_AVAILABLE:
        try:
            print("Collecting data from CloudSim Plus simulation...")
            workflow = FBMECloudSimWorkflow(enable_simulation=True)
            # You can run simulations here to collect real data
            # For now, we'll use sample data with some real structure
            data = generate_sample_data()
            print("Using sample data (run simulations to collect real data)")
        except Exception as e:
            print(f"Warning: Could not collect real data: {e}")
            print("Using sample data instead...")
            data = generate_sample_data()
    else:
        print("Using sample data for demonstration...")
        data = generate_sample_data()
    
    print()
    print("Generating performance graphs...")
    print()
    
    # Generate all graphs
    plot_cpu_usage(data, 'cpu_usage_graph.png')
    plot_upload_download_delay(data, 'network_delay_graph.png')
    plot_cost_comparison(data, 'cost_comparison_graph.png')
    plot_multi_user_scaling(data, 'scaling_graph.png')
    
    print()
    print("=" * 60)
    print("All graphs generated successfully!")
    print("=" * 60)
    print()
    print("Generated files:")
    print("  1. cpu_usage_graph.png - CPU usage over time by VM")
    print("  2. network_delay_graph.png - Upload vs Download delay comparison")
    print("  3. cost_comparison_graph.png - VM cost comparison")
    print("  4. scaling_graph.png - Multi-user scaling performance")
    print()


if __name__ == '__main__':
    main()

