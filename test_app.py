
from app import app

def test_hola_mundo():
    client = app.test_client()
    respuesta = client.get("/")
    
    assert respuesta.status_code == 200
    assert b"Hola Mundo" in respuesta.data

def test_health():
    client = app.test_client()
    respuesta = client.get("/health")
    
    assert respuesta.status_code == 200
    assert respuesta.json["status"] == "OK"
