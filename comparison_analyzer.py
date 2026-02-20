"""
Comparison and Analysis Module for File Allocation Methods
Provides detailed analysis and visualization of allocation method performance
"""

from file_allocation_simulator import (
    AllocationSimulator, AllocationMethod, AllocationResult
)
from typing import List, Dict

# Optional imports for visualization
try:
    import matplotlib.pyplot as plt
    import numpy as np
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False


class AllocationAnalyzer:
    """Analyzer for file allocation methods"""
    
    def __init__(self, simulator: AllocationSimulator):
        self.simulator = simulator
        
    def analyze_utilization(self) -> Dict[str, any]:
        """Analyze disk space utilization"""
        stats = self.simulator.get_statistics()
        
        analysis = {
            'methods': [],
            'utilization': [],
            'fragmentation': [],
            'efficiency': []
        }
        
        for method in AllocationMethod:
            stat = stats[method]
            analysis['methods'].append(method.value)
            analysis['utilization'].append(stat['utilization'])
            analysis['fragmentation'].append(stat['fragmentation'])
            # Efficiency = utilization - fragmentation (higher is better)
            analysis['efficiency'].append(stat['utilization'] - stat['fragmentation'])
            
        return analysis
        
    def analyze_access_times(self, filename: str) -> Dict[str, List[float]]:
        """Analyze access times for a specific file"""
        times = {}
        
        for method, allocator in self.simulator.allocators.items():
            if filename in allocator.files:
                file = allocator.files[filename]
                block_times = []
                
                for i in range(len(file.blocks)):
                    _, access_time = allocator.access_file(filename, i)
                    block_times.append(access_time * 1000)  # Convert to ms
                    
                times[method.value] = block_times
                
        return times
        
    def compare_allocation_results(self, results: Dict[AllocationMethod, AllocationResult]) -> str:
        """Generate detailed comparison of allocation results"""
        report = []
        report.append("ALLOCATION RESULTS COMPARISON")
        report.append("=" * 80)
        report.append("")
        
        for method, result in results.items():
            report.append(f"{method.value.upper()}:")
            if result.success:
                report.append(f"  Status: SUCCESS")
                report.append(f"  Start Block: {result.file.start_block}")
                report.append(f"  Blocks Allocated: {len(result.file.blocks)}")
                report.append(f"  Access Time: {result.access_time*1000:.3f} ms")
                report.append(f"  Fragmentation: {result.fragmentation:.2f}%")
            else:
                report.append(f"  Status: FAILED")
                report.append(f"  Reason: {result.message}")
            report.append("")
            
        return "\n".join(report)
        
    def generate_performance_report(self) -> str:
        """Generate comprehensive performance report"""
        stats = self.simulator.get_statistics()
        report = []
        
        report.append("=" * 80)
        report.append("PERFORMANCE ANALYSIS REPORT")
        report.append("=" * 80)
        report.append("")
        
        # Utilization Analysis
        report.append("1. DISK SPACE UTILIZATION:")
        report.append("-" * 80)
        for method in AllocationMethod:
            stat = stats[method]
            report.append(f"  {method.value.capitalize()}:")
            report.append(f"    Utilization: {stat['utilization']:.2f}%")
            report.append(f"    Fragmentation: {stat['fragmentation']:.2f}%")
            report.append(f"    Efficiency: {stat['utilization'] - stat['fragmentation']:.2f}%")
        report.append("")
        
        # File Count Analysis
        report.append("2. FILE MANAGEMENT:")
        report.append("-" * 80)
        for method in AllocationMethod:
            stat = stats[method]
            report.append(f"  {method.value.capitalize()}: {stat['file_count']} files")
        report.append("")
        
        # Access Time Analysis
        report.append("3. ACCESS TIME CHARACTERISTICS:")
        report.append("-" * 80)
        report.append("  Contiguous: O(1) - Direct access via offset calculation")
        report.append("  Linked: O(n) - Sequential traversal from start")
        report.append("  Indexed: O(1) - Two-level access (index + data)")
        report.append("")
        
        # Fragmentation Analysis
        report.append("4. FRAGMENTATION ANALYSIS:")
        report.append("-" * 80)
        frag_values = [stats[m]['fragmentation'] for m in AllocationMethod]
        min_frag = min(frag_values)
        max_frag = max(frag_values)
        
        for method in AllocationMethod:
            frag = stats[method]['fragmentation']
            if frag == min_frag:
                report.append(f"  {method.value.capitalize()}: {frag:.2f}% (BEST)")
            elif frag == max_frag:
                report.append(f"  {method.value.capitalize()}: {frag:.2f}% (WORST)")
            else:
                report.append(f"  {method.value.capitalize()}: {frag:.2f}%")
        report.append("")
        
        # Recommendations
        report.append("5. RECOMMENDATIONS:")
        report.append("-" * 80)
        util_values = {m: stats[m]['utilization'] for m in AllocationMethod}
        frag_values = {m: stats[m]['fragmentation'] for m in AllocationMethod}
        
        best_util = max(util_values, key=util_values.get)
        best_frag = min(frag_values, key=frag_values.get)
        
        report.append(f"  Best Utilization: {best_util.value.capitalize()}")
        report.append(f"  Best Fragmentation: {best_frag.value.capitalize()}")
        report.append("")
        report.append("  Use Cases:")
        report.append("  - Contiguous: Best for sequential access, worst for fragmentation")
        report.append("  - Linked: Best for dynamic growth, no external fragmentation")
        report.append("  - Indexed: Best balance of random access and fragmentation")
        report.append("")
        report.append("=" * 80)
        
        return "\n".join(report)
        
    def plot_comparison(self, save_path: str = None):
        """Create visualization comparing allocation methods"""
        if not HAS_MATPLOTLIB:
            print("matplotlib is not installed. Install it with: pip install matplotlib")
            return
            
        stats = self.simulator.get_statistics()
        
        methods = [m.value for m in AllocationMethod]
        utilization = [stats[m]['utilization'] for m in AllocationMethod]
        fragmentation = [stats[m]['fragmentation'] for m in AllocationMethod]
        efficiency = [stats[m]['utilization'] - stats[m]['fragmentation'] 
                     for m in AllocationMethod]
        
        fig, axes = plt.subplots(1, 3, figsize=(15, 5))
        
        # Utilization comparison
        axes[0].bar(methods, utilization, color=['#3498db', '#2ecc71', '#e74c3c'])
        axes[0].set_title('Disk Space Utilization (%)')
        axes[0].set_ylabel('Percentage')
        axes[0].set_ylim(0, 100)
        axes[0].grid(axis='y', alpha=0.3)
        
        # Fragmentation comparison
        axes[1].bar(methods, fragmentation, color=['#3498db', '#2ecc71', '#e74c3c'])
        axes[1].set_title('Fragmentation (%)')
        axes[1].set_ylabel('Percentage')
        axes[1].grid(axis='y', alpha=0.3)
        
        # Efficiency comparison
        axes[2].bar(methods, efficiency, color=['#3498db', '#2ecc71', '#e74c3c'])
        axes[2].set_title('Efficiency (Utilization - Fragmentation)')
        axes[2].set_ylabel('Percentage')
        axes[2].grid(axis='y', alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Plot saved to {save_path}")
        else:
            plt.show()
            
        plt.close()
        
    def plot_access_times(self, filename: str, save_path: str = None):
        """Plot access times for different blocks of a file"""
        if not HAS_MATPLOTLIB:
            print("matplotlib is not installed. Install it with: pip install matplotlib")
            return
            
        times = self.analyze_access_times(filename)
        
        if not times:
            print(f"No access time data for file '{filename}'")
            return
            
        fig, ax = plt.subplots(figsize=(10, 6))
        
        for method, block_times in times.items():
            blocks = list(range(len(block_times)))
            ax.plot(blocks, block_times, marker='o', label=method.capitalize(), linewidth=2)
            
        ax.set_xlabel('Block Number')
        ax.set_ylabel('Access Time (ms)')
        ax.set_title(f'Access Time Comparison for File: {filename}')
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Plot saved to {save_path}")
        else:
            plt.show()
            
        plt.close()
