/**
 * Enhanced Object Tracking System for GarudraNetra
 * Correlates local computer detections with drone telemetry data
 */

const fs = require('fs');
const path = require('path');

class ObjectTracker {
    constructor() {
        this.detections = [];
        this.currentTelemetry = {};
        this.detectionLog = 'detection_objects.json';
        this.maxDetections = 1000; // Keep last 1000 detections
        
        // Load existing detections
        this.loadDetections();
        
        console.log('🎯 Object Tracker initialized');
    }

    loadDetections() {
        try {
            if (fs.existsSync(this.detectionLog)) {
                const data = fs.readFileSync(this.detectionLog, 'utf8');
                this.detections = JSON.parse(data);
                console.log(`📝 Loaded ${this.detections.length} previous detections`);
            }
        } catch (error) {
            console.error('Error loading detections:', error);
            this.detections = [];
        }
    }

    saveDetections() {
        try {
            // Keep only the most recent detections
            if (this.detections.length > this.maxDetections) {
                this.detections = this.detections.slice(-this.maxDetections);
            }
            
            fs.writeFileSync(this.detectionLog, JSON.stringify(this.detections, null, 2));
        } catch (error) {
            console.error('Error saving detections:', error);
        }
    }

    updateTelemetry(telemetryData) {
        /**
         * Update current telemetry data for correlation with detections
         */
        console.log('🛰️ Updating telemetry:', {
            lat: telemetryData.lat,
            lon: telemetryData.lon,
            alt: telemetryData.alt
        });
        
        this.currentTelemetry = {
            ...telemetryData,
            lastUpdated: Date.now()
        };
        
        console.log('📍 Current telemetry state:', {
            lat: this.currentTelemetry.lat,
            lon: this.currentTelemetry.lon,
            alt: this.currentTelemetry.alt
        });
    }

    addDetection(detectionData) {
        /**
         * Add new detection with correlated telemetry data
         */
        const timestamp = Date.now();
        const detectionId = `det_${timestamp}_${Math.random().toString(36).substr(2, 9)}`;
        
        console.log('🎯 Adding detection with telemetry:', {
            class: detectionData.class,
            currentLat: this.currentTelemetry.lat,
            currentLon: this.currentTelemetry.lon,
            telemetryAge: this.currentTelemetry.lastUpdated ? (Date.now() - this.currentTelemetry.lastUpdated) : 'unknown'
        });
        
        // Create enhanced detection object
        const enhancedDetection = {
            id: detectionId,
            timestamp: timestamp,
            datetime: new Date(timestamp).toISOString(),
            
            // Detection data
            object: {
                class: detectionData.class,
                confidence: detectionData.conf,
                bbox: detectionData.bbox
            },
            
            // Telemetry correlation
            location: {
                latitude: this.currentTelemetry.lat || null,
                longitude: this.currentTelemetry.lon || null,
                altitude: this.currentTelemetry.alt || null,
                gps_fix: this.currentTelemetry.gps_fix_type || null,
                satellites: this.currentTelemetry.satellites_visible || null
            },
            
            // Flight data at detection time
            flight: {
                heading: this.currentTelemetry.heading || null,
                airspeed: this.currentTelemetry.airspeed || null,
                groundspeed: this.currentTelemetry.groundspeed || null,
                roll: this.currentTelemetry.roll || null,
                pitch: this.currentTelemetry.pitch || null,
                yaw: this.currentTelemetry.yaw || null,
                flight_mode: this.currentTelemetry.flight_mode || null
            },
            
            // System data
            system: {
                battery_voltage: this.currentTelemetry.battery_voltage || null,
                battery_pct: this.currentTelemetry.battery_pct || null,
                rssi: this.currentTelemetry.rssi || null,
                telemetry_age: this.currentTelemetry.lastUpdated ? 
                    timestamp - this.currentTelemetry.lastUpdated : null
            }
        };

        // Add to detections array
        this.detections.push(enhancedDetection);
        
        // Save to file
        this.saveDetections();
        
        console.log(`🎯 New object detected: ${detectionData.class} at ${enhancedDetection.location.latitude}, ${enhancedDetection.location.longitude}`);
        
        return enhancedDetection;
    }

