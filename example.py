"""
Simple example demonstrating file allocation simulator usage
"""

from file_allocation_simulator import AllocationSimulator, AllocationMethod
from comparison_analyzer import AllocationAnalyzer


def simple_example():
    """Simple example of using the simulator"""
    
    # Create a simulator with 1000 blocks
    simulator = AllocationSimulator(disk_size=1000)
    analyzer = AllocationAnalyzer(simulator)
    
    print("=" * 80)
    print("Simple File Allocation Example")
    print("=" * 80)
    print()
    
    # Allocate some files
    files = [
        ("document.txt", 50),
        ("image.jpg", 100),
        ("video.mp4", 200),
        ("archive.zip", 150)
    ]
    
    print("Allocating files:")
    print("-" * 80)
    
    for filename, size in files:
        results = simulator.simulate_allocation(filename, size)
        
        print(f"\n{filename} ({size} blocks):")
        for method, result in results.items():
            if result.success:
                print(f"  {method.value:12s}: [OK] Allocated at block {result.file.start_block}")
            else:
                print(f"  {method.value:12s}: [FAIL] {result.message}")
    
    # Show comparison
    print("\n" + "=" * 80)
    print("Comparison of Allocation Methods")
    print("=" * 80)
    print()
    print(simulator.compare_methods())
    
    # Show detailed analysis
    print("\n" + analyzer.generate_performance_report())
    
    # Test access times
    print("\n" + "=" * 80)
    print("Access Time Test")
    print("=" * 80)
    print()
    
    test_file = "document.txt"
    print(f"Accessing different blocks of '{test_file}':")
    print(f"{'Block':<10} {'Contiguous':<15} {'Linked':<15} {'Indexed':<15}")
    print("-" * 80)
    
    for block in [0, 10, 25, 49]:
        access_results = simulator.simulate_access(test_file, block)
        times = []
        for method in AllocationMethod:
            success, time = access_results[method]
            if success:
                times.append(f"{time*1000:.3f} ms")
            else:
                times.append("N/A")
        print(f"{block:<10} {times[0]:<15} {times[1]:<15} {times[2]:<15}")


if __name__ == "__main__":
    simple_example()
