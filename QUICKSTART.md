# Quick Start Guide

## How to Run the File Allocation Simulator

### Step 1: Install Dependencies (Optional)

The simulator works without any dependencies, but for visualization features, install matplotlib:

```bash
pip install matplotlib numpy
```

Or install from requirements.txt:
```bash
pip install -r requirements.txt
```

### Step 2: Run the Project

You have **3 ways** to run the simulator:

#### Option 1: Simple Example (Recommended for first-time users)
```bash
python example.py
```
This runs a simple demonstration showing basic file allocation and comparison.

#### Option 2: Full Demo with Multiple Scenarios
```bash
python main.py
```
This runs 4 comprehensive demonstrations:
- Basic file allocation
- Access time comparison
- Fragmentation analysis
- Utilization comparison
- Interactive mode (optional)

#### Option 3: Use in Your Own Code
```python
from file_allocation_simulator import AllocationSimulator
from comparison_analyzer import AllocationAnalyzer

# Create simulator
simulator = AllocationSimulator(disk_size=1000)

# Allocate a file
results = simulator.simulate_allocation("myfile.txt", 100)

# View results
for method, result in results.items():
    print(f"{method.value}: {result.success}")

# Compare methods
print(simulator.compare_methods())
```

### What You'll See

The simulator will show:
- ✅ File allocation results for all three methods
- 📊 Disk space utilization percentages
- 🔍 Fragmentation analysis
- ⏱️ Access time comparisons
- 📈 Performance recommendations

### Troubleshooting

**If you get "ModuleNotFoundError: No module named 'matplotlib'":**
- The simulator will still work, but visualization features will be disabled
- Install matplotlib: `pip install matplotlib numpy`
- Or just ignore the warning - all core features work without it

**If you get encoding errors:**
- Make sure you're using Python 3.7+
- The code handles Windows encoding automatically

### Example Output

```
================================================================================
FILE ALLOCATION METHODS COMPARISON
================================================================================

CONTIGUOUS ALLOCATION:
  Disk Utilization: 50.00%
  Fragmentation: 0.20%
  Allocated Blocks: 500
  Free Blocks: 500
  Number of Files: 4

LINKED ALLOCATION:
  Disk Utilization: 50.00%
  Fragmentation: 47.60%
  Allocated Blocks: 500
  Free Blocks: 500
  Number of Files: 4

INDEXED ALLOCATION:
  Disk Utilization: 50.40%
  Fragmentation: 0.20%
  Allocated Blocks: 504
  Free Blocks: 496
  Number of Files: 4
```