    getRecentDetections(limit = 50) {
        /**
         * Get recent detections
         */
        return this.detections
            .slice(-limit)
            .reverse(); // Most recent first
    }

    getDetectionsByClass(className, limit = 100) {
        /**
         * Get detections filtered by object class
         */
        return this.detections
            .filter(det => det.object.class.toLowerCase() === className.toLowerCase())
            .slice(-limit)
            .reverse();
    }

    getDetectionsInArea(latMin, latMax, lonMin, lonMax, limit = 100) {
        /**
         * Get detections within a geographic area
         */
        return this.detections
            .filter(det => {
                const lat = det.location.latitude;
                const lon = det.location.longitude;
                return lat && lon && 
                       lat >= latMin && lat <= latMax &&
                       lon >= lonMin && lon <= lonMax;
            })
            .slice(-limit)
            .reverse();
    }

    getDetectionStats() {
        /**
         * Get statistics about detected objects
         */
        const stats = {
            total: this.detections.length,
            today: 0,
            classes: {},
            locations: this.detections.filter(det => det.location.latitude && det.location.longitude).length,
            recent: this.detections.slice(-10)
        };

        // Count today's detections
        const todayStart = new Date();
        todayStart.setHours(0, 0, 0, 0);
        stats.today = this.detections.filter(det => det.timestamp >= todayStart.getTime()).length;

        // Count by class
        this.detections.forEach(det => {
            const className = det.object.class;
            stats.classes[className] = (stats.classes[className] || 0) + 1;
        });

        return stats;
    }

    exportDetections(format = 'json') {
        /**
         * Export detections in various formats
         */
        if (format === 'csv') {
            return this.exportAsCSV();
        } else if (format === 'kml') {
            return this.exportAsKML();
        } else {
            return this.detections;
        }
    }

    exportAsCSV() {
        /**
         * Export detections as CSV format
         */
        const headers = [
            'ID', 'DateTime', 'Class', 'Confidence', 'Latitude', 'Longitude', 
            'Altitude', 'Heading', 'Flight_Mode', 'Battery_Pct'
        ];
        
        let csv = headers.join(',') + '\n';
        
        this.detections.forEach(det => {
            const row = [
                det.id,
                det.datetime,
                det.object.class,
                det.object.confidence,
                det.location.latitude || '',
                det.location.longitude || '',
                det.location.altitude || '',
                det.flight.heading || '',
                det.flight.flight_mode || '',
                det.system.battery_pct || ''
            ];
            csv += row.join(',') + '\n';
        });
        
        return csv;
    }

    exportAsKML() {
        /**
         * Export detections as KML for Google Earth
         */
        let kml = `<?xml version="1.0" encoding="UTF-8"?>
<kml xmlns="http://www.opengis.net/kml/2.2">
<Document>
<name>GarudraNetra Object Detections</name>
<description>Detected objects with drone telemetry data</description>
`;

        this.detections
            .filter(det => det.location.latitude && det.location.longitude)
            .forEach(det => {
                kml += `
<Placemark>
    <name>${det.object.class}</name>
    <description>
        Confidence: ${(det.object.confidence * 100).toFixed(1)}%
        Time: ${det.datetime}
        Altitude: ${det.location.altitude}m
        Battery: ${det.system.battery_pct}%
    </description>
    <Point>
        <coordinates>${det.location.longitude},${det.location.latitude},${det.location.altitude || 0}</coordinates>
    </Point>
</Placemark>`;
            });

        kml += `
</Document>
</kml>`;
        
        return kml;
    }
}

module.exports = ObjectTracker;