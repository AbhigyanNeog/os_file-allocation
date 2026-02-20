"""
Flask web application for File Allocation Simulator
"""

from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
from file_allocation_simulator import AllocationSimulator, AllocationMethod
from comparison_analyzer import AllocationAnalyzer
import json

app = Flask(__name__)
CORS(app)

# Global simulator instance
simulator = None
analyzer = None


def init_simulator(disk_size=1000):
    """Initialize simulator"""
    global simulator, analyzer
    simulator = AllocationSimulator(disk_size=disk_size)
    analyzer = AllocationAnalyzer(simulator)
    return simulator, analyzer


@app.route('/')
def index():
    """Serve the main HTML page"""
    return render_template('index.html')


@app.route('/api/init', methods=['POST'])
def init():
    """Initialize simulator with disk size"""
    global simulator, analyzer
    
    data = request.get_json()
    disk_size = data.get('disk_size', 1000)
    
    simulator, analyzer = init_simulator(disk_size)
    
    return jsonify({
        'success': True,
        'message': f'Simulator initialized with {disk_size} blocks',
        'disk_size': disk_size
    })


@app.route('/api/allocate', methods=['POST'])
def allocate():
    """Allocate a file"""
    global simulator
    
    if simulator is None:
        simulator, analyzer = init_simulator()
    
    data = request.get_json()
    filename = data.get('filename')
    size = data.get('size')
    
    if not filename or not size:
        return jsonify({
            'success': False,
            'message': 'Filename and size are required'
        }), 400
    
    try:
        size = int(size)
        if size <= 0:
            return jsonify({
                'success': False,
                'message': 'Size must be positive'
            }), 400
        
        results = simulator.simulate_allocation(filename, size)
        
        # Format results
        formatted_results = {}
        for method, result in results.items():
            formatted_results[method.value] = {
                'success': result.success,
                'message': result.message,
                'start_block': result.file.start_block if result.success else None,
                'blocks': result.file.blocks if result.success else [],
                'access_time': result.access_time * 1000 if result.success else 0,  # Convert to ms
                'fragmentation': result.fragmentation if result.success else 0
            }
        
        # Get updated statistics
        stats = simulator.get_statistics()
        statistics = {}
        for method in AllocationMethod:
            stat = stats[method]
            statistics[method.value] = {
                'utilization': stat['utilization'],
                'fragmentation': stat['fragmentation'],
                'allocated_blocks': stat['allocated_blocks'],
                'free_blocks': stat['free_blocks'],
                'file_count': stat['file_count']
            }
        
        return jsonify({
            'success': True,
            'results': formatted_results,
            'statistics': statistics
        })
        
    except ValueError:
        return jsonify({
            'success': False,
            'message': 'Size must be a valid integer'
        }), 400
    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500


@app.route('/api/deallocate', methods=['POST'])
def deallocate():
    """Deallocate a file"""
    global simulator
    
    if simulator is None:
        simulator, analyzer = init_simulator()
    
    data = request.get_json()
    filename = data.get('filename')
    
    if not filename:
        return jsonify({
            'success': False,
            'message': 'Filename is required'
        }), 400
    
    success = False
    for allocator in simulator.allocators.values():
        if allocator.deallocate(filename):
            success = True
    
    if not success:
        return jsonify({
            'success': False,
            'message': f'File "{filename}" not found'
        }), 404
    
    # Get updated statistics
    stats = simulator.get_statistics()
    statistics = {}
    for method in AllocationMethod:
        stat = stats[method]
        statistics[method.value] = {
            'utilization': stat['utilization'],
            'fragmentation': stat['fragmentation'],
            'allocated_blocks': stat['allocated_blocks'],
            'free_blocks': stat['free_blocks'],
            'file_count': stat['file_count']
        }
    
    return jsonify({
        'success': True,
        'message': f'File "{filename}" deallocated',
        'statistics': statistics
    })


@app.route('/api/access', methods=['POST'])
def access_file():
    """Access a file block"""
    global simulator
    
    if simulator is None:
        simulator, analyzer = init_simulator()
    
    data = request.get_json()
    filename = data.get('filename')
    block_number = data.get('block_number')
    
    if not filename or block_number is None:
        return jsonify({
            'success': False,
            'message': 'Filename and block_number are required'
        }), 400
    
    try:
        block_number = int(block_number)
        access_results = simulator.simulate_access(filename, block_number)
        
        formatted_results = {}
        for method, (success, access_time) in access_results.items():
            formatted_results[method.value] = {
                'success': success,
                'access_time': access_time * 1000 if success else 0  # Convert to ms
            }
        
        return jsonify({
            'success': True,
            'results': formatted_results
        })
        
    except ValueError:
        return jsonify({
            'success': False,
            'message': 'Block number must be a valid integer'
        }), 400


@app.route('/api/statistics', methods=['GET'])
def get_statistics():
    """Get current statistics"""
    global simulator
    
    if simulator is None:
        simulator, analyzer = init_simulator()
    
    stats = simulator.get_statistics()
    statistics = {}
    for method in AllocationMethod:
        stat = stats[method]
        statistics[method.value] = {
            'utilization': stat['utilization'],
            'fragmentation': stat['fragmentation'],
            'allocated_blocks': stat['allocated_blocks'],
            'free_blocks': stat['free_blocks'],
            'file_count': stat['file_count'],
            'efficiency': stat['utilization'] - stat['fragmentation']
        }
    
    # Get list of files
    files = {}
    for method, allocator in simulator.allocators.items():
        files[method.value] = []
        for filename, file_obj in allocator.files.items():
            files[method.value].append({
                'name': filename,
                'size': file_obj.size,
                'start_block': file_obj.start_block,
                'blocks': file_obj.blocks
            })
    
    return jsonify({
        'success': True,
        'statistics': statistics,
        'files': files
    })


@app.route('/api/compare', methods=['GET'])
def compare():
    """Get comparison report"""
    global simulator, analyzer
    
    if simulator is None:
        simulator, analyzer = init_simulator()
    
    comparison_text = simulator.compare_methods()
    performance_report = analyzer.generate_performance_report()
    
    return jsonify({
        'success': True,
        'comparison': comparison_text,
        'performance_report': performance_report
    })


@app.route('/api/reset', methods=['POST'])
def reset():
    """Reset simulator"""
    global simulator, analyzer
    
    data = request.get_json() if request.is_json else {}
    disk_size = data.get('disk_size', 1000)
    
    simulator, analyzer = init_simulator(disk_size)
    
    return jsonify({
        'success': True,
        'message': 'Simulator reset'
    })


if __name__ == '__main__':
    # Initialize simulator on startup
    init_simulator()
    print("=" * 80)
    print("File Allocation Simulator Web Application")
    print("=" * 80)
    print("\nStarting server...")
    print("Open your browser and navigate to: http://localhost:5000")
    print("\nPress Ctrl+C to stop the server")
    print("=" * 80)
    app.run(debug=True, host='0.0.0.0', port=5000)
