from http.server import HTTPServer, BaseHTTPRequestHandler

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        message = """
        <html>
            <head><title>My First DevOps App</title></head>
            <body style="font-family: Arial; text-align: center; padding-top: 50px;">
                <h1 style="color: #2b6cb0;">Hello, DevOps World! 🚀</h1>
                <p style="font-size: 18px;">මගේ පළවෙනි Web Application එක සාර්ථකව run වෙනවා!</p>
            </body>
        </html>
        """
        self.wfile.write(message.encode('utf-8'))

if __name__ == '__main__':
    server = HTTPServer(('0.0.0.0', 5000), SimpleHandler)
    print("App is running! Open your browser at: http://localhost:5000")
    print("To stop the app, press Ctrl + C")
    server.serve_forever()
