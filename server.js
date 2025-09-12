const express = require('express');
const http = require('http');
const socketIo = require('socket.io');
const bodyParser = require('body-parser');
const cors = require('cors');
const fs = require('fs');

const app = express();
app.use(cors());
app.use(bodyParser.json({ limit: '5mb' }));
const server = http.createServer(app);
const io = socketIo(server, { cors: { origin: '*' } });

const PORT = process.env.PORT || 5000;

io.on('connection', (socket) => {
    console.log('UI client connected', socket.id);
    socket.on('disconnect', () => console.log('client disconnected', socket.id));
});

app.post('/api/telemetry', (req, res) => {
    const data = req.body;
    io.emit('message', data);
    fs.appendFile('telemetry.log', JSON.stringify({ ts: Date.now(), data }) + '\n', () => { });
    res.json({ status: 'ok' });
});

app.use(express.static('public'));

server.listen(PORT, () => {
    console.log(`GCS server listening on port ${PORT}`);
});
