"""Preview only the public Pages directory on this Mac."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial
from pathlib import Path

if __name__ == '__main__':
    handler = partial(SimpleHTTPRequestHandler, directory=str(Path(__file__).resolve().parent/'docs'))
    ThreadingHTTPServer(('127.0.0.1',8765),handler).serve_forever()
