from .api import MiniAPI

api = MiniAPI()


@api.route("/hello", method="GET")
def hello():
    return "!Hello from KπX!"


@api.route("/status", method="GET")
def status():
    return "OK"