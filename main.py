import http.server
import socketserver
from handler import ProxyHandler

PORT = 8080
host = ""

socketserver.ThreadingTCPServer.allow_reuse_address = True

httpd = socketserver.ThreadingTCPServer((host, PORT), ProxyHandler)


print(f"proxy is running on {PORT}")

try :
    httpd.serve_forever()
except KeyboardInterrupt:
    httpd.shutdown()