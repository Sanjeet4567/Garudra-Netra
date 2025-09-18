/**
 * Enhanced Telemetry Display Component for GarudraNetra Web Interface
 * Displays comprehensive telemetry data from ground modules
 */

// Telemetry data storage
let telemetryData = {
    flight: {},
    position: {},
    attitude: {},
    power: {},
    system: {},
    communication: {}
};

// Telemetry display elements
let telemetryElements = {};

// Initialize telemetry display
function initTelemetryDisplay() {
    // Create telemetry sections if they don't exist
    const telemetryContainer = document.getElementById('telemetry-container');
    if (!telemetryContainer) {
        console.warn('Telemetry container not found');
        return;
    }

    // Clear existing content
    telemetryContainer.innerHTML = '';

    // Create telemetry sections
    const sections = [
        {
            id: 'flight-data',
            title: 'Flight Data',
            fields: [
                { key: 'flight_mode', label: 'Flight Mode', unit: '' },
                { key: 'system_status', label: 'System Status', unit: '' },
                { key: 'airspeed', label: 'Airspeed', unit: 'm/s' },
                { key: 'groundspeed', label: 'Ground Speed', unit: 'm/s' },
                { key: 'heading', label: 'Heading', unit: '°' },
                { key: 'climb_rate', label: 'Climb Rate', unit: 'm/s' },
                { key: 'throttle', label: 'Throttle', unit: '%' }
            ]
        },
        {
            id: 'position-data',
            title: 'Position & GPS',
            fields: [
                { key: 'lat', label: 'Latitude', unit: '°', precision: 6 },
                { key: 'lon', label: 'Longitude', unit: '°', precision: 6 },
                { key: 'alt', label: 'Altitude', unit: 'm' },
                { key: 'gps_fix_type', label: 'GPS Fix', unit: '' },
                { key: 'satellites_visible', label: 'Satellites', unit: '' },
                { key: 'gps_hdop', label: 'HDOP', unit: '' }
            ]
        },
        {
            id: 'attitude-data',
            title: 'Attitude',
            fields: [
                { key: 'roll', label: 'Roll', unit: '°' },
                { key: 'pitch', label: 'Pitch', unit: '°' },
                { key: 'yaw', label: 'Yaw', unit: '°' }
            ]
        },
        {
            id: 'power-data',
            title: 'Power & Battery',
            fields: [
                { key: 'battery_voltage', label: 'Battery Voltage', unit: 'V' },
                { key: 'battery_current', label: 'Battery Current', unit: 'A' },
                { key: 'battery_pct', label: 'Battery %', unit: '%' },
                { key: 'vcc', label: 'VCC', unit: 'V' },
                { key: 'vservo', label: 'Servo Voltage', unit: 'V' }
            ]
        },
        {
            id: 'system-data',
            title: 'System',
            fields: [
                { key: 'cpu_load', label: 'CPU Load', unit: '%' },
                { key: 'cpu_temp', label: 'CPU Temp', unit: '°C' },
                { key: 'rssi', label: 'RSSI', unit: 'dBm' },
                { key: 'link_quality', label: 'Link Quality', unit: '%' }
            ]
        }
    ];

    sections.forEach(section => {
        const sectionDiv = createTelemetrySection(section);
        telemetryContainer.appendChild(sectionDiv);
    });

    console.log('Telemetry display initialized');
}

function createTelemetrySection(section) {
    const sectionDiv = document.createElement('div');
    sectionDiv.className = 'telemetry-section';
    sectionDiv.innerHTML = `
        <div class="telemetry-header" onclick="toggleTelemetrySection('${section.id}')">
            <h3>${section.title}</h3>
            <span class="toggle-arrow">▼</span>
        </div>
        <div class="telemetry-content" id="${section.id}-content">
            <div class="telemetry-grid" id="${section.id}-grid"></div>
        </div>
    `;

    // Create telemetry fields
    const grid = sectionDiv.querySelector(`#${section.id}-grid`);
    section.fields.forEach(field => {
        const fieldDiv = document.createElement('div');
        fieldDiv.className = 'telemetry-field';
        fieldDiv.innerHTML = `
            <span class="telemetry-label">${field.label}:</span>
            <span class="telemetry-value" id="telem-${field.key}">--</span>
            <span class="telemetry-unit">${field.unit}</span>
        `;
        grid.appendChild(fieldDiv);

        // Store reference for easy updates
        telemetryElements[field.key] = {
            element: fieldDiv.querySelector(`#telem-${field.key}`),
            precision: field.precision || 1,
            unit: field.unit
        };
    });

    return sectionDiv;
}

function toggleTelemetrySection(sectionId) {
    const content = document.getElementById(`${sectionId}-content`);
    const arrow = content.parentElement.querySelector('.toggle-arrow');
    
    if (content.style.display === 'none') {
        content.style.display = 'block';
        arrow.textContent = '▼';
    } else {
        content.style.display = 'none';
        arrow.textContent = '▶';
    }
}

