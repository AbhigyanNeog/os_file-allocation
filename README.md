# File Allocation Method Simulator

A comprehensive simulator that implements and compares three file allocation techniques: **Contiguous**, **Linked**, and **Indexed** allocation. The simulator analyzes disk space utilization, fragmentation, and access times for each method.

## Features

- **Three Allocation Methods**:
  - **Contiguous Allocation**: Files stored in consecutive blocks
  - **Linked Allocation**: Files stored in scattered blocks with pointers
  - **Indexed Allocation**: Files stored with an index block pointing to data blocks

- **Analysis Capabilities**:
  - Disk space utilization tracking
  - Fragmentation analysis
  - Access time comparison
  - Performance metrics

- **Visualization**:
  - Comparison charts (requires matplotlib)
  - Access time graphs
  - Utilization and fragmentation plots

## Installation

### Requirements

- Python 3.7+
- matplotlib (optional, for visualization)
- numpy (optional, for visualization)

### Setup

```bash
pip install matplotlib numpy
```

Or install from requirements.txt:

```bash
pip install -r requirements.txt
```

## Usage

### 🌐 Web Application (Recommended)

Run the web interface in your browser:

**Windows:**
```bash
start_web.bat
```

**Or manually:**
```bash
python run_web.py
```

Then open your browser to: **http://localhost:5000**

The web interface provides:
- Interactive file allocation
- Real-time statistics and charts
- Visual comparison of all three methods
- Easy-to-use controls

See [WEB_README.md](WEB_README.md) for detailed web application documentation.

### Running the Demo (Command Line)

Run the main script to see demonstrations of all features:

```bash
python main.py
```

This will run four demonstrations:
1. **Basic File Allocation**: Shows how files are allocated using each method
2. **Access Time Comparison**: Compares access times for different block numbers
3. **Fragmentation Analysis**: Demonstrates fragmentation effects
4. **Utilization Comparison**: Shows disk space utilization patterns

### Interactive Mode

The script includes an interactive mode where you can:
- Allocate files manually
- Deallocate files
- View statistics
- Compare methods
- Test file access times

### Programmatic Usage

```python
from file_allocation_simulator import AllocationSimulator, AllocationMethod
from comparison_analyzer import AllocationAnalyzer

# Create simulator
simulator = AllocationSimulator(disk_size=1000)

# Allocate files
results = simulator.simulate_allocation("myfile.txt", 100)

# Check results
for method, result in results.items():
    if result.success:
        print(f"{method.value}: Allocated at block {result.file.start_block}")
        print(f"  Fragmentation: {result.fragmentation:.2f}%")
        print(f"  Access time: {result.access_time*1000:.3f} ms")

# Compare methods
print(simulator.compare_methods())

# Analyze performance
analyzer = AllocationAnalyzer(simulator)
print(analyzer.generate_performance_report())

# Generate plots
analyzer.plot_comparison("comparison.png")
analyzer.plot_access_times("myfile.txt", "access_times.png")
```

## File Structure

```
project/
├── file_allocation_simulator.py  # Core simulator implementation
├── comparison_analyzer.py         # Analysis and visualization tools
├── main.py                        # Demo and interactive script
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

## Allocation Methods Explained

### 1. Contiguous Allocation

- **How it works**: Files are stored in consecutive disk blocks
- **Pros**:
  - Fast sequential access
  - Simple implementation
  - Direct block calculation (O(1) access)
- **Cons**:
  - External fragmentation
  - Difficult to grow files
  - Requires contiguous free space

### 2. Linked Allocation

- **How it works**: Files are stored in scattered blocks, each block contains a pointer to the next block
- **Pros**:
  - No external fragmentation
  - Easy file growth
  - Efficient space utilization
- **Cons**:
  - Sequential access only (O(n) for random access)
  - Pointer overhead
  - Reliability issues (broken chain)

### 3. Indexed Allocation

- **How it works**: Files have an index block containing pointers to all data blocks
- **Pros**:
  - Random access capability (O(1) with index lookup)
  - No external fragmentation
  - Good balance of features
- **Cons**:
  - Index block overhead
  - Limited by index block size
  - Extra disk access for index

## Performance Metrics

The simulator tracks:

- **Disk Utilization**: Percentage of disk blocks in use
- **Fragmentation**: Percentage indicating fragmentation level
- **Access Time**: Time to access specific file blocks
- **Efficiency**: Utilization minus fragmentation

## Example Output

```
FILE ALLOCATION METHODS COMPARISON
================================================================================

CONTIGUOUS ALLOCATION:
  Disk Utilization: 52.50%
  Fragmentation: 15.30%
  Allocated Blocks: 525
  Free Blocks: 475
  Number of Files: 8

LINKED ALLOCATION:
  Disk Utilization: 52.50%
  Fragmentation: 0.00%
  Allocated Blocks: 525
  Free Blocks: 475
  Number of Files: 8

INDEXED ALLOCATION:
  Disk Utilization: 53.00%
  Fragmentation: 2.10%
  Allocated Blocks: 530
  Free Blocks: 470
  Number of Files: 8
```

## Use Cases

- **Contiguous**: Best for sequential access patterns, read-only files
- **Linked**: Best for dynamic file growth, append-heavy workloads
- **Indexed**: Best for random access patterns, database files

## License

This project is provided as-is for educational purposes.

## Contributing

Feel free to extend the simulator with additional features:
- Different allocation strategies (e.g., FAT)
- Disk scheduling algorithms
- More detailed performance metrics
- Additional visualization options
