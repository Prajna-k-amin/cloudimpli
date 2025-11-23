"""
Generate visual graph of CloudSim Plus architecture.

This script creates a detailed visual representation of the CloudSim Plus
integration with the FBME system.

Requirements:
    pip install graphviz matplotlib

Or just matplotlib:
    pip install matplotlib
"""

import os
import sys

try:
    from graphviz import Digraph
    GRAPHVIZ_AVAILABLE = True
except ImportError:
    GRAPHVIZ_AVAILABLE = False
    print("Graphviz not available. Trying matplotlib...")
    try:
        import matplotlib.pyplot as plt
        import matplotlib.patches as mpatches
        from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
        MATPLOTLIB_AVAILABLE = True
    except ImportError:
        MATPLOTLIB_AVAILABLE = False
        print("Neither graphviz nor matplotlib available.")
        print("Please install: pip install graphviz matplotlib")
        sys.exit(1)


def create_graphviz_graph():
    """Create CloudSim Plus graph using graphviz."""
    dot = Digraph(comment='CloudSim Plus Architecture', format='png')
    dot.attr(rankdir='TB', size='14,18', dpi=300)
    dot.attr('node', shape='box', style='rounded,filled')
    
    # Simulation Engine
    dot.node('Sim', 'CloudSimulation\nSimulation Engine\nTime: 0.0 → max_time', 
             fillcolor='#ffe1e1', color='#cc0000')
    
    # Datacenter
    dot.node('DC', 'Datacenter: dc1', 
             fillcolor='#e1f5ff', color='#0066cc')
    
    # Hosts
    dot.node('H0', 'Host 0\n4 PEs @ 1000 MIPS\nTotal: 4000 MIPS\n8 GB RAM\n1 TB Storage\n10 Gbps', 
             fillcolor='#fff4e1', color='#cc6600')
    dot.node('H1', 'Host 1\n4 PEs @ 1000 MIPS\nTotal: 4000 MIPS\n8 GB RAM\n1 TB Storage\n10 Gbps', 
             fillcolor='#fff4e1', color='#cc6600')
    
    # Virtual Machines
    dot.node('VM1', 'VM: vm_crypto\n3000 MIPS\n4 GB RAM\n2 Gbps Bandwidth\n50 GB Storage', 
             fillcolor='#e1ffe1', color='#00cc00')
    dot.node('VM2', 'VM: vm_storage\n2000 MIPS\n2 GB RAM\n1 Gbps Bandwidth\n100 GB Storage', 
             fillcolor='#e1ffe1', color='#00cc00')
    dot.node('VM3', 'VM: vm_moderation\n2500 MIPS\n3 GB RAM\n1.5 Gbps Bandwidth\n75 GB Storage', 
             fillcolor='#e1ffe1', color='#00cc00')
    
    # Cloudlets
    dot.node('CL1', 'Cloudlet: ENCRYPT\nLength: 1500-2000 MI\nPEs: 1, RAM: 100 MB\nStatus: PENDING/RUNNING/COMPLETED', 
             fillcolor='#ffe1f5', color='#cc00cc')
    dot.node('CL2', 'Cloudlet: DECRYPT\nLength: 1200-1800 MI\nPEs: 1, RAM: 100 MB\nStatus: PENDING/RUNNING/COMPLETED', 
             fillcolor='#ffe1f5', color='#cc00cc')
    dot.node('CL3', 'Cloudlet: MODERATE\nLength: 1800-2500 MI\nPEs: 1, RAM: 100 MB\nStatus: PENDING/RUNNING/COMPLETED', 
             fillcolor='#ffe1f5', color='#cc00cc')
    dot.node('CL4', 'Cloudlet: STORE\nLength: 800-1200 MI\nPEs: 1, RAM: 100 MB\nStatus: PENDING/RUNNING/COMPLETED', 
             fillcolor='#ffe1f5', color='#cc00cc')
    dot.node('CL5', 'Cloudlet: FORWARD\nLength: 600-1000 MI\nPEs: 1, RAM: 100 MB\nStatus: PENDING/RUNNING/COMPLETED', 
             fillcolor='#ffe1f5', color='#cc00cc')
    
    # Network Links
    dot.node('NL1', 'Network Link\nsender → cloud_server\n100 Mbps, 5 ms', 
             fillcolor='#ffffe1', color='#cccc00')
    dot.node('NL2', 'Network Link\ncloud_server → moderator\n1000 Mbps, 1 ms', 
             fillcolor='#ffffe1', color='#cccc00')
    dot.node('NL3', 'Network Link\ncloud_server → receiver\n100 Mbps, 5 ms', 
             fillcolor='#ffffe1', color='#cccc00')
    
    # Relationships
    dot.edge('Sim', 'DC', label='Manages')
    dot.edge('DC', 'H0', label='Contains')
    dot.edge('DC', 'H1', label='Contains')
    dot.edge('H0', 'VM1', label='Hosts')
    dot.edge('H0', 'VM2', label='Hosts')
    dot.edge('H1', 'VM3', label='Hosts')
    dot.edge('VM1', 'CL1', label='Executes')
    dot.edge('VM1', 'CL2', label='Executes')
    dot.edge('VM2', 'CL4', label='Executes')
    dot.edge('VM2', 'CL5', label='Executes')
    dot.edge('VM3', 'CL3', label='Executes')
    
    return dot