function updateTelemetryDisplay(data) {
    if (!data || typeof data !== 'object') {
        return;
    }

    // Update telemetry data
    Object.assign(telemetryData, data);

    // Update display elements
    Object.keys(telemetryElements).forEach(key => {
        if (data.hasOwnProperty(key)) {
            const element = telemetryElements[key];
            let value = data[key];

            // Format value based on type and precision
            if (typeof value === 'number') {
                if (element.precision > 1) {
                    value = value.toFixed(element.precision);
                } else {
                    value = Math.round(value * 10) / 10;
                }
            } else if (value === null || value === undefined) {
                value = '--';
            }

            // Special formatting for certain fields
            if (key === 'flight_mode') {
                value = formatFlightMode(value);
            } else if (key === 'system_status') {
                value = formatSystemStatus(value);
            } else if (key === 'gps_fix_type') {
                value = formatGpsFixType(value);
            }

            // Update element
            element.element.textContent = value;

            // Add status classes for critical values
            element.element.className = 'telemetry-value ' + getTelemetryStatusClass(key, data[key]);
        }
    });

    // Update timestamp
    const timestampElement = document.getElementById('telemetry-timestamp');
    if (timestampElement) {
        const timestamp = data.timestamp || Date.now() / 1000;
        timestampElement.textContent = new Date(timestamp * 1000).toLocaleTimeString();
    }
}

function formatFlightMode(mode) {
    const modeNames = {
        0: 'MANUAL',
        1: 'CIRCLE',
        2: 'STABILIZE',
        3: 'TRAINING',
        4: 'ACRO',
        5: 'FBWA',
        6: 'FBWB',
        7: 'CRUISE',
        8: 'AUTOTUNE',
        10: 'AUTO',
        11: 'RTL',
        12: 'LOITER',
        15: 'GUIDED',
        16: 'INITIALISING'
    };
    
    return modeNames[mode] || mode || 'UNKNOWN';
}

function formatSystemStatus(status) {
    const statusNames = {
        0: 'UNINIT',
        1: 'BOOT',
        2: 'CALIBRATING',
        3: 'STANDBY',
        4: 'ACTIVE',
        5: 'CRITICAL',
        6: 'EMERGENCY',
        7: 'POWEROFF',
        8: 'FLIGHT_TERMINATION'
    };
    
    return statusNames[status] || status || 'UNKNOWN';
}

function formatGpsFixType(fixType) {
    const fixTypes = {
        0: 'NO_GPS',
        1: 'NO_FIX',
        2: '2D_FIX',
        3: '3D_FIX',
        4: 'DGPS',
        5: 'RTK_FLOAT',
        6: 'RTK_FIXED'
    };
    
    return fixTypes[fixType] || fixType || 'UNKNOWN';
}

function getTelemetryStatusClass(key, value) {
    if (value === null || value === undefined || value === '--') {
        return 'status-unknown';
    }

    // Define critical thresholds
    const thresholds = {
        battery_voltage: { critical: 10.5, warning: 11.0 },
        battery_pct: { critical: 20, warning: 30 },
        cpu_load: { warning: 70, critical: 85 },
        cpu_temp: { warning: 70, critical: 85 },
        satellites_visible: { critical: 4, warning: 6 },
        rssi: { critical: -90, warning: -70 },
        link_quality: { critical: 30, warning: 50 }
    };

    const threshold = thresholds[key];
    if (!threshold) {
        return 'status-normal';
    }

    if (key === 'battery_voltage' || key === 'battery_pct' || key === 'satellites_visible' || key === 'rssi' || key === 'link_quality') {
        // Lower values are worse
        if (value <= threshold.critical) {
            return 'status-critical';
        } else if (value <= threshold.warning) {
            return 'status-warning';
        }
    } else {
        // Higher values are worse
        if (value >= threshold.critical) {
            return 'status-critical';
        } else if (value >= threshold.warning) {
            return 'status-warning';
        }
    }

    return 'status-normal';
}

// Add CSS for telemetry display
function addTelemetryStyles() {
    const style = document.createElement('style');
    style.textContent = `
        .telemetry-section {
            margin-bottom: 15px;
            border: 1px solid #444;
            border-radius: 5px;
            background: #2a2a2a;
        }

        .telemetry-header {
            padding: 10px 15px;
            background: #333;
            cursor: pointer;
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-radius: 5px 5px 0 0;
        }

        .telemetry-header h3 {
            margin: 0;
            color: #fff;
            font-size: 14px;
        }

        .toggle-arrow {
            color: #888;
            font-size: 12px;
            transition: transform 0.3s;
        }

        .telemetry-content {
            padding: 15px;
        }

        .telemetry-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 10px;
        }

        .telemetry-field {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 5px 10px;
            background: #1a1a1a;
            border-radius: 3px;
            border-left: 3px solid #555;
        }

        .telemetry-label {
            color: #ccc;
            font-size: 12px;
            flex: 1;
        }

        .telemetry-value {
            color: #fff;
            font-weight: bold;
            font-size: 13px;
            margin: 0 5px;
        }

        .telemetry-unit {
            color: #888;
            font-size: 11px;
            min-width: 30px;
            text-align: right;
        }

        .status-normal {
            color: #4CAF50 !important;
        }

        .status-warning {
            color: #FF9800 !important;
        }

        .status-critical {
            color: #F44336 !important;
            animation: pulse-red 1s infinite;
        }

        .status-unknown {
            color: #666 !important;
        }

        @keyframes pulse-red {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }

        #telemetry-timestamp {
            text-align: center;
            color: #888;
            font-size: 11px;
            margin-top: 10px;
            padding: 5px;
            background: #1a1a1a;
            border-radius: 3px;
        }
    `;
    document.head.appendChild(style);
}

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    addTelemetryStyles();
    initTelemetryDisplay();
});

// Export functions for use in main script
window.updateTelemetryDisplay = updateTelemetryDisplay;
window.initTelemetryDisplay = initTelemetryDisplay;