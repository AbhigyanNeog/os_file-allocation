"""
Main script to demonstrate File Allocation Method Simulator
"""

from file_allocation_simulator import AllocationSimulator, AllocationMethod
from comparison_analyzer import AllocationAnalyzer
import random


def demo_basic_allocation():
    """Demonstrate basic file allocation"""
    print("\n" + "="*80)
    print("DEMO 1: Basic File Allocation")
    print("="*80 + "\n")
    
    simulator = AllocationSimulator(disk_size=1000)
    analyzer = AllocationAnalyzer(simulator)
    
    # Allocate some files
    files_to_allocate = [
        ("file1.txt", 50),
        ("file2.txt", 100),
        ("file3.txt", 75),
        ("file4.txt", 200),
        ("file5.txt", 150)
    ]
    
    print("Allocating files...")
    print("-" * 80)
    
    for filename, size in files_to_allocate:
        results = simulator.simulate_allocation(filename, size)
        
        print(f"\nAllocating '{filename}' (size: {size} blocks):")
        for method, result in results.items():
            status = "[OK] SUCCESS" if result.success else "[FAIL] FAILED"
            print(f"  {method.value:12s}: {status}", end="")
            if result.success:
                print(f" - Start: {result.file.start_block}, "
                      f"Frag: {result.fragmentation:.2f}%")
            else:
                print(f" - {result.message}")
    
    print("\n" + "="*80)
    print(simulator.compare_methods())
    print("\n" + analyzer.generate_performance_report())


def demo_access_time_comparison():
    """Demonstrate access time comparison"""
    print("\n" + "="*80)
    print("DEMO 2: Access Time Comparison")
    print("="*80 + "\n")
    
    simulator = AllocationSimulator(disk_size=500)
    analyzer = AllocationAnalyzer(simulator)
    
    # Allocate a large file
    filename = "large_file.dat"
    size = 100
    
    print(f"Allocating '{filename}' with size {size} blocks...")
    results = simulator.simulate_allocation(filename, size)
    
    for method, result in results.items():
        if result.success:
            print(f"{method.value.capitalize()}: Success")
        else:
            print(f"{method.value.capitalize()}: {result.message}")
    
    print(f"\nAccessing different blocks of '{filename}':")
    print("-" * 80)
    
    # Test access to different blocks
    test_blocks = [0, 25, 50, 75, 99]
    
    print(f"{'Block':<10} {'Contiguous':<15} {'Linked':<15} {'Indexed':<15}")
    print("-" * 80)
    
    for block in test_blocks:
        access_results = simulator.simulate_access(filename, block)
        times = []
        for method in AllocationMethod:
            success, time = access_results[method]
            if success:
                times.append(f"{time*1000:.3f} ms")
            else:
                times.append("N/A")
        
        print(f"{block:<10} {times[0]:<15} {times[1]:<15} {times[2]:<15}")
    
    # Plot access times
    try:
        analyzer.plot_access_times(filename, "access_times_comparison.png")
        print("\nAccess time plot saved to 'access_times_comparison.png'")
    except Exception as e:
        print(f"\nNote: Could not generate plot ({e})")
        print("Install matplotlib to enable plotting: pip install matplotlib")


