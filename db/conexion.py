import psycopg2

class ConexionDB:
    @staticmethod
    def conectar():
        try:
            conn = psycopg2.connect(
                host="localhost",
                port="5432",
                database="confecciones",
                user="postgres",
                password="260906"
            )
            print("✅ Conectado correctamente")
            return conn

        except Exception as e:
            print("❌ ERROR DE CONEXIÓN REAL:")
            print(repr(e))          # <-- ESTO muestra el error REAL
            return None
