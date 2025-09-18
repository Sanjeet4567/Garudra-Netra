#!/usr/bin/env python3
"""
Ground Telemetry Module Integration for GarudraNetra
Supports multiple telemetry protocols and data sources
"""

import json
import time
import requests
import threading
import argparse
import serial
import socket
from datetime import datetime
from typing import Dict, Any, Optional
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class GroundTelemetryClient:
    """
    Universal telemetry client that can connect to various ground telemetry modules
    """
    
    def __init__(self, gcs_url="http://localhost:5000"):
        self.gcs_url = gcs_url
        self.telemetry_endpoint = f"{gcs_url}/api/telemetry"
        self.running = False
        
        # Telemetry data storage
        self.latest_telemetry = {}
        self.data_lock = threading.Lock()
        
        logger.info(f"Ground Telemetry Client initialized")
        logger.info(f"GCS Server: {gcs_url}")
        
    def send_telemetry(self, telemetry_data: Dict[str, Any]) -> bool:
        """Send telemetry data to GCS server"""
        try:
            payload = {
                "telemetry": telemetry_data,
                "timestamp": time.time(),
                "source": "ground_module"
            }
            
            response = requests.post(
                self.telemetry_endpoint,
                json=payload,
                timeout=2.0
            )
            
            if response.status_code == 200:
                logger.debug(f"Sent telemetry: {list(telemetry_data.keys())}")
                return True
            else:
                logger.warning(f"Failed to send telemetry: {response.status_code}")
                return False
                
        except Exception as e:
            logger.error(f"Error sending telemetry: {e}")
            return False

    def connect_mavlink_serial(self, port="/dev/ttyUSB0", baudrate=57600):
        """Connect to MAVLink telemetry via serial port"""
        try:
            import pymavlink.mavutil as mavutil
            
            logger.info(f"Connecting to MAVLink on {port} at {baudrate} baud")
            
            # Connect to MAVLink
            master = mavutil.mavlink_connection(port, baud=baudrate)
            
            logger.info("Waiting for MAVLink heartbeat...")
            master.wait_heartbeat()
            logger.info("MAVLink connection established")
            
            self.running = True
            
            while self.running:
                try:
                    # Request telemetry streams
                    master.mav.request_data_stream_send(
                        master.target_system,
                        master.target_component,
                        mavutil.mavlink.MAV_DATA_STREAM_ALL,
                        4, 1  # 4Hz rate
                    )
                    
                    # Read MAVLink messages
                    msg = master.recv_match(blocking=True, timeout=1.0)
                    if msg:
                        telemetry = self.parse_mavlink_message(msg)
                        if telemetry:
                            with self.data_lock:
                                self.latest_telemetry.update(telemetry)
                            self.send_telemetry(telemetry)
                            
                except Exception as e:
                    logger.error(f"MAVLink read error: {e}")
                    time.sleep(1)
                    
        except ImportError:
            logger.error("pymavlink not installed. Install with: pip install pymavlink")
        except Exception as e:
            logger.error(f"MAVLink connection error: {e}")

    def parse_mavlink_message(self, msg) -> Optional[Dict[str, Any]]:
        """Parse MAVLink message into telemetry data"""
        try:
            telemetry = {}
            
            if msg.get_type() == 'HEARTBEAT':
                telemetry['system_status'] = msg.system_status
                telemetry['flight_mode'] = msg.custom_mode
                
            elif msg.get_type() == 'SYS_STATUS':
                telemetry['battery_voltage'] = msg.voltage_battery / 1000.0  # mV to V
                telemetry['battery_current'] = msg.current_battery / 100.0  # cA to A
                telemetry['battery_pct'] = msg.battery_remaining
                telemetry['cpu_load'] = msg.load / 10.0  # % CPU load
                
            elif msg.get_type() == 'GPS_RAW_INT':
                telemetry['lat'] = msg.lat / 1e7
                telemetry['lon'] = msg.lon / 1e7
                telemetry['alt'] = msg.alt / 1000.0  # mm to m
                telemetry['gps_fix_type'] = msg.fix_type
                telemetry['satellites_visible'] = msg.satellites_visible
                telemetry['gps_hdop'] = msg.eph / 100.0
                
            elif msg.get_type() == 'ATTITUDE':
                telemetry['roll'] = msg.roll * 180.0 / 3.14159  # rad to deg
                telemetry['pitch'] = msg.pitch * 180.0 / 3.14159
                telemetry['yaw'] = msg.yaw * 180.0 / 3.14159
                
            elif msg.get_type() == 'VFR_HUD':
                telemetry['airspeed'] = msg.airspeed
                telemetry['groundspeed'] = msg.groundspeed
                telemetry['heading'] = msg.heading
                telemetry['throttle'] = msg.throttle
                telemetry['climb_rate'] = msg.climb
                
            elif msg.get_type() == 'POWER_STATUS':
                telemetry['vcc'] = msg.Vcc / 1000.0
                telemetry['vservo'] = msg.Vservo / 1000.0
                
            # Add timestamp
            if telemetry:
                telemetry['timestamp'] = time.time()
                telemetry['message_type'] = msg.get_type()
                
            return telemetry if telemetry else None
            
        except Exception as e:
            logger.error(f"Error parsing MAVLink message: {e}")
            return None

    def connect_tcp_telemetry(self, host="127.0.0.1", port=14550):
        """Connect to telemetry via TCP (e.g., Mission Planner, QGroundControl)"""
        try:
            logger.info(f"Connecting to TCP telemetry at {host}:{port}")
            
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.connect((host, port))
            sock.settimeout(1.0)
            
            self.running = True
            buffer = b""
            
            while self.running:
                try:
                    data = sock.recv(1024)
                    if not data:
                        break
                        
                    buffer += data
                    
                    # Process complete JSON messages
                    while b'\n' in buffer:
                        line, buffer = buffer.split(b'\n', 1)
                        try:
                            telemetry = json.loads(line.decode('utf-8'))
                            telemetry['timestamp'] = time.time()
                            
                            with self.data_lock:
                                self.latest_telemetry.update(telemetry)
                            self.send_telemetry(telemetry)
                            
                        except json.JSONDecodeError:
                            continue
                            
                except socket.timeout:
                    continue
                except Exception as e:
                    logger.error(f"TCP read error: {e}")
                    break
                    
            sock.close()
            
        except Exception as e:
            logger.error(f"TCP connection error: {e}")

    def connect_udp_telemetry(self, port=14551):
        """Connect to telemetry via UDP"""
        try:
            logger.info(f"Starting UDP telemetry listener on port {port}")
            
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            sock.bind(('0.0.0.0', port))
            sock.settimeout(1.0)
            
            self.running = True
            
            while self.running:
                try:
                    data, addr = sock.recvfrom(1024)
                    
                    try:
                        telemetry = json.loads(data.decode('utf-8'))
                        telemetry['timestamp'] = time.time()
                        telemetry['source_addr'] = f"{addr[0]}:{addr[1]}"
                        
                        with self.data_lock:
                            self.latest_telemetry.update(telemetry)
                        self.send_telemetry(telemetry)
                        
                    except json.JSONDecodeError:
                        logger.warning(f"Invalid JSON from {addr}: {data}")
                        
                except socket.timeout:
                    continue
                except Exception as e:
                    logger.error(f"UDP read error: {e}")
                    
            sock.close()
            
        except Exception as e:
            logger.error(f"UDP setup error: {e}")

    def simulate_telemetry(self, interval=1.0):
        """Simulate telemetry data for testing"""
        logger.info("Starting telemetry simulation")
        
        self.running = True
        counter = 0
        
        while self.running:
            try:
                # Simulate realistic telemetry data
                telemetry = {
                    'timestamp': time.time(),
                    'flight_mode': 'GUIDED' if counter % 10 < 5 else 'AUTO',
                    'system_status': 4,  # MAV_STATE_ACTIVE
                    'battery_voltage': 12.6 - (counter * 0.001) % 1.0,
                    'battery_current': 15.5 + (counter % 5),
                    'battery_pct': max(20, 100 - (counter // 10)),
                    'cpu_load': 45 + (counter % 20),
                    'cpu_temp': 55 + (counter % 15),
                    'lat': 40.7128 + (counter * 0.0001) % 0.01,
                    'lon': -74.0060 + (counter * 0.0001) % 0.01,
                    'alt': 100 + (counter % 50),
                    'gps_fix_type': 3,  # 3D fix
                    'satellites_visible': 12 + (counter % 4),
                    'gps_hdop': 1.2 + (counter % 5) * 0.1,
                    'roll': (counter * 2) % 360 - 180,
                    'pitch': (counter * 1.5) % 60 - 30,
                    'yaw': (counter * 3) % 360,
                    'airspeed': 15 + (counter % 10),
                    'groundspeed': 14 + (counter % 8),
                    'heading': (counter * 5) % 360,
                    'throttle': 50 + (counter % 30),
                    'climb_rate': (counter % 10) - 5,
                    'vcc': 5.0 + (counter % 3) * 0.1,
                    'vservo': 4.8 + (counter % 2) * 0.1,
                    'rssi': 80 + (counter % 20),
                    'link_quality': 95 - (counter % 10)
                }
                
                with self.data_lock:
                    self.latest_telemetry.update(telemetry)
                self.send_telemetry(telemetry)
                
                counter += 1
                time.sleep(interval)
                
            except KeyboardInterrupt:
                break
            except Exception as e:
                logger.error(f"Simulation error: {e}")
                time.sleep(1)

    def get_latest_telemetry(self) -> Dict[str, Any]:
        """Get the latest telemetry data"""
        with self.data_lock:
            return self.latest_telemetry.copy()

    def stop(self):
        """Stop the telemetry client"""
        self.running = False
        logger.info("Telemetry client stopped")


def main():
    parser = argparse.ArgumentParser(description='Ground Telemetry Module Integration for GarudraNetra')
    parser.add_argument('--gcs-url', default='http://localhost:5000', help='GCS server URL')
    parser.add_argument('--mode', choices=['mavlink', 'tcp', 'udp', 'simulate'], 
                       default='simulate', help='Telemetry connection mode')
    parser.add_argument('--port', default='/dev/ttyUSB0', help='Serial port for MAVLink')
    parser.add_argument('--baudrate', type=int, default=57600, help='Serial baudrate')
    parser.add_argument('--tcp-host', default='127.0.0.1', help='TCP host for telemetry')
    parser.add_argument('--tcp-port', type=int, default=14550, help='TCP port for telemetry')
    parser.add_argument('--udp-port', type=int, default=14551, help='UDP port for telemetry')
    parser.add_argument('--interval', type=float, default=1.0, help='Simulation interval (seconds)')
    
    args = parser.parse_args()
    
    # Create telemetry client
    client = GroundTelemetryClient(gcs_url=args.gcs_url)
    
    try:
        if args.mode == 'mavlink':
            client.connect_mavlink_serial(args.port, args.baudrate)
        elif args.mode == 'tcp':
            client.connect_tcp_telemetry(args.tcp_host, args.tcp_port)
        elif args.mode == 'udp':
            client.connect_udp_telemetry(args.udp_port)
        elif args.mode == 'simulate':
            client.simulate_telemetry(args.interval)
            
    except KeyboardInterrupt:
        logger.info("Stopping telemetry client...")
        client.stop()


if __name__ == "__main__":
    main()