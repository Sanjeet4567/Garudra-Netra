const express = require('express');
const http = require('http');
const socketIo = require('socket.io');
const bodyParser = require('body-parser');
const cors = require('cors');
const fs = require('fs');
const ObjectTracker = require('./object_tracker');

// ✅ Define IPs
// const JETSON_IP = "10.2.61.2"; 
const JETSON_IP = "10.2.29.114";  // Jetson Nano running ROS web_video_server
const GCS_IP = "0.0.0.0";           // Listen on all interfaces (or replace with your GCS host IP)
// const GCS_IP = "10.204.19.196"; // can use this, but keep changing, so avoid it

const PORT = process.env.PORT || 5000;

const app = express();
app.use(cors());
app.use(bodyParser.json({ limit: '5mb' }));

const server = http.createServer(app);
const io = socketIo(server, { cors: { origin: '*' } });

// Initialize Object Tracker
const objectTracker = new ObjectTracker();

io.on('connection', (socket) => {
    console.log('UI client connected', socket.id);
    socket.on('disconnect', () => console.log('client disconnected', socket.id));
});

app.post('/api/telemetry', (req, res) => {
    const data = req.body;
    
    // Enhanced logging with data validation
    const timestamp = Date.now();
    const logEntry = { ts: timestamp, data };
    
    // Validate and enhance detection data if present
    if (data.detection) {
        // Add server-side timestamp
        data.detection.server_timestamp = timestamp;
        
        // Validate required fields
        if (!data.detection.class || typeof data.detection.conf === 'undefined' || !data.detection.bbox) {
            console.warn('Invalid detection data received:', data.detection);
        } else {
            console.log(`Detection: ${data.detection.class} (${(data.detection.conf * 100).toFixed(1)}%)`);
            
            // Add detection to object tracker with current telemetry
            const enhancedDetection = objectTracker.addDetection(data.detection);
            
            // Emit enhanced detection to clients
            io.emit('detectionTracked', enhancedDetection);
        }
    }
    
    // Validate and update telemetry data
    if (data.telemetry) {
        console.log(`Telemetry: Battery ${data.telemetry.battery_pct}%, CPU ${data.telemetry.cpu_temp}°C`);
        
        // Update telemetry in object tracker for correlation
        objectTracker.updateTelemetry(data.telemetry);
    }
    
    // Emit to all connected clients
    io.emit('message', data);
    
    // Log to file
    fs.appendFile('telemetry.log', JSON.stringify(logEntry) + '\n', (err) => {
        if (err) console.error('Failed to write to log:', err);
    });
    
    res.json({ status: 'ok', timestamp });
});

// Object tracking API endpoints
app.get('/api/objects', (req, res) => {
    const limit = parseInt(req.query.limit) || 50;
    const detections = objectTracker.getRecentDetections(limit);
    res.json({ detections, total: detections.length });
});

app.get('/api/objects/class/:className', (req, res) => {
    const className = req.params.className;
    const limit = parseInt(req.query.limit) || 100;
    const detections = objectTracker.getDetectionsByClass(className, limit);
    res.json({ detections, className, total: detections.length });
});

app.get('/api/objects/area', (req, res) => {
    const { latMin, latMax, lonMin, lonMax, limit = 100 } = req.query;
    
    if (!latMin || !latMax || !lonMin || !lonMax) {
        return res.status(400).json({ 
            error: 'Missing required parameters: latMin, latMax, lonMin, lonMax' 
        });
    }
    
    const detections = objectTracker.getDetectionsInArea(
        parseFloat(latMin), parseFloat(latMax), 
        parseFloat(lonMin), parseFloat(lonMax), 
        parseInt(limit)
    );
    
    res.json({ detections, area: { latMin, latMax, lonMin, lonMax }, total: detections.length });
});

app.get('/api/objects/stats', (req, res) => {
    const stats = objectTracker.getDetectionStats();
    res.json(stats);
});

app.get('/api/objects/export', (req, res) => {
    const format = req.query.format || 'json';
    const data = objectTracker.exportDetections(format);
    
    if (format === 'csv') {
        res.setHeader('Content-Type', 'text/csv');
        res.setHeader('Content-Disposition', 'attachment; filename="detections.csv"');
    } else if (format === 'kml') {
        res.setHeader('Content-Type', 'application/vnd.google-earth.kml+xml');
        res.setHeader('Content-Disposition', 'attachment; filename="detections.kml"');
    } else {
        res.setHeader('Content-Type', 'application/json');
    }
    
    res.send(data);
});

// Dedicated detection endpoint
app.post('/api/detection', (req, res) => {
    const detection = req.body;
    const timestamp = Date.now();
    
    // Validate detection data
    if (!detection.class || typeof detection.conf === 'undefined' || !detection.bbox) {
        return res.status(400).json({ 
            error: 'Invalid detection data', 
            required: ['class', 'conf', 'bbox'] 
        });
    }
    
    // Enhance detection with server data
    detection.server_timestamp = timestamp;
    
    // Add detection to object tracker with current telemetry
    const enhancedDetection = objectTracker.addDetection(detection);
    
    // Create message for frontend (backward compatibility)
    const message = { detection };
    
    console.log(`🎯 Detection: ${detection.class} (${(detection.conf * 100).toFixed(1)}%)`);
    
    // Emit to clients (both old and new formats)
    io.emit('message', message);
    io.emit('detectionTracked', enhancedDetection);
    
    // Log detection
    const logEntry = { ts: timestamp, data: message };
    fs.appendFile('telemetry.log', JSON.stringify(logEntry) + '\n', (err) => {
        if (err) console.error('Failed to write detection log:', err);
    });
    
    res.json({ status: 'ok', timestamp, trackingId: enhancedDetection.id });
});

// Health check endpoint
app.get('/api/health', (req, res) => {
    res.json({
        status: 'healthy',
        uptime: process.uptime(),
        timestamp: Date.now(),
        connections: io.engine.clientsCount
    });
});

app.use(express.static('public'));

server.listen(PORT, GCS_IP, () => {
    console.log(`GCS server listening on http://${GCS_IP}:${PORT}`);
    console.log(`Jetson video server at http://${JETSON_IP}:8080`);
});