def demo_fragmentation_analysis():
    """Demonstrate fragmentation analysis"""
    print("\n" + "="*80)
    print("DEMO 3: Fragmentation Analysis")
    print("="*80 + "\n")
    
    simulator = AllocationSimulator(disk_size=1000)
    analyzer = AllocationAnalyzer(simulator)
    
    # Allocate and deallocate files to create fragmentation
    print("Creating fragmentation scenario...")
    print("-" * 80)
    
    # Allocate several files
    files = []
    for i in range(10):
        filename = f"file{i+1}.txt"
        size = random.randint(20, 80)
        results = simulator.simulate_allocation(filename, size)
        
        if any(r.success for r in results.values()):
            files.append(filename)
            print(f"Allocated: {filename} ({size} blocks)")
    
    print(f"\nTotal files allocated: {len(files)}")
    
    # Deallocate some files to create holes
    print("\nDeallocating some files to create fragmentation...")
    files_to_remove = random.sample(files, len(files) // 2)
    
    for filename in files_to_remove:
        for allocator in simulator.allocators.values():
            allocator.deallocate(filename)
        print(f"Deallocated: {filename}")
    
    # Try to allocate a large file
    print("\nAttempting to allocate large file (200 blocks)...")
    results = simulator.simulate_allocation("large_file.dat", 200)
    
    for method, result in results.items():
        if result.success:
            print(f"{method.value.capitalize()}: SUCCESS")
        else:
            print(f"{method.value.capitalize()}: FAILED - {result.message}")
    
    # Show fragmentation statistics
    print("\n" + analyzer.generate_performance_report())


def demo_utilization_comparison():
    """Demonstrate utilization comparison"""
    print("\n" + "="*80)
    print("DEMO 4: Utilization Comparison")
    print("="*80 + "\n")
    
    simulator = AllocationSimulator(disk_size=500)
    analyzer = AllocationAnalyzer(simulator)
    
    # Allocate files until disk is nearly full
    print("Filling disk with files...")
    print("-" * 80)
    
    file_num = 1
    total_allocated = 0
    
    while total_allocated < 450:  # Leave some space
        filename = f"data{file_num}.dat"
        size = random.randint(10, 50)
        
        results = simulator.simulate_allocation(filename, size)
        
        # Check if at least one method succeeded
        if any(r.success for r in results.values()):
            total_allocated += size
            file_num += 1
            if file_num % 10 == 0:
                print(f"Allocated {file_num-1} files, total blocks: {total_allocated}")
        else:
            break
    
    print(f"\nTotal files allocated: {file_num - 1}")
    print(f"Total blocks allocated: {total_allocated}")
    
    # Generate comparison
    print("\n" + simulator.compare_methods())
    
    # Generate visualization
    try:
        analyzer.plot_comparison("utilization_comparison.png")
        print("\nComparison plot saved to 'utilization_comparison.png'")
    except Exception as e:
        print(f"\nNote: Could not generate plot ({e})")
        print("Install matplotlib to enable plotting: pip install matplotlib")


def interactive_demo():
    """Interactive demonstration"""
    print("\n" + "="*80)
    print("INTERACTIVE DEMO: File Allocation Simulator")
    print("="*80 + "\n")
    
    simulator = AllocationSimulator(disk_size=1000)
    analyzer = AllocationAnalyzer(simulator)
    
    while True:
        print("\nOptions:")
        print("1. Allocate a file")
        print("2. Deallocate a file")
        print("3. Show statistics")
        print("4. Compare methods")
        print("5. Access a file block")
        print("6. Exit")
        
        choice = input("\nEnter choice (1-6): ").strip()
        
        if choice == "1":
            filename = input("Enter filename: ").strip()
            try:
                size = int(input("Enter size (blocks): ").strip())
                results = simulator.simulate_allocation(filename, size)
                print("\nAllocation Results:")
                for method, result in results.items():
                    status = "SUCCESS" if result.success else "FAILED"
                    print(f"  {method.value}: {status}")
                    if result.success:
                        print(f"    Start block: {result.file.start_block}")
                        print(f"    Fragmentation: {result.fragmentation:.2f}%")
            except ValueError:
                print("Invalid size")
                
        elif choice == "2":
            filename = input("Enter filename to deallocate: ").strip()
            success = False
            for allocator in simulator.allocators.values():
                if allocator.deallocate(filename):
                    success = True
            if success:
                print(f"File '{filename}' deallocated")
            else:
                print(f"File '{filename}' not found")
                
        elif choice == "3":
            print("\n" + simulator.compare_methods())
            
        elif choice == "4":
            print("\n" + analyzer.generate_performance_report())
            
        elif choice == "5":
            filename = input("Enter filename: ").strip()
            try:
                block = int(input("Enter block number: ").strip())
                results = simulator.simulate_access(filename, block)
                print("\nAccess Results:")
                for method, (success, time) in results.items():
                    if success:
                        print(f"  {method.value}: {time*1000:.3f} ms")
                    else:
                        print(f"  {method.value}: File/block not found")
            except ValueError:
                print("Invalid block number")
                
        elif choice == "6":
            break
        else:
            print("Invalid choice")


def main():
    """Main function"""
    print("="*80)
    print("FILE ALLOCATION METHOD SIMULATOR")
    print("="*80)
    print("\nThis simulator demonstrates three file allocation methods:")
    print("  1. Contiguous Allocation")
    print("  2. Linked Allocation")
    print("  3. Indexed Allocation")
    
    print("\nRunning demonstrations...")
    
    # Run all demos
    demo_basic_allocation()
    demo_access_time_comparison()
    demo_fragmentation_analysis()
    demo_utilization_comparison()
    
    # Ask if user wants interactive demo
    print("\n" + "="*80)
    response = input("\nWould you like to run interactive demo? (y/n): ").strip().lower()
    if response == 'y':
        interactive_demo()
    
    print("\n" + "="*80)
    print("Simulation complete!")
    print("="*80)


if __name__ == "__main__":
    main()
