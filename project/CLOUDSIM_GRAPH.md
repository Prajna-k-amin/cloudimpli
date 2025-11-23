# CloudSim Plus Architecture Graph

This document contains detailed visual representations of the CloudSim Plus integration with the FBME system.

## CloudSim Plus Infrastructure Architecture

```mermaid
graph TB
    subgraph "CloudSim Plus Simulation Engine"
        Sim[CloudSimulation<br/>Simulation Controller<br/>Time: 0.0 → max_time]
    end
    
    subgraph "Datacenter: dc1"
        DC[Datacenter dc1]
        
        subgraph "Host 0"
            H0[Host 0<br/>4 PEs @ 1000 MIPS each<br/>Total: 4000 MIPS<br/>8 GB RAM<br/>1 TB Storage<br/>10 Gbps Bandwidth]
            PE0[PE 0: 1000 MIPS]
            PE1[PE 1: 1000 MIPS]
            PE2[PE 2: 1000 MIPS]
            PE3[PE 3: 1000 MIPS]
        end
        
        subgraph "Host 1"
            H1[Host 1<br/>4 PEs @ 1000 MIPS each<br/>Total: 4000 MIPS<br/>8 GB RAM<br/>1 TB Storage<br/>10 Gbps Bandwidth]
            PE4[PE 4: 1000 MIPS]
            PE5[PE 5: 1000 MIPS]
            PE6[PE 6: 1000 MIPS]
            PE7[PE 7: 1000 MIPS]
        end
    end
    
    subgraph "Virtual Machines"
        VM1[VM: vm_crypto<br/>3000 MIPS<br/>4 GB RAM<br/>2 Gbps Bandwidth<br/>50 GB Storage<br/>Host: host_0]
        VM2[VM: vm_storage<br/>2000 MIPS<br/>2 GB RAM<br/>1 Gbps Bandwidth<br/>100 GB Storage<br/>Host: host_0]
        VM3[VM: vm_moderation<br/>2500 MIPS<br/>3 GB RAM<br/>1.5 Gbps Bandwidth<br/>75 GB Storage<br/>Host: host_1]
    end
    
    subgraph "Cloudlets (Tasks)"
        CL1[Cloudlet: ENCRYPT<br/>Length: 1500-2000 MI<br/>PEs: 1<br/>RAM: 100 MB<br/>Status: PENDING/RUNNING/COMPLETED]
        CL2[Cloudlet: DECRYPT<br/>Length: 1200-1800 MI<br/>PEs: 1<br/>RAM: 100 MB<br/>Status: PENDING/RUNNING/COMPLETED]
        CL3[Cloudlet: MODERATE<br/>Length: 1800-2500 MI<br/>PEs: 1<br/>RAM: 100 MB<br/>Status: PENDING/RUNNING/COMPLETED]
        CL4[Cloudlet: STORE<br/>Length: 800-1200 MI<br/>PEs: 1<br/>RAM: 100 MB<br/>Status: PENDING/RUNNING/COMPLETED]
        CL5[Cloudlet: FORWARD<br/>Length: 600-1000 MI<br/>PEs: 1<br/>RAM: 100 MB<br/>Status: PENDING/RUNNING/COMPLETED]
    end
    
    subgraph "Network Links"
        NL1[Link: sender → cloud_server<br/>Bandwidth: 100 Mbps<br/>Latency: 5 ms]
        NL2[Link: cloud_server → moderator<br/>Bandwidth: 1000 Mbps<br/>Latency: 1 ms]
        NL3[Link: cloud_server → receiver<br/>Bandwidth: 100 Mbps<br/>Latency: 5 ms]
    end
    
    Sim --> DC
    DC --> H0
    DC --> H1
    
    H0 --> PE0
    H0 --> PE1
    H0 --> PE2
    H0 --> PE3
    H1 --> PE4
    H1 --> PE5
    H1 --> PE6
    H1 --> PE7
    
    H0 --> VM1
    H0 --> VM2
    H1 --> VM3
    
    VM1 --> CL1
    VM1 --> CL2
    VM2 --> CL4
    VM2 --> CL5
    VM3 --> CL3
    
    style Sim fill:#ffe1e1
    style DC fill:#e1f5ff
    style H0 fill:#fff4e1
    style H1 fill:#fff4e1
    style VM1 fill:#e1ffe1
    style VM2 fill:#e1ffe1
    style VM3 fill:#e1ffe1
    style CL1 fill:#ffe1f5
    style CL2 fill:#ffe1f5
    style CL3 fill:#ffe1f5
    style CL4 fill:#ffe1f5
    style CL5 fill:#ffe1f5
```

