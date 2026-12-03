import time
from http.server import HTTPServer, BaseHTTPRequestHandler

START_TIME = time.time()
REQUEST_COUNT = 0

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        global REQUEST_COUNT

        # Prometheus metrics scrape කරන endpoint එක
        if self.path == '/metrics':
            uptime = time.time() - START_TIME
            metrics_body = (
                "# HELP app_requests_total Total number of HTTP requests received\n"
                "# TYPE app_requests_total counter\n"
                f"app_requests_total {REQUEST_COUNT}\n"
                "# HELP app_uptime_seconds Application uptime in seconds\n"
                "# TYPE app_uptime_seconds gauge\n"
                f"app_uptime_seconds {uptime:.2f}\n"
            )
            self.send_response(200)
            self.send_header('Content-Type', 'text/plain; version=0.0.4; charset=utf-8')
            self.end_headers()
            self.wfile.write(metrics_body.encode('utf-8'))
            return

        if self.path == '/':
            REQUEST_COUNT += 1

        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        message = f"""
        <html>
            <head><title>My First DevOps App</title></head>
            <body style="font-family: Arial; text-align: center; padding-top: 50px;">
                <h1 style="color: #2b6cb0;">Hello, DevOps World! 🚀</h1>
                <p style="font-size: 18px;">මගේ පළවෙනි Web Application එක සාර්ථකව run වෙනවා!</p>
                <p style="color: #4a5568;">Total Page Visits: <b>{REQUEST_COUNT}</b></p>
            </body>
        </html>
        """
        self.wfile.write(message.encode('utf-8'))

if __name__ == '__main__':
    server = HTTPServer(('0.0.0.0', 5000), SimpleHandler)
    print("App is running! Open your browser at: http://localhost:5000")
    print("Metrics available at: http://localhost:5000/metrics")
    server.serve_forever()