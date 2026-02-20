"""
File Allocation Method Simulator
Implements and compares contiguous, linked, and indexed file allocation techniques.
"""

from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass
from enum import Enum
import random
import time


class AllocationMethod(Enum):
    """File allocation methods"""
    CONTIGUOUS = "contiguous"
    LINKED = "linked"
    INDEXED = "indexed"


@dataclass
class File:
    """Represents a file in the system"""
    name: str
    size: int  # Size in blocks
    start_block: Optional[int] = None
    blocks: List[int] = None  # List of allocated blocks
    
    def __post_init__(self):
        if self.blocks is None:
            self.blocks = []


@dataclass
class AllocationResult:
    """Result of file allocation operation"""
    success: bool
    file: Optional[File] = None
    message: str = ""
    access_time: float = 0.0  # Time to access the file
    fragmentation: float = 0.0  # Fragmentation percentage


class BaseAllocator:
    """Base class for file allocation methods"""
    
    def __init__(self, disk_size: int, block_size: int = 1):
        """
        Initialize allocator
        
        Args:
            disk_size: Total number of blocks in disk
            block_size: Size of each block (for display purposes)
        """
        self.disk_size = disk_size
        self.block_size = block_size
        self.disk = [False] * disk_size  # False = free, True = allocated
        self.files: Dict[str, File] = {}
        self.allocated_blocks = 0
        
    def allocate(self, filename: str, size: int) -> AllocationResult:
        """Allocate space for a file"""
        raise NotImplementedError
        
    def deallocate(self, filename: str) -> bool:
        """Deallocate space for a file"""
        if filename not in self.files:
            return False
            
        file = self.files[filename]
        for block in file.blocks:
            self.disk[block] = False
            self.allocated_blocks -= 1
            
        del self.files[filename]
        return True
        
    def access_file(self, filename: str, block_number: int) -> Tuple[bool, float]:
        """
        Access a specific block of a file
        
        Returns:
            (success, access_time)
        """
        if filename not in self.files:
            return False, 0.0
            
        file = self.files[filename]
        if block_number >= len(file.blocks):
            return False, 0.0
            
        # Calculate access time based on allocation method
        access_time = self._calculate_access_time(file, block_number)
        return True, access_time
        
    def _calculate_access_time(self, file: File, block_number: int) -> float:
        """Calculate access time for a block (to be overridden)"""
        raise NotImplementedError
        
    def get_fragmentation(self) -> float:
        """Calculate fragmentation percentage"""
        if self.allocated_blocks == 0:
            return 0.0
            
        # Count gaps between allocated blocks
        gaps = 0
        in_gap = False
        
        for i in range(self.disk_size):
            if not self.disk[i] and self.allocated_blocks > 0:
                if not in_gap:
                    in_gap = True
                    gaps += 1
            else:
                in_gap = False
                
        # Fragmentation = (gaps / allocated_blocks) * 100
        return (gaps / self.allocated_blocks) * 100 if self.allocated_blocks > 0 else 0.0
        
    def get_utilization(self) -> float:
        """Get disk space utilization percentage"""
        return (self.allocated_blocks / self.disk_size) * 100
        
    def get_free_blocks(self) -> List[int]:
        """Get list of free block indices"""
        return [i for i in range(self.disk_size) if not self.disk[i]]


class ContiguousAllocator(BaseAllocator):
    """Contiguous file allocation method"""
    
    def allocate(self, filename: str, size: int) -> AllocationResult:
        """Allocate contiguous blocks for a file"""
        if filename in self.files:
            return AllocationResult(False, message=f"File '{filename}' already exists")
            
        if size <= 0:
            return AllocationResult(False, message="File size must be positive")
            
        # Find first fit contiguous space
        start = self._find_contiguous_space(size)
        
        if start == -1:
            return AllocationResult(False, message=f"Insufficient contiguous space for file '{filename}'")
            
        # Allocate blocks
        file = File(filename, size, start_block=start)
        for i in range(size):
            block = start + i
            self.disk[block] = True
            file.blocks.append(block)
            self.allocated_blocks += 1
            
        self.files[filename] = file
        
        access_time = self._calculate_access_time(file, 0)
        fragmentation = self.get_fragmentation()
        
        return AllocationResult(
            True, 
            file=file, 
            message=f"File '{filename}' allocated at block {start}",
            access_time=access_time,
            fragmentation=fragmentation
        )
        
    def _find_contiguous_space(self, size: int) -> int:
        """Find first contiguous space of given size"""
        consecutive_free = 0
        start = -1
        
        for i in range(self.disk_size):
            if not self.disk[i]:
                if consecutive_free == 0:
                    start = i
                consecutive_free += 1
                if consecutive_free >= size:
                    return start
            else:
                consecutive_free = 0
                start = -1
                
        return -1
        
    def _calculate_access_time(self, file: File, block_number: int) -> float:
        """Calculate access time - direct access for contiguous"""
        # Direct access: O(1) - just calculate offset
        # Simulate with small constant time
        return 0.001 * (1 + block_number)  # Slight overhead for block offset


