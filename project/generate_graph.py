"""
Generate visual graph of FBME system architecture.

This script creates a visual representation of the FBME system using graphviz.
If graphviz is not available, it falls back to matplotlib.

Requirements:
    pip install graphviz matplotlib networkx

Or just graphviz:
    pip install graphviz
    # Also need to install Graphviz software: https://graphviz.org/download/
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
        from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
        import matplotlib.patches as mpatches
        MATPLOTLIB_AVAILABLE = True
    except ImportError:
        MATPLOTLIB_AVAILABLE = False
        print("Neither graphviz nor matplotlib available.")
        print("Please install: pip install graphviz matplotlib networkx")
        sys.exit(1)


def create_graphviz_graph():
    """Create graph using graphviz."""
    dot = Digraph(comment='FBME System Architecture', format='png')
    dot.attr(rankdir='TB', size='12,16', dpi=300)
    dot.attr('node', shape='box', style='rounded,filled')
    
    # Phase 1: CA
    dot.node('CA', 'Certificate Authority\n(Phase 1)\nIssues Certificates', 
             fillcolor='#e1f5ff', color='#0066cc')
    
    # Phase 2: Sender
    dot.node('Sender', 'Sender\n(Phase 2)\nRR-KDPKE Encryption', 
             fillcolor='#fff4e1', color='#cc6600')
    dot.node('Franking', 'FrankingManager\nCreates Franking Signatures', 
             fillcolor='#fff4e1', color='#cc6600')
    dot.node('OTS', 'One-Time Signature', 
             fillcolor='#fff4e1', color='#cc6600')
    
    # Phase 3: Receiver
    dot.node('Receiver', 'Receiver\n(Phase 3)\nDecryption & Verification', 
             fillcolor='#e1ffe1', color='#00cc00')
    
    # Phase 4: Moderator
    dot.node('Moderator', 'Moderator\n(Phase 4)\nContent Moderation', 
             fillcolor='#ffe1f5', color='#cc00cc')
    
    # Phase 5: Proofs
    dot.node('NIZK', 'NIZKProver\n(Phase 5)\nZero-Knowledge Proofs', 
             fillcolor='#ffffe1', color='#cccc00')
    dot.node('Forge', 'ForgeAlgorithm\nDeniability', 
             fillcolor='#ffffe1', color='#cccc00')
    
    # Phase 6: Integration
    dot.node('Workflow', 'FBMEWorkflow\n(Phase 6)\nOrchestrator', 
             fillcolor='#f0e1ff', color='#6600cc')
    dot.node('CloudServer', 'CloudServer\nMessage Storage & Routing', 
             fillcolor='#f0e1ff', color='#6600cc')
    dot.node('CloudSim', 'FBMECloudSimWorkflow\nCloudSim Plus Integration', 
             fillcolor='#ffe1e1', color='#cc0000')
    
    # CloudSim Plus Components
    dot.node('Datacenter', 'Datacenter\ndc1', 
             fillcolor='#ffe1e1', color='#cc0000')
    dot.node('Host', 'Host\nPhysical Machines\n4 PEs @ 1000 MIPS', 
             fillcolor='#ffe1e1', color='#cc0000')
    dot.node('VM', 'Virtual Machines\nvm_crypto, vm_storage\nvm_moderation', 
             fillcolor='#ffe1e1', color='#cc0000')
    dot.node('Cloudlet', 'Cloudlets\nTasks: encrypt, decrypt\nmoderate, store, forward', 
             fillcolor='#ffe1e1', color='#cc0000')
    
    # UI Layer
    dot.node('Flask', 'Flask Web UI\nui/app.py', 
             fillcolor='#e1ffff', color='#00cccc')
    dot.node('HTML', 'HTML Interface\nInteractive Dashboard', 
             fillcolor='#e1ffff', color='#00cccc')
    
    # Relationships
    dot.edge('CA', 'Sender', label='Issues Certificates')
    dot.edge('CA', 'Receiver', label='Issues Certificates')
    dot.edge('CA', 'Moderator', label='Issues Certificates')
    
    dot.edge('Sender', 'Franking', label='Uses')
    dot.edge('Sender', 'OTS', label='Uses')
    dot.edge('Franking', 'NIZK', label='Uses')
    dot.edge('OTS', 'NIZK', label='Uses')
    
    dot.edge('Sender', 'CloudServer', label='Sends Encrypted Messages')
    dot.edge('CloudServer', 'Moderator', label='Routes to')
    dot.edge('Moderator', 'CloudServer', label='Moderates')
    dot.edge('CloudServer', 'Receiver', label='Delivers to')
    
    dot.edge('Workflow', 'CA', label='Manages')
    dot.edge('Workflow', 'Sender', label='Manages')
    dot.edge('Workflow', 'Receiver', label='Manages')
    dot.edge('Workflow', 'Moderator', label='Manages')
    dot.edge('Workflow', 'CloudServer', label='Uses')
    
    dot.edge('CloudSim', 'Workflow', label='Extends')
    dot.edge('CloudSim', 'Datacenter', label='Simulates')
    dot.edge('Datacenter', 'Host', label='Contains')
    dot.edge('Host', 'VM', label='Hosts')
    dot.edge('VM', 'Cloudlet', label='Executes')
    
    dot.edge('Flask', 'CloudSim', label='Uses')
    dot.edge('HTML', 'Flask', label='Displays')
    
    return dot


def create_matplotlib_graph():
    """Create graph using matplotlib."""
    fig, ax = plt.subplots(1, 1, figsize=(16, 20))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 20)
    ax.axis('off')
    ax.set_title('FBME System Architecture', fontsize=20, fontweight='bold', pad=20)
    
    # Define positions and colors
    positions = {
        'CA': (5, 18),
        'Sender': (2, 15),
        'Franking': (1, 13),
        'OTS': (3, 13),
        'Receiver': (8, 15),
        'Moderator': (5, 15),
        'NIZK': (1, 11),
        'Forge': (3, 11),
        'Workflow': (5, 12),
        'CloudServer': (7, 12),
        'CloudSim': (5, 9),
        'Datacenter': (2, 7),
        'Host': (4, 7),
        'VM': (6, 7),
        'Cloudlet': (8, 7),
        'Flask': (2, 4),
        'HTML': (4, 4),
    }
    
    colors = {
        'CA': '#e1f5ff',
        'Sender': '#fff4e1',
        'Franking': '#fff4e1',
        'OTS': '#fff4e1',
        'Receiver': '#e1ffe1',
        'Moderator': '#ffe1f5',
        'NIZK': '#ffffe1',
        'Forge': '#ffffe1',
        'Workflow': '#f0e1ff',
        'CloudServer': '#f0e1ff',
        'CloudSim': '#ffe1e1',
        'Datacenter': '#ffe1e1',
        'Host': '#ffe1e1',
        'VM': '#ffe1e1',
        'Cloudlet': '#ffe1e1',
        'Flask': '#e1ffff',
        'HTML': '#e1ffff',
    }
    
    labels = {
        'CA': 'Certificate Authority\n(Phase 1)',
        'Sender': 'Sender\n(Phase 2)',
        'Franking': 'FrankingManager',
        'OTS': 'One-Time Signature',
        'Receiver': 'Receiver\n(Phase 3)',
        'Moderator': 'Moderator\n(Phase 4)',
        'NIZK': 'NIZKProver\n(Phase 5)',
        'Forge': 'ForgeAlgorithm',
        'Workflow': 'FBMEWorkflow\n(Phase 6)',
        'CloudServer': 'CloudServer',
        'CloudSim': 'FBMECloudSimWorkflow',
        'Datacenter': 'Datacenter',
        'Host': 'Host',
        'VM': 'Virtual Machines',
        'Cloudlet': 'Cloudlets',
        'Flask': 'Flask Web UI',
        'HTML': 'HTML Interface',
    }
    
    # Draw nodes
    nodes = {}
    for name, (x, y) in positions.items():
        box = FancyBboxPatch(
            (x - 0.4, y - 0.3), 0.8, 0.6,
            boxstyle="round,pad=0.1",
            facecolor=colors[name],
            edgecolor='black',
            linewidth=1.5
        )
        ax.add_patch(box)
        ax.text(x, y, labels[name], ha='center', va='center', 
                fontsize=9, fontweight='bold')
        nodes[name] = (x, y)
    
    # Draw edges
    edges = [
        ('CA', 'Sender'),
        ('CA', 'Receiver'),
        ('CA', 'Moderator'),
        ('Sender', 'Franking'),
        ('Sender', 'OTS'),
        ('Franking', 'NIZK'),
        ('Sender', 'CloudServer'),
        ('CloudServer', 'Moderator'),
        ('CloudServer', 'Receiver'),
        ('Workflow', 'CA'),
        ('Workflow', 'Sender'),
        ('Workflow', 'Receiver'),
        ('Workflow', 'Moderator'),
        ('Workflow', 'CloudServer'),
        ('CloudSim', 'Workflow'),
        ('CloudSim', 'Datacenter'),
        ('Datacenter', 'Host'),
        ('Host', 'VM'),
        ('VM', 'Cloudlet'),
        ('Flask', 'CloudSim'),
        ('HTML', 'Flask'),
    ]
    
    for start, end in edges:
        x1, y1 = nodes[start]
        x2, y2 = nodes[end]
        arrow = FancyArrowPatch(
            (x1, y1 - 0.3), (x2, y2 + 0.3),
            arrowstyle='->', mutation_scale=20,
            linewidth=1.5, color='gray', alpha=0.6
        )
        ax.add_patch(arrow)
    
    plt.tight_layout()
    return fig


def main():
    """Generate and save the graph."""
    output_file = 'fbme_architecture_graph'
    
    if GRAPHVIZ_AVAILABLE:
        print("Generating graph using Graphviz...")
        dot = create_graphviz_graph()
        dot.render(output_file, cleanup=True)
        print(f"Graph saved as {output_file}.png")
        print(f"Graph source saved as {output_file}.gv")
    elif MATPLOTLIB_AVAILABLE:
        print("Generating graph using Matplotlib...")
        fig = create_matplotlib_graph()
        fig.savefig(f'{output_file}.png', dpi=300, bbox_inches='tight')
        print(f"Graph saved as {output_file}.png")
        plt.close(fig)
    else:
        print("No graph library available. Please install graphviz or matplotlib.")
        return
    
    print("\nGraph generation complete!")
    print(f"Open {output_file}.png to view the architecture diagram.")


if __name__ == '__main__':
    main()

