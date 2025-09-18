/**
 * Object Detection Dashboard for GarudraNetra
 * Displays all detected objects with telemetry correlation
 */

// Dashboard state
let detectedObjects = [];
let dashboardFilters = {
    class: 'all',
    timeRange: '24h',
    showMap: true
};

// Initialize dashboard
function initObjectDashboard() {
    console.log('🎯 Initializing Object Detection Dashboard');
    
    // Create dashboard container if it doesn't exist
    let dashboardContainer = document.getElementById('object-dashboard');
    if (!dashboardContainer) {
        dashboardContainer = document.createElement('div');
        dashboardContainer.id = 'object-dashboard';
        dashboardContainer.className = 'card';
        dashboardContainer.style.display = 'none'; // Hidden by default
        
        // Insert after telemetry section
        const telemetrySection = document.querySelector('.card');
        if (telemetrySection && telemetrySection.nextSibling) {
            telemetrySection.parentNode.insertBefore(dashboardContainer, telemetrySection.nextSibling);
        } else {
            document.querySelector('.container').appendChild(dashboardContainer);
        }
    }
    
    renderDashboard();
    loadDetectedObjects();
}

function renderDashboard() {
    const container = document.getElementById('object-dashboard');
    container.innerHTML = `
        <div class="card-header collapsible" id="object-dashboard-header">
            <h2><i class="fas fa-map-marked-alt"></i> Object Detection Dashboard <i class="fas fa-chevron-down collapse-icon"></i></h2>
            <div class="dashboard-stats" id="dashboard-stats"></div>
        </div>
        <div class="collapsible-content" id="object-dashboard-content">
            <!-- Filters -->
            <div class="dashboard-filters">
                <div class="filter-group">
                    <label>Object Class:</label>
                    <select id="class-filter" onchange="updateDashboardFilter('class', this.value)">
                        <option value="all">All Objects</option>
                    </select>
                </div>
                <div class="filter-group">
                    <label>Time Range:</label>
                    <select id="time-filter" onchange="updateDashboardFilter('timeRange', this.value)">
                        <option value="1h">Last Hour</option>
                        <option value="6h">Last 6 Hours</option>
                        <option value="24h" selected>Last 24 Hours</option>
                        <option value="7d">Last 7 Days</option>
                        <option value="all">All Time</option>
                    </select>
                </div>
                <div class="filter-group">
                    <button onclick="exportDetections('csv')" class="btn-small">
                        <i class="fas fa-download"></i> Export CSV
                    </button>
                    <button onclick="exportDetections('kml')" class="btn-small">
                        <i class="fas fa-globe"></i> Export KML
                    </button>
                    <button onclick="refreshDashboard()" class="btn-small">
                        <i class="fas fa-refresh"></i> Refresh
                    </button>
                </div>
            </div>
            
            <!-- Object List -->
            <div class="objects-container">
                <div class="objects-header">
                    <h3>Detected Objects</h3>
                    <div class="objects-count" id="objects-count">Loading...</div>
                </div>
                <div class="objects-list" id="objects-list">
                    <div class="loading">Loading detected objects...</div>
                </div>
            </div>
            
            <!-- Map placeholder -->
            <div class="map-container" id="map-container" style="display: none;">
                <h3>Detection Map</h3>
                <div id="detection-map" style="height: 400px; background: #f0f0f0; border: 1px solid #ccc; border-radius: 5px; display: flex; align-items: center; justify-content: center; color: #666;">
                    Map visualization will be implemented here<br>
                    <small>Shows GPS locations of detected objects</small>
                </div>
            </div>
        </div>
    `;
    
    // Make dashboard collapsible
    const header = document.getElementById('object-dashboard-header');
    const content = document.getElementById('object-dashboard-content');
    header.addEventListener('click', function() {
        const isCollapsed = content.style.display === 'none';
        if (isCollapsed) {
            content.style.display = 'block';
            header.classList.remove('collapsed');
            container.style.display = 'block';
        } else {
            content.style.display = 'none';
            header.classList.add('collapsed');
        }
    });
}

function loadDetectedObjects() {
    console.log('📡 Loading detected objects from server');
    
    fetch('/api/objects?limit=100')
        .then(response => response.json())
        .then(data => {
            detectedObjects = data.detections || [];
            updateDashboardDisplay();
            updateClassFilter();
            console.log(`📊 Loaded ${detectedObjects.length} detected objects`);
        })
        .catch(error => {
            console.error('Error loading detected objects:', error);
            document.getElementById('objects-list').innerHTML = 
                '<div class="error">Failed to load detected objects</div>';
        });
}

function updateDashboardDisplay() {
    const filteredObjects = filterObjects();
    
    // Update stats
    updateDashboardStats(filteredObjects);
    
    // Update objects list
    renderObjectsList(filteredObjects);
    
    // Update count
    document.getElementById('objects-count').textContent = 
        `${filteredObjects.length} objects`;
}