## Cloudlet Lifecycle and Task Flow

```mermaid
stateDiagram-v2
    [*] --> PENDING: create_cloudlet()
    PENDING --> RUNNING: submit_cloudlet()<br/>VM allocated
    RUNNING --> COMPLETED: Execution finished<br/>finish_time set
    RUNNING --> FAILED: Error occurred
    COMPLETED --> [*]: Results collected
    FAILED --> [*]: Error logged
    
    note right of PENDING
        Cloudlet created
        Waiting for VM allocation
        In cloudlet_queue
    end note
    
    note right of RUNNING
        Assigned to VM
        Execution in progress
        start_time recorded
        In running_cloudlets
    end note
    
    note right of COMPLETED
        Execution finished
        finish_time recorded
        execution_time calculated
        In completed_cloudlets
    end note
```

## MBAC Operations to Cloudlets Mapping

```mermaid
graph LR
    subgraph "MBAC Operations"
        OP1[1. Sender Encrypts<br/>RR-KDPKE Encryption]
        OP2[2. Upload to Cloud<br/>Store Encrypted Message]
        OP3[3. Moderator Judges<br/>Content Moderation]
        OP4[4. Download from Cloud<br/>Retrieve Message]
        OP5[5. Receiver Decrypts<br/>Decrypt Message]
    end
    
    subgraph "CloudSim Plus Cloudlets"
        C1[Cloudlet: ENCRYPT<br/>TaskType.ENCRYPT<br/>Length: ~1500-2000 MI<br/>VM: vm_crypto]
        C2[Cloudlet: STORE<br/>TaskType.STORE<br/>Length: ~800-1200 MI<br/>VM: vm_storage]
        C3[Cloudlet: MODERATE<br/>TaskType.MODERATE<br/>Length: ~1800-2500 MI<br/>VM: vm_moderation]
        C4[Cloudlet: FORWARD<br/>TaskType.FORWARD<br/>Length: ~600-1000 MI<br/>VM: vm_storage]
        C5[Cloudlet: DECRYPT<br/>TaskType.DECRYPT<br/>Length: ~1200-1800 MI<br/>VM: vm_crypto]
    end
    
    OP1 -->|Creates| C1
    OP2 -->|Creates| C2
    OP3 -->|Creates| C3
    OP4 -->|Creates| C4
    OP5 -->|Creates| C5
    
    style OP1 fill:#fff4e1
    style OP2 fill:#fff4e1
    style OP3 fill:#ffe1f5
    style OP4 fill:#e1ffe1
    style OP5 fill:#e1ffe1
    style C1 fill:#ffe1e1
    style C2 fill:#ffe1e1
    style C3 fill:#ffe1e1
    style C4 fill:#ffe1e1
    style C5 fill:#ffe1e1
```

## Simulation Execution Flow

```mermaid
sequenceDiagram
    participant FBME as FBMECloudSimWorkflow
    participant Sim as CloudSimulation
    participant VM as Virtual Machine
    participant CL as Cloudlet
    
    Note over FBME,CL: Message Sending Phase
    
    FBME->>Sim: send_message()
    FBME->>Sim: create_cloudlet(ENCRYPT)
    Sim->>CL: Cloudlet created (PENDING)
    FBME->>Sim: submit_cloudlet(vm_crypto)
    Sim->>VM: Allocate cloudlet to vm_crypto
    VM->>CL: Status = RUNNING
    Sim->>Sim: Add to running_cloudlets
    
    Note over FBME,CL: Simulation Run Phase
    
    FBME->>Sim: run_simulation(max_time)
    
    loop For each time step
        Sim->>Sim: step(time_step)
        Sim->>VM: Check running cloudlets
        VM->>CL: Process cloudlet execution
        CL->>CL: Update progress
        alt Cloudlet completed
            CL->>Sim: Status = COMPLETED
            Sim->>Sim: Move to completed_cloudlets
            Sim->>Sim: Update statistics
        end
    end
    
    Sim->>FBME: Return statistics
    
    Note over FBME,CL: Results Retrieval Phase
    
    FBME->>Sim: get_cloudlet_results(only_recent=True)
    Sim->>FBME: Return completed cloudlets
    FBME->>FBME: Display in UI/Console
```

