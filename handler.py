import http.server
import requests

class ProxyHandler(http.server.BaseHTTPRequestHandler):
    def __getattr__(self, name):
        if name.startswith("do_"):
            return self.handle_request
        raise AttributeError(name)
        
    def handle_request(self):
        print("Handler", self.command, self.path)
        response = self.forward_request()
        self.log_transaction(response)
        self.send_response_to_client(response)


    def forward_request(self):
        method = self.command
        headers = self.headers
        url = self.path

        content_length = headers.get("Content-Length")

        if content_length:
            body = self.rfile.read(int(content_length))
        else:
            body = None

        response = requests.request(method=method, url=url, headers=headers, data=body)

        return response

    def log_transaction(self, response):
        pass

    def send_response_to_client(self, response):
        status_code = response.status_code
        headers = response.headers
        content = response.content

        headers = dict(response.headers)
        headers.pop("Transfer-Encoding", None)
        headers.pop("Content-Encoding", None)

        self.send_response(status_code)
        for key, value in headers.items():
            self.send_header(key, value)

        self.end_headers()

        self.wfile.write(content)