function filterObjects() {
    let filtered = [...detectedObjects];
    
    // Filter by class
    if (dashboardFilters.class !== 'all') {
        filtered = filtered.filter(obj => 
            obj.object.class.toLowerCase() === dashboardFilters.class.toLowerCase());
    }
    
    // Filter by time range
    if (dashboardFilters.timeRange !== 'all') {
        const now = Date.now();
        const timeRanges = {
            '1h': 60 * 60 * 1000,
            '6h': 6 * 60 * 60 * 1000,
            '24h': 24 * 60 * 60 * 1000,
            '7d': 7 * 24 * 60 * 60 * 1000
        };
        
        const cutoff = now - timeRanges[dashboardFilters.timeRange];
        filtered = filtered.filter(obj => obj.timestamp >= cutoff);
    }
    
    return filtered;
}

function updateClassFilter() {
    const select = document.getElementById('class-filter');
    const classes = [...new Set(detectedObjects.map(obj => obj.object.class))].sort();
    
    // Clear existing options except "All Objects"
    select.innerHTML = '<option value="all">All Objects</option>';
    
    // Add class options
    classes.forEach(className => {
        const option = document.createElement('option');
        option.value = className;
        option.textContent = className;
        select.appendChild(option);
    });
}

function updateDashboardStats(objects) {
    const stats = document.getElementById('dashboard-stats');
    
    const totalObjects = objects.length;
    const withGPS = objects.filter(obj => obj.location.latitude && obj.location.longitude).length;
    const classes = [...new Set(objects.map(obj => obj.object.class))].length;
    
    stats.innerHTML = `
        <span class="stat-item">📊 ${totalObjects} detected</span>
        <span class="stat-item">📍 ${withGPS} with GPS</span>
        <span class="stat-item">🏷️ ${classes} classes</span>
    `;
}

function renderObjectsList(objects) {
    const container = document.getElementById('objects-list');
    
    if (objects.length === 0) {
        container.innerHTML = '<div class="no-objects">No objects found matching current filters</div>';
        return;
    }
    
    const listHTML = objects.map(obj => {
        const hasGPS = obj.location.latitude && obj.location.longitude;
        const gpsText = hasGPS ? 
            `${obj.location.latitude.toFixed(6)}, ${obj.location.longitude.toFixed(6)}` : 
            'No GPS data';
            
        const batteryClass = obj.system.battery_pct < 30 ? 'battery-low' : 
                           obj.system.battery_pct < 50 ? 'battery-medium' : 'battery-good';
        
        return `
            <div class="object-item ${hasGPS ? 'has-gps' : 'no-gps'}">
                <div class="object-header">
                    <div class="object-class">${obj.object.class}</div>
                    <div class="object-confidence">${(obj.object.confidence * 100).toFixed(1)}%</div>
                    <div class="object-time">${new Date(obj.timestamp).toLocaleString()}</div>
                </div>
                <div class="object-details">
                    <div class="detail-group">
                        <div class="detail-label">📍 Location:</div>
                        <div class="detail-value ${hasGPS ? 'has-data' : 'no-data'}">${gpsText}</div>
                    </div>
                    ${obj.location.altitude ? `
                    <div class="detail-group">
                        <div class="detail-label">⬆️ Altitude:</div>
                        <div class="detail-value">${obj.location.altitude}m</div>
                    </div>` : ''}
                    ${obj.flight.heading !== null ? `
                    <div class="detail-group">
                        <div class="detail-label">🧭 Heading:</div>
                        <div class="detail-value">${obj.flight.heading}°</div>
                    </div>` : ''}
                    ${obj.flight.flight_mode ? `
                    <div class="detail-group">
                        <div class="detail-label">✈️ Mode:</div>
                        <div class="detail-value">${obj.flight.flight_mode}</div>
                    </div>` : ''}
                    ${obj.system.battery_pct !== null ? `
                    <div class="detail-group">
                        <div class="detail-label">🔋 Battery:</div>
                        <div class="detail-value ${batteryClass}">${obj.system.battery_pct}%</div>
                    </div>` : ''}
                </div>
            </div>
        `;
    }).join('');
    
    container.innerHTML = listHTML;
}

function updateDashboardFilter(filterType, value) {
    dashboardFilters[filterType] = value;
    updateDashboardDisplay();
    console.log(`🔍 Applied filter: ${filterType} = ${value}`);
}

function refreshDashboard() {
    console.log('🔄 Refreshing object dashboard');
    loadDetectedObjects();
}

function exportDetections(format) {
    console.log(`📥 Exporting detections as ${format}`);
    
    const url = `/api/objects/export?format=${format}`;
    const link = document.createElement('a');
    link.href = url;
    link.download = `garudranetra_detections.${format}`;
    link.click();
}

function handleNewDetection(detectionData) {
    /**
     * Handle new detection from WebSocket
     */
    if (detectionData && detectionData.id) {
        // Add to beginning of array (most recent first)
        detectedObjects.unshift(detectionData);
        
        // Keep only last 100 for performance
        if (detectedObjects.length > 100) {
            detectedObjects = detectedObjects.slice(0, 100);
        }
        
        // Update display
        updateDashboardDisplay();
        updateClassFilter();
        
        // Show notification
        showDetectionNotification(detectionData);
        
        console.log(`🎯 New object tracked: ${detectionData.object.class} at ${detectionData.location.latitude}, ${detectionData.location.longitude}`);
    }
}

