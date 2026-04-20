
from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import datetime
import os
import logging
import sys

os.makedirs('/app/logs', exist_ok=True)

logger = logging.getLogger('myapp')
logger.setLevel(logging.INFO)

formatter = logging.Formatter(
    '%(asctime)s | %(levelname)s | %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

console_handler = logging.StreamHandler(sys.stdout)
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)

file_handler = logging.FileHandler('/app/logs/app.log')
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)

class RequestHandler(BaseHTTPRequestHandler):
    
    def do_GET(self):
        """Handle GET requests"""
        
        logger.info(f"Request received: {self.command} {self.path} from {self.client_address[0]}")
        
        if self.path == '/health':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            response = {
                'status': 'healthy',
                'timestamp': datetime.datetime.now().isoformat()
            }
            self.wfile.write(json.dumps(response).encode())
            logger.info("Health check: OK")
            return
        
        # Main page
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-Type', 'text/html')
            self.end_headers()
            
            html = """
            <html>
            <body style="font-family: Arial; padding: 40px; background: #f0f0f0;">
                <h1>🐳 Docker App is Running!</h1>
                <p>Check the logs:</p>
                <ul>
                    <li>Via docker: <code>docker logs [container-name]</code></li>
                    <li>Via file: <code>cat ./logs/app.log</code></li>
                </ul>
                <p>Endpoints:</p>
                <ul>
                    <li><a href="/">/</a> - This page</li>
                    <li><a href="/health">/health</a> - Health check</li>
                    <li><a href="/info">/info</a> - App info</li>
                </ul>
            </body>
            </html>
            """
            self.wfile.write(html.encode())
            return
        
        # Info endpoint
        if self.path == '/info':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            response = {
                'app': 'Docker Demo App',
                'version': '1.0.0',
                'python_version': sys.version,
                'timestamp': datetime.datetime.now().isoformat()
            }
            self.wfile.write(json.dumps(response, indent=2).encode())
            return
        
        # 404 for everything else
        self.send_response(404)
        self.end_headers()
        self.wfile.write(b'Not Found')
        logger.warning(f"404 Not Found: {self.path}")
    
    def log_message(self, format, *args):
        """Override default logging to prevent duplicate logs"""
        pass  



if __name__ == '__main__':
    PORT = 8080
    
    logger.info("=" * 50)
    logger.info("Application starting up...")
    logger.info(f"Server will run on port {PORT}")
    logger.info(f"Logs directory: /app/logs/")
    logger.info("=" * 50)
    
    server = HTTPServer(('0.0.0.0', PORT), RequestHandler)
    
    logger.info(f"Server is ready! Listening on port {PORT}")
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        logger.info("Server shutting down...")
        server.server_close()