## Resource Allocation and Scheduling

```mermaid
graph TB
    subgraph "Resource Hierarchy"
        DC[Datacenter dc1<br/>Total Capacity]
        
        subgraph "Host Resources"
            H0[Host 0<br/>4000 MIPS<br/>8 GB RAM<br/>1 TB Storage]
            H1[Host 1<br/>4000 MIPS<br/>8 GB RAM<br/>1 TB Storage]
        end
        
        subgraph "VM Resources"
            VM1[vm_crypto<br/>3000 MIPS allocated<br/>4 GB RAM allocated<br/>From Host 0]
            VM2[vm_storage<br/>2000 MIPS allocated<br/>2 GB RAM allocated<br/>From Host 0]
            VM3[vm_moderation<br/>2500 MIPS allocated<br/>3 GB RAM allocated<br/>From Host 1]
        end
        
        subgraph "Cloudlet Requirements"
            CL1[ENCRYPT Cloudlet<br/>Requires: 1500-2000 MI<br/>1 PE, 100 MB RAM]
            CL2[DECRYPT Cloudlet<br/>Requires: 1200-1800 MI<br/>1 PE, 100 MB RAM]
            CL3[MODERATE Cloudlet<br/>Requires: 1800-2500 MI<br/>1 PE, 100 MB RAM]
            CL4[STORE Cloudlet<br/>Requires: 800-1200 MI<br/>1 PE, 100 MB RAM]
            CL5[FORWARD Cloudlet<br/>Requires: 600-1000 MI<br/>1 PE, 100 MB RAM]
        end
    end
    
    DC --> H0
    DC --> H1
    
    H0 --> VM1
    H0 --> VM2
    H1 --> VM3
    
    VM1 --> CL1
    VM1 --> CL2
    VM2 --> CL4
    VM2 --> CL5
    VM3 --> CL3
    
    style DC fill:#e1f5ff
    style H0 fill:#fff4e1
    style H1 fill:#fff4e1
    style VM1 fill:#e1ffe1
    style VM2 fill:#e1ffe1
    style VM3 fill:#e1ffe1
    style CL1 fill:#ffe1f5
    style CL2 fill:#ffe1f5
    style CL3 fill:#ffe1f5
    style CL4 fill:#ffe1f5
    style CL5 fill:#ffe1f5
```

## Network Topology

```mermaid
graph LR
    subgraph "External Entities"
        S[Sender<br/>Client]
        R[Receiver<br/>Client]
        M[Moderator<br/>Judge]
    end
    
    subgraph "Cloud Infrastructure"
        CS[Cloud Server<br/>Message Storage]
        
        subgraph "Datacenter"
            DC[Datacenter dc1]
            VM1[vm_crypto]
            VM2[vm_storage]
            VM3[vm_moderation]
        end
    end
    
    S -->|Link 1<br/>100 Mbps<br/>5 ms latency| CS
    CS -->|Link 2<br/>1000 Mbps<br/>1 ms latency| M
    CS -->|Link 3<br/>100 Mbps<br/>5 ms latency| R
    
    CS --> DC
    DC --> VM1
    DC --> VM2
    DC --> VM3
    
    style S fill:#fff4e1
    style R fill:#e1ffe1
    style M fill:#ffe1f5
    style CS fill:#f0e1ff
    style DC fill:#e1f5ff
    style VM1 fill:#ffe1e1
    style VM2 fill:#ffe1e1
    style VM3 fill:#ffe1e1
```

