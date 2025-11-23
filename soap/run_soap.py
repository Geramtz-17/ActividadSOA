import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from wsgiref.simple_server import make_server
from soap_service import wsgi_app

if __name__ == '__main__':
    host = '0.0.0.0'
    port = 8000
    
    print(f"Iniciando servidor SOAP en http://127.0.0.1:{port}")
    print(f"WSDL disponible en http://127.0.0.1:{port}/?wsdl")
    
    server = make_server(host, port, wsgi_app)
    server.serve_forever()