function showDetectionNotification(detection) {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = 'detection-notification';
    notification.innerHTML = `
        <div class="notification-content">
            <strong>🎯 New Detection!</strong><br>
            ${detection.object.class} (${(detection.object.confidence * 100).toFixed(1)}%)
            ${detection.location.latitude ? `<br>📍 ${detection.location.latitude.toFixed(4)}, ${detection.location.longitude.toFixed(4)}` : ''}
        </div>
    `;
    
    document.body.appendChild(notification);
    
    // Auto-remove after 5 seconds
    setTimeout(() => {
        if (notification.parentNode) {
            notification.parentNode.removeChild(notification);
        }
    }, 5000);
}

// CSS Styles for dashboard
function addDashboardStyles() {
    const style = document.createElement('style');
    style.textContent = `
        .dashboard-filters {
            display: flex;
            gap: 20px;
            margin-bottom: 20px;
            padding: 15px;
            background: #2a2a2a;
            border-radius: 5px;
            flex-wrap: wrap;
        }
        
        .filter-group {
            display: flex;
            flex-direction: column;
            gap: 5px;
        }
        
        .filter-group label {
            color: #ccc;
            font-size: 12px;
            font-weight: 500;
        }
        
        .filter-group select, .btn-small {
            padding: 5px 10px;
            border: 1px solid #555;
            background: #1a1a1a;
            color: #fff;
            border-radius: 3px;
            font-size: 12px;
        }
        
        .btn-small {
            cursor: pointer;
            transition: background 0.3s;
            text-decoration: none;
            border: none;
        }
        
        .btn-small:hover {
            background: #333;
        }
        
        .dashboard-stats {
            display: flex;
            gap: 15px;
            margin-left: auto;
        }
        
        .stat-item {
            color: #4CAF50;
            font-size: 12px;
            background: #1a1a1a;
            padding: 4px 8px;
            border-radius: 3px;
        }
        
        .objects-container {
            margin-bottom: 20px;
        }
        
        .objects-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 15px;
        }
        
        .objects-header h3 {
            margin: 0;
            color: #fff;
            font-size: 16px;
        }
        
        .objects-count {
            color: #888;
            font-size: 12px;
        }
        
        .objects-list {
            max-height: 400px;
            overflow-y: auto;
            border: 1px solid #444;
            border-radius: 5px;
        }
        
        .object-item {
            padding: 15px;
            border-bottom: 1px solid #333;
            background: #2a2a2a;
        }
        
        .object-item:last-child {
            border-bottom: none;
        }
        
        .object-item.has-gps {
            border-left: 3px solid #4CAF50;
        }
        
        .object-item.no-gps {
            border-left: 3px solid #FF9800;
        }
        
        .object-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 10px;
        }
        
        .object-class {
            font-weight: bold;
            color: #4CAF50;
            font-size: 14px;
        }
        
        .object-confidence {
            color: #2196F3;
            font-size: 12px;
            background: #1a1a1a;
            padding: 2px 6px;
            border-radius: 3px;
        }
        
        .object-time {
            color: #888;
            font-size: 11px;
        }
        
        .object-details {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 10px;
        }
        
        .detail-group {
            display: flex;
            justify-content: space-between;
        }
        
        .detail-label {
            color: #ccc;
            font-size: 11px;
        }
        
        .detail-value {
            color: #fff;
            font-size: 11px;
            font-weight: 500;
        }
        
        .detail-value.has-data {
            color: #4CAF50;
        }
        
        .detail-value.no-data {
            color: #666;
        }
        
        .battery-good { color: #4CAF50; }
        .battery-medium { color: #FF9800; }
        .battery-low { color: #F44336; }
        
        .detection-notification {
            position: fixed;
            top: 20px;
            right: 20px;
            background: #2a2a2a;
            border: 1px solid #4CAF50;
            border-radius: 5px;
            padding: 15px;
            color: #fff;
            z-index: 1000;
            max-width: 300px;
            animation: slideIn 0.3s ease-out;
        }
        
        @keyframes slideIn {
            from { transform: translateX(100%); opacity: 0; }
            to { transform: translateX(0); opacity: 1; }
        }
        
        .loading, .error, .no-objects {
            text-align: center;
            padding: 40px;
            color: #888;
            font-style: italic;
        }
        
        .error {
            color: #F44336;
        }
    `;
    document.head.appendChild(style);
}

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    addDashboardStyles();
    // Dashboard will be initialized when socket connects
});

// Export functions for global use
window.initObjectDashboard = initObjectDashboard;
window.handleNewDetection = handleNewDetection;
window.updateDashboardFilter = updateDashboardFilter;
window.refreshDashboard = refreshDashboard;
window.exportDetections = exportDetections;