## Cloudlet Execution Timeline

```mermaid
gantt
    title Cloudlet Execution Timeline Example
    dateFormat X
    axisFormat %s
    
    section vm_crypto
    ENCRYPT Cloudlet 0    :active, encrypt0, 0, 5.2
    DECRYPT Cloudlet 2    :active, decrypt2, 0.2, 4.1
    
    section vm_storage
    STORE Cloudlet 1     :active, store1, 5.3, 3.8
    FORWARD Cloudlet 3   :active, forward3, 4.3, 2.7
    
    section vm_moderation
    MODERATE Cloudlet 4   :active, moderate4, 0.3, 6.4
```

## Statistics and Metrics Collection

```mermaid
graph TB
    subgraph "Simulation Statistics"
        Stats[CloudSimulation Statistics]
        
        Total[Total Cloudlets<br/>Count: N]
        Completed[Completed Cloudlets<br/>Count: M]
        Failed[Failed Cloudlets<br/>Count: K]
        ExecTime[Total Execution Time<br/>Sum of all execution times]
        WaitTime[Total Waiting Time<br/>Time in queue]
        Util[Resource Utilization<br/>VM, Host, Network]
    end
    
    subgraph "Cloudlet Results"
        Results[Cloudlet Results List]
        
        ID[Cloudlet ID]
        Status[Status: SUCCESS/FAILED]
        VM[VM ID: vm_crypto/vm_storage/vm_moderation]
        Time[Execution Time: seconds]
        Start[Start Time: simulation time]
        Finish[Finish Time: simulation time]
        CPU[CPU Cost: MI]
        Desc[Description: Task type]
    end
    
    Stats --> Total
    Stats --> Completed
    Stats --> Failed
    Stats --> ExecTime
    Stats --> WaitTime
    Stats --> Util
    
    Results --> ID
    Results --> Status
    Results --> VM
    Results --> Time
    Results --> Start
    Results --> Finish
    Results --> CPU
    Results --> Desc
    
    style Stats fill:#ffe1e1
    style Results fill:#e1ffe1
```

## Integration with FBME Workflow

```mermaid
graph TB
    subgraph "FBME Workflow"
        WF[FBMEWorkflow<br/>Base Class]
        CSW[FBMECloudSimWorkflow<br/>Extends FBMEWorkflow]
    end
    
    subgraph "CloudSim Plus"
        Sim[CloudSimulation<br/>Simulation Engine]
        Infra[Infrastructure Setup<br/>Datacenter, Hosts, VMs]
    end
    
    subgraph "MBAC Operations"
        Send[send_message]
        Moderate[moderate_pending_messages]
        Receive[receive_messages]
    end
    
    subgraph "Cloudlet Creation"
        C1[Create ENCRYPT cloudlet]
        C2[Create STORE cloudlet]
        C3[Create MODERATE cloudlet]
        C4[Create FORWARD cloudlet]
        C5[Create DECRYPT cloudlet]
    end
    
    CSW -->|Inherits| WF
    CSW -->|Uses| Sim
    CSW -->|Creates| Infra
    
    Send --> C1
    Send --> C2
    Moderate --> C3
    Receive --> C4
    Receive --> C5
    
    C1 --> Sim
    C2 --> Sim
    C3 --> Sim
    C4 --> Sim
    C5 --> Sim
    
    style WF fill:#f0e1ff
    style CSW fill:#ffe1e1
    style Sim fill:#ffe1e1
    style Send fill:#fff4e1
    style Moderate fill:#ffe1f5
    style Receive fill:#e1ffe1
```

## How to View These Graphs

### Option 1: GitHub/GitLab
Push this file to GitHub or GitLab - Mermaid diagrams render automatically.

### Option 2: VS Code
Install "Markdown Preview Mermaid Support" extension to view diagrams.

### Option 3: Online Mermaid Editor
1. Go to https://mermaid.live/
2. Copy any diagram code block
3. Paste and view the rendered diagram

### Option 4: Use the Python Script
Run `python generate_cloudsim_graph.py` to generate a visual graph image.