def create_matplotlib_graph():
    """Create CloudSim Plus graph using matplotlib."""
    fig, ax = plt.subplots(1, 1, figsize=(18, 22))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 24)
    ax.axis('off')
    ax.set_title('CloudSim Plus Architecture for FBME System', 
                 fontsize=22, fontweight='bold', pad=20)
    
    # Define positions
    positions = {
        'Sim': (6, 22),
        'DC': (6, 19),
        'H0': (3, 16),
        'H1': (9, 16),
        'VM1': (2, 12),
        'VM2': (5, 12),
        'VM3': (9, 12),
        'CL1': (1, 8),
        'CL2': (2.5, 8),
        'CL3': (8, 8),
        'CL4': (4.5, 8),
        'CL5': (6, 8),
        'NL1': (1, 4),
        'NL2': (6, 4),
        'NL3': (11, 4),
    }
    
    colors = {
        'Sim': '#ffe1e1',
        'DC': '#e1f5ff',
        'H0': '#fff4e1',
        'H1': '#fff4e1',
        'VM1': '#e1ffe1',
        'VM2': '#e1ffe1',
        'VM3': '#e1ffe1',
        'CL1': '#ffe1f5',
        'CL2': '#ffe1f5',
        'CL3': '#ffe1f5',
        'CL4': '#ffe1f5',
        'CL5': '#ffe1f5',
        'NL1': '#ffffe1',
        'NL2': '#ffffe1',
        'NL3': '#ffffe1',
    }
    
    labels = {
        'Sim': 'CloudSimulation\nSimulation Engine\nTime: 0.0 → max_time',
        'DC': 'Datacenter: dc1',
        'H0': 'Host 0\n4 PEs @ 1000 MIPS\nTotal: 4000 MIPS\n8 GB RAM\n1 TB Storage\n10 Gbps',
        'H1': 'Host 1\n4 PEs @ 1000 MIPS\nTotal: 4000 MIPS\n8 GB RAM\n1 TB Storage\n10 Gbps',
        'VM1': 'VM: vm_crypto\n3000 MIPS\n4 GB RAM\n2 Gbps\n50 GB Storage',
        'VM2': 'VM: vm_storage\n2000 MIPS\n2 GB RAM\n1 Gbps\n100 GB Storage',
        'VM3': 'VM: vm_moderation\n2500 MIPS\n3 GB RAM\n1.5 Gbps\n75 GB Storage',
        'CL1': 'Cloudlet: ENCRYPT\n1500-2000 MI\nPEs: 1, RAM: 100 MB',
        'CL2': 'Cloudlet: DECRYPT\n1200-1800 MI\nPEs: 1, RAM: 100 MB',
        'CL3': 'Cloudlet: MODERATE\n1800-2500 MI\nPEs: 1, RAM: 100 MB',
        'CL4': 'Cloudlet: STORE\n800-1200 MI\nPEs: 1, RAM: 100 MB',
        'CL5': 'Cloudlet: FORWARD\n600-1000 MI\nPEs: 1, RAM: 100 MB',
        'NL1': 'Network Link\nsender → cloud_server\n100 Mbps, 5 ms',
        'NL2': 'Network Link\ncloud_server → moderator\n1000 Mbps, 1 ms',
        'NL3': 'Network Link\ncloud_server → receiver\n100 Mbps, 5 ms',
    }
    
    # Draw nodes
    nodes = {}
    for name, (x, y) in positions.items():
        if name.startswith('CL'):
            # Smaller boxes for cloudlets
            box = FancyBboxPatch(
                (x - 0.35, y - 0.25), 0.7, 0.5,
                boxstyle="round,pad=0.05",
                facecolor=colors[name],
                edgecolor='black',
                linewidth=1.2
            )
        elif name.startswith('NL'):
            # Network links
            box = FancyBboxPatch(
                (x - 0.5, y - 0.3), 1.0, 0.6,
                boxstyle="round,pad=0.05",
                facecolor=colors[name],
                edgecolor='black',
                linewidth=1.2
            )
        else:
            # Regular boxes
            box = FancyBboxPatch(
                (x - 0.5, y - 0.4), 1.0, 0.8,
                boxstyle="round,pad=0.1",
                facecolor=colors[name],
                edgecolor='black',
                linewidth=1.5
            )
        ax.add_patch(box)
        ax.text(x, y, labels[name], ha='center', va='center', 
                fontsize=8, fontweight='bold')
        nodes[name] = (x, y)
    
    # Draw edges
    edges = [
        ('Sim', 'DC'),
        ('DC', 'H0'),
        ('DC', 'H1'),
        ('H0', 'VM1'),
        ('H0', 'VM2'),
        ('H1', 'VM3'),
        ('VM1', 'CL1'),
        ('VM1', 'CL2'),
        ('VM2', 'CL4'),
        ('VM2', 'CL5'),
        ('VM3', 'CL3'),
    ]
    
    for start, end in edges:
        x1, y1 = nodes[start]
        x2, y2 = nodes[end]
        arrow = FancyArrowPatch(
            (x1, y1 - 0.4), (x2, y2 + 0.4),
            arrowstyle='->', mutation_scale=20,
            linewidth=2, color='gray', alpha=0.7
        )
        ax.add_patch(arrow)
    
    # Add legend
    legend_elements = [
        mpatches.Patch(facecolor='#ffe1e1', edgecolor='black', label='Simulation Engine'),
        mpatches.Patch(facecolor='#e1f5ff', edgecolor='black', label='Datacenter'),
        mpatches.Patch(facecolor='#fff4e1', edgecolor='black', label='Hosts'),
        mpatches.Patch(facecolor='#e1ffe1', edgecolor='black', label='Virtual Machines'),
        mpatches.Patch(facecolor='#ffe1f5', edgecolor='black', label='Cloudlets (Tasks)'),
        mpatches.Patch(facecolor='#ffffe1', edgecolor='black', label='Network Links'),
    ]
    ax.legend(handles=legend_elements, loc='upper right', fontsize=10)
    
    plt.tight_layout()
    return fig


def main():
    """Generate and save the CloudSim Plus graph."""
    output_file = 'cloudsim_architecture_graph'
    
    if GRAPHVIZ_AVAILABLE:
        print("Generating CloudSim Plus graph using Graphviz...")
        dot = create_graphviz_graph()
        dot.render(output_file, cleanup=True)
        print(f"Graph saved as {output_file}.png")
        print(f"Graph source saved as {output_file}.gv")
    elif MATPLOTLIB_AVAILABLE:
        print("Generating CloudSim Plus graph using Matplotlib...")
        fig = create_matplotlib_graph()
        fig.savefig(f'{output_file}.png', dpi=300, bbox_inches='tight')
        print(f"Graph saved as {output_file}.png")
        plt.close(fig)
    else:
        print("No graph library available. Please install graphviz or matplotlib.")
        return
    
    print("\nCloudSim Plus graph generation complete!")
    print(f"Open {output_file}.png to view the architecture diagram.")
    print("\nAlso see CLOUDSIM_GRAPH.md for detailed Mermaid diagrams.")


if __name__ == '__main__':
    main()

