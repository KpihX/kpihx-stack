class MiniAPI:
    def __init__(self):
        # routes: {path: {method: func}}
        self.routes = {}

    def route(self, path: str, method: str = "GET"):
        """Decorator to register a handler for a path and HTTP method.

        Example: `@api.route('/status', method='GET')`
        """
        method = method.upper()

        def decorator(func):
            self.routes.setdefault(path, {})[method] = func
            return func

        return decorator

    def __call__(self, raw_request: str) -> str:
        # parse request first line safely
        line = raw_request.split("\r\n")[0]
        parts = line.split()
        if len(parts) < 2:
            return "HTTP/1.1 400 Bad Request\r\n\r\nBad Request"

        method, path = parts[0].upper(), parts[1]

        # If path exists, check allowed methods
        if path in self.routes:
            allowed = list(self.routes[path].keys())
            if method in allowed:
                result = self.routes[path][method]()
                body = result.encode()
                return (
                    "HTTP/1.1 200 OK\r\n"
                    "Content-Type: text/plain\r\n"
                    f"Content-Length: {len(body)}\r\n"
                    "\r\n"
                    + result
                )
            else:
                allow_hdr = ", ".join(allowed)
                return (
                    "HTTP/1.1 405 Method Not Allowed\r\n"
                    f"Allow: {allow_hdr}\r\n\r\n"
                    "Method Not Allowed"
                )
        else:
            return "HTTP/1.1 404 Not Found\r\n\r\nNot Found"
    