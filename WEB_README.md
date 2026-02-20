# Web Application - File Allocation Simulator

## Quick Start

### Option 1: Run with automatic dependency installation
```bash
python run_web.py
```

### Option 2: Manual setup
```bash
# Install dependencies
pip install flask flask-cors

# Run the application
python app.py
```

### Option 3: Install all dependencies
```bash
pip install -r requirements.txt
python app.py
```

## Access the Application

Once the server is running, open your web browser and navigate to:

**http://localhost:5000**

## Features

The web interface provides:

1. **Control Panel**
   - Initialize simulator with custom disk size
   - Allocate files with custom names and sizes
   - Reset simulator

2. **Real-time Statistics**
   - Disk utilization for each method
   - Fragmentation percentages
   - File counts
   - Auto-refresh capability

3. **File Management**
   - View all allocated files
   - Deallocate files with one click
   - See file sizes and block allocations

4. **Access Time Testing**
   - Test access times for specific file blocks
   - Compare access times across all three methods

5. **Visual Charts**
   - Interactive bar charts comparing:
     - Utilization
     - Fragmentation
     - Efficiency

6. **Detailed Comparison Table**
   - Side-by-side comparison of all metrics
   - Easy to read format

## API Endpoints

The web application exposes the following REST API endpoints:

- `POST /api/init` - Initialize simulator
- `POST /api/allocate` - Allocate a file
- `POST /api/deallocate` - Deallocate a file
- `POST /api/access` - Test file access time
- `GET /api/statistics` - Get current statistics
- `GET /api/compare` - Get comparison report
- `POST /api/reset` - Reset simulator

## Troubleshooting

### Port Already in Use
If port 5000 is already in use, you can change it in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change port number
```

### CORS Errors
The application includes Flask-CORS to handle cross-origin requests. If you encounter CORS errors, make sure `flask-cors` is installed.

### Browser Compatibility
The application uses modern JavaScript and CSS. Works best with:
- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)

## Development

To modify the web interface, edit:
- `templates/index.html` - Frontend HTML/CSS/JavaScript
- `app.py` - Backend Flask routes and API

The application uses Chart.js (loaded from CDN) for visualizations.