class LinkedAllocator(BaseAllocator):
    """Linked file allocation method"""
    
    def __init__(self, disk_size: int, block_size: int = 1):
        super().__init__(disk_size, block_size)
        self.pointers = {}  # block -> next_block mapping
        
    def allocate(self, filename: str, size: int) -> AllocationResult:
        """Allocate linked blocks for a file"""
        if filename in self.files:
            return AllocationResult(False, message=f"File '{filename}' already exists")
            
        if size <= 0:
            return AllocationResult(False, message="File size must be positive")
            
        free_blocks = self.get_free_blocks()
        if len(free_blocks) < size:
            return AllocationResult(False, message=f"Insufficient free space for file '{filename}'")
            
        # Allocate blocks (randomly scattered)
        file = File(filename, size)
        allocated = []
        
        for i in range(size):
            # Pick a random free block
            block = random.choice(free_blocks)
            free_blocks.remove(block)
            self.disk[block] = True
            allocated.append(block)
            self.allocated_blocks += 1
            
        # Link blocks together
        for i in range(len(allocated) - 1):
            self.pointers[allocated[i]] = allocated[i + 1]
        self.pointers[allocated[-1]] = -1  # End of file
        
        file.start_block = allocated[0]
        file.blocks = allocated
        
        self.files[filename] = file
        
        access_time = self._calculate_access_time(file, size - 1)  # Worst case
        fragmentation = self.get_fragmentation()
        
        return AllocationResult(
            True,
            file=file,
            message=f"File '{filename}' allocated starting at block {allocated[0]}",
            access_time=access_time,
            fragmentation=fragmentation
        )
        
    def deallocate(self, filename: str) -> bool:
        """Deallocate linked blocks"""
        if filename not in self.files:
            return False
            
        file = self.files[filename]
        for block in file.blocks:
            self.disk[block] = False
            if block in self.pointers:
                del self.pointers[block]
            self.allocated_blocks -= 1
            
        del self.files[filename]
        return True
        
    def _calculate_access_time(self, file: File, block_number: int) -> float:
        """Calculate access time - sequential traversal for linked"""
        # Sequential access: O(n) - must traverse from start
        # Simulate traversal time
        return 0.001 * (block_number + 1)  # Time proportional to block number


class IndexedAllocator(BaseAllocator):
    """Indexed file allocation method"""
    
    def __init__(self, disk_size: int, block_size: int = 1):
        super().__init__(disk_size, block_size)
        self.index_blocks: Dict[str, int] = {}  # filename -> index_block
        
    def allocate(self, filename: str, size: int) -> AllocationResult:
        """Allocate indexed blocks for a file"""
        if filename in self.files:
            return AllocationResult(False, message=f"File '{filename}' already exists")
            
        if size <= 0:
            return AllocationResult(False, message="File size must be positive")
            
        free_blocks = self.get_free_blocks()
        if len(free_blocks) < size + 1:  # +1 for index block
            return AllocationResult(False, message=f"Insufficient free space for file '{filename}'")
            
        # Allocate index block
        index_block = free_blocks.pop(0)
        self.disk[index_block] = True
        self.allocated_blocks += 1
        
        # Allocate data blocks
        file = File(filename, size)
        data_blocks = []
        
        for i in range(size):
            block = free_blocks.pop(0)
            self.disk[block] = True
            data_blocks.append(block)
            self.allocated_blocks += 1
            
        file.start_block = index_block
        file.blocks = data_blocks
        
        self.files[filename] = file
        self.index_blocks[filename] = index_block
        
        access_time = self._calculate_access_time(file, size - 1)  # Worst case
        fragmentation = self.get_fragmentation()
        
        return AllocationResult(
            True,
            file=file,
            message=f"File '{filename}' allocated with index block {index_block}",
            access_time=access_time,
            fragmentation=fragmentation
        )
        
    def deallocate(self, filename: str) -> bool:
        """Deallocate indexed blocks"""
        if filename not in self.files:
            return False
            
        file = self.files[filename]
        
        # Deallocate index block
        if filename in self.index_blocks:
            index_block = self.index_blocks[filename]
            self.disk[index_block] = False
            self.allocated_blocks -= 1
            del self.index_blocks[filename]
        
        # Deallocate data blocks
        for block in file.blocks:
            self.disk[block] = False
            self.allocated_blocks -= 1
            
        del self.files[filename]
        return True
        
    def _calculate_access_time(self, file: File, block_number: int) -> float:
        """Calculate access time - two accesses for indexed"""
        # Indexed access: O(1) - read index block, then data block
        # Simulate: index read + data read
        return 0.001 * 2  # Constant time (index + data block access)


