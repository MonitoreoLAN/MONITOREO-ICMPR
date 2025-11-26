'''Ejecuta el servidor web en localhost, puerto 5001'''

from ipmon import app

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
