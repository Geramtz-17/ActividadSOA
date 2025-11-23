import logging
from spyne import Application, rpc, ServiceBase, Integer, Unicode, DateTime, ComplexModel
from spyne.protocol.soap import Soap11
from spyne.server.wsgi import WsgiApplication
import pymysql
from database import DB_CONFIG

logging.basicConfig(level=logging.DEBUG)

# --- 1. MODELO DE RESPUESTA ---
class RespuestaInscripcion(ComplexModel):
    codigo = Integer
    mensaje = Unicode
    id_inscripcion_generado = Integer

# --- 2. SERVICIO (Lógica) ---
class InscripcionService(ServiceBase):
    
    @rpc(Integer, Integer, _returns=RespuestaInscripcion)
    def registrar_inscripcion(ctx, id_usuario, id_carrera):
        res = RespuestaInscripcion()
        conn = None
        try:
            # Conexión usando tu configuración de database.py
            conn = pymysql.connect(**DB_CONFIG)
            cursor = conn.cursor()
            
            # Query corregida para TU tabla
            sql = "INSERT INTO inscripciones (id_usuario, id_carrera, fecha_inscripcion) VALUES (%s, %s, NOW())"
            
            cursor.execute(sql, (id_usuario, id_carrera))
            conn.commit()
            
            res.codigo = 200
            res.mensaje = "Inscripción Exitosa"
            res.id_inscripcion_generado = cursor.lastrowid
            
            print(f"Inscripción creada ID: {cursor.lastrowid}")
            
        except Exception as e:
            res.codigo = 500
            res.mensaje = f"Error: {str(e)}"
            res.id_inscripcion_generado = -1
            print(f"Error: {e}")
            
        finally:
            if conn: conn.close()
            
        return res

# --- 3. CONFIGURACIÓN DE LA APP (¡Esto es lo que faltaba!) ---
application = Application(
    [InscripcionService],
    tns='uav.inscripciones',
    in_protocol=Soap11(validator='lxml'),
    out_protocol=Soap11()
)

wsgi_app = WsgiApplication(application)