class AllocationSimulator:
    """Simulator for comparing file allocation methods"""
    
    def __init__(self, disk_size: int = 1000, block_size: int = 1):
        """
        Initialize simulator
        
        Args:
            disk_size: Total number of blocks in disk
            block_size: Size of each block
        """
        self.disk_size = disk_size
        self.block_size = block_size
        self.allocators = {
            AllocationMethod.CONTIGUOUS: ContiguousAllocator(disk_size, block_size),
            AllocationMethod.LINKED: LinkedAllocator(disk_size, block_size),
            AllocationMethod.INDEXED: IndexedAllocator(disk_size, block_size)
        }
        
    def simulate_allocation(self, filename: str, size: int) -> Dict[AllocationMethod, AllocationResult]:
        """Simulate file allocation across all methods"""
        results = {}
        
        for method, allocator in self.allocators.items():
            try:
                result = allocator.allocate(filename, size)
                results[method] = result
            except Exception as e:
                results[method] = AllocationResult(False, message=str(e))
                
        return results
        
    def simulate_access(self, filename: str, block_number: int) -> Dict[AllocationMethod, Tuple[bool, float]]:
        """Simulate file access across all methods"""
        results = {}
        
        for method, allocator in self.allocators.items():
            success, access_time = allocator.access_file(filename, block_number)
            results[method] = (success, access_time)
            
        return results
        
    def get_statistics(self) -> Dict[AllocationMethod, Dict]:
        """Get statistics for all allocation methods"""
        stats = {}
        
        for method, allocator in self.allocators.items():
            stats[method] = {
                'utilization': allocator.get_utilization(),
                'fragmentation': allocator.get_fragmentation(),
                'allocated_blocks': allocator.allocated_blocks,
                'free_blocks': len(allocator.get_free_blocks()),
                'file_count': len(allocator.files)
            }
            
        return stats
        
    def compare_methods(self) -> str:
        """Generate comparison report"""
        stats = self.get_statistics()
        report = []
        report.append("=" * 80)
        report.append("FILE ALLOCATION METHODS COMPARISON")
        report.append("=" * 80)
        report.append("")
        
        for method in AllocationMethod:
            allocator = self.allocators[method]
            stat = stats[method]
            
            report.append(f"{method.value.upper()} ALLOCATION:")
            report.append(f"  Disk Utilization: {stat['utilization']:.2f}%")
            report.append(f"  Fragmentation: {stat['fragmentation']:.2f}%")
            report.append(f"  Allocated Blocks: {stat['allocated_blocks']}")
            report.append(f"  Free Blocks: {stat['free_blocks']}")
            report.append(f"  Number of Files: {stat['file_count']}")
            report.append("")
            
        # Access time comparison (if files exist)
        report.append("ACCESS TIME COMPARISON:")
        report.append("-" * 80)
        
        # Get files from first allocator that has files
        sample_files = None
        for allocator in self.allocators.values():
            if allocator.files:
                sample_files = list(allocator.files.keys())
                break
                
        if sample_files:
            for filename in sample_files[:3]:  # Compare first 3 files
                report.append(f"\nFile: {filename}")
                for method, allocator in self.allocators.items():
                    if filename in allocator.files:
                        file = allocator.files[filename]
                        # Calculate average access time
                        avg_time = sum(
                            allocator._calculate_access_time(file, i) 
                            for i in range(len(file.blocks))
                        ) / len(file.blocks) if file.blocks else 0
                        report.append(f"  {method.value.capitalize()}: {avg_time*1000:.3f} ms (avg)")
        else:
            report.append("  No files allocated yet")
            
        report.append("")
        report.append("=" * 80)
        
        return "\n".join(report)
        
    def reset(self):
        """Reset all allocators"""
        self.allocators = {
            AllocationMethod.CONTIGUOUS: ContiguousAllocator(self.disk_size, self.block_size),
            AllocationMethod.LINKED: LinkedAllocator(self.disk_size, self.block_size),
            AllocationMethod.INDEXED: IndexedAllocator(self.disk_size, self.block_size)
        }
