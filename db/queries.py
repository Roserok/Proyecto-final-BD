from db.conexion import ConexionDB

class Queries:

    # ---------------- USUARIOS ----------------
    @staticmethod
    def verificar_usuario(username, password):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("SELECT id_rol FROM Usuario WHERE nombre_usuario=%s AND contrasena=%s",
                    (username, password))
        dato = cur.fetchone()
        conn.close()
        return dato

    @staticmethod
    def agregar_usuario(idu, nombre, passw, rol):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""INSERT INTO Usuario(id_usuario, nombre_usuario, contrasena, id_rol)
        VALUES (%s,%s,%s,%s)""", (idu, nombre, passw, rol))
        conn.commit()
        conn.close()

    @staticmethod
    def obtener_usuarios():
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""
            SELECT id_usuario, nombre_usuario, id_rol FROM Usuario
        """)
        datos = cur.fetchall()
        conn.close()
        return datos

    @staticmethod
    def modificar_usuario(idu, nombre, pwd, rol):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""
            UPDATE Usuario 
            SET nombre_usuario=%s, contrasena=%s, id_rol=%s
            WHERE id_usuario=%s
        """, (nombre, pwd, rol, idu))
        conn.commit()
        conn.close()

    @staticmethod
    def eliminar_usuario(idu):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("DELETE FROM Usuario WHERE id_usuario=%s", (idu,))
        conn.commit()
        conn.close()

    # ---------------- CLIENTES ----------------
    @staticmethod
    def obtener_clientes():
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("SELECT documento, nombre_completo, telefono FROM Cliente")
        datos = cur.fetchall()
        conn.close()
        return datos

    @staticmethod
    def agregar_cliente(documento, nombre, tel):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO Cliente(documento, nombre_completo, telefono) VALUES (%s,%s,%s)",
            (documento, nombre, tel)
        )
        conn.commit()
        conn.close()

    @staticmethod
    def modificar_cliente(documento, nombre, telefono):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""
            UPDATE Cliente 
            SET nombre_completo = %s, telefono = %s
            WHERE documento = %s
        """, (nombre, telefono, documento))
        conn.commit()
        conn.close()

    @staticmethod
    def eliminar_cliente(documento):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("DELETE FROM Cliente WHERE documento=%s", (documento,))
        conn.commit()
        conn.close()

    # ---------------- COLEGIOS ----------------
    @staticmethod
    def obtener_colegios():
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("SELECT id_colegio, nombre, direccion, telefono FROM Colegio")
        datos = cur.fetchall()
        conn.close()
        return datos

    @staticmethod
    def agregar_colegio(idc, nombre, direc, tel):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO Colegio(id_colegio, nombre, direccion, telefono) VALUES (%s,%s,%s,%s)",
            (idc, nombre, direc, tel)
        )
        conn.commit()
        conn.close()

    @staticmethod
    def modificar_colegio(idc, nombre, direccion, telefono):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""
            UPDATE Colegio
            SET nombre = %s, direccion = %s, telefono = %s
            WHERE id_colegio = %s
        """, (nombre, direccion, telefono, idc))
        conn.commit()
        conn.close()

    @staticmethod
    def eliminar_colegio(idc):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("DELETE FROM Colegio WHERE id_colegio = %s", (idc,))
        conn.commit()
        conn.close()

    # ---------------- PRODUCTOS ----------------

    @staticmethod
    def agregar_producto(cod, descripcion, talla, sexo, precio, estado, existencia, pieza):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO Producto_Terminado
            (cod_producto, descripcion, talla, sexo, precio_venta, estado, cantidad_existente, id_pieza)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (cod, descripcion, talla, sexo, precio, estado, existencia, pieza))
        conn.commit()
        conn.close()

    @staticmethod
    def obtener_productos():
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""
            SELECT cod_producto, descripcion, talla, sexo, precio_venta, cantidad_existente
            FROM Producto_Terminado
        """)
        datos = cur.fetchall()
        conn.close()
        return datos

    @staticmethod
    def modificar_producto(cod, descripcion, talla, sexo, precio, estado):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""
            UPDATE Producto_Terminado
            SET descripcion=%s, talla=%s, sexo=%s, precio_venta=%s, estado=%s
            WHERE cod_producto=%s
        """, (descripcion, talla, sexo, precio, estado, cod))
        conn.commit()
        conn.close()

    @staticmethod
    def eliminar_producto(cod):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("DELETE FROM Producto_Terminado WHERE cod_producto=%s", (cod,))
        conn.commit()
        conn.close()
    @staticmethod
    def actualizar_stock(cod, cant):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""
            UPDATE Producto_Terminado 
            SET cantidad_existente = cantidad_existente + %s
            WHERE cod_producto = %s
        """, (cant, cod))
        conn.commit()
        conn.close()

    # ---------------- PROVEEDORES ----------------
    @staticmethod
    def obtener_proveedores():
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("SELECT nit, nombre, telefono FROM Proveedor")
        datos = cur.fetchall()
        conn.close()
        return datos

    @staticmethod
    def agregar_proveedor(nit, nombre, tel):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO Proveedor(nit, nombre, telefono) VALUES (%s,%s,%s)",
            (nit, nombre, tel)
        )
        conn.commit()
        conn.close()

    @staticmethod
    def modificar_proveedor(nit, nombre, telefono, direccion=None, contacto=None):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""
            UPDATE Proveedor
            SET nombre=%s, telefono=%s, direccion=%s, nombre_contacto=%s
            WHERE nit=%s
        """, (nombre, telefono, direccion, contacto, nit))
        conn.commit()
        conn.close()

    @staticmethod
    def eliminar_proveedor(nit):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("DELETE FROM Proveedor WHERE nit=%s", (nit,))
        conn.commit()
        conn.close()

    # ---------------- PEDIDOS ----------------
    @staticmethod
    def crear_pedido(num, fecha, estado, abono, cliente, usuario):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO Pedido(num_pedido, fecha_encargo, estado, abono, documento_cliente, id_usuario)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (num, fecha, estado, abono, cliente, usuario))
        conn.commit()
        conn.close()


    # ---------------- FACTURAS ----------------
    @staticmethod
    def crear_factura(num_fact, fecha, total, pedido):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO Factura(num_factura, fecha, total, num_pedido)
            VALUES (%s, %s, %s, %s)
        """, (num_fact, fecha, total, pedido))
        conn.commit()
        conn.close()

    # ================= MATERIA PRIMA =================
    @staticmethod
    def obtener_materias_primas():
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""
            SELECT cod_material, tipo, descripcion, cantidad_existente, unidad_medida
            FROM Materia_Prima
        """)
        datos = cur.fetchall()
        conn.close()
        return datos

    @staticmethod
    def agregar_materia_prima(cod, tipo, descripcion, cantidad, unidad):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO Materia_Prima
            (cod_material, tipo, descripcion, cantidad_existente, unidad_medida)
            VALUES (%s, %s, %s, %s, %s)
        """, (cod, tipo, descripcion, cantidad, unidad))
        conn.commit()
        conn.close()

    @staticmethod
    def modificar_materia_prima(cod_material, tipo, descripcion, cantidad, unidad):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""
            UPDATE Materia_Prima
            SET tipo = %s,
                descripcion = %s,
                cantidad_existente = %s,
                unidad_medida = %s
            WHERE cod_material = %s
        """, (tipo, descripcion, cantidad, unidad, cod_material))
        conn.commit()
        conn.close()

    @staticmethod
    def eliminar_materia_prima(cod_material):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""
            DELETE FROM Materia_Prima
            WHERE cod_material = %s
        """, (cod_material,))
        conn.commit()
        conn.close()

    @staticmethod
    def eliminar_proveedor(nit):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("DELETE FROM Proveedor WHERE nit=%s", (nit,))
        conn.commit()
        conn.close()

    # ---------------- PEDIDOS ----------------
    @staticmethod
    def crear_pedido(num, fecha_encargo, fecha_entrega, estado, abono, medidas, cliente, usuario):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO Pedido(
                num_pedido, fecha_encargo, fecha_entrega,
                estado, abono, anotaciones_medidas,
                documento_cliente, id_usuario
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (num, fecha_encargo, fecha_entrega, estado, abono, medidas, cliente, usuario))
        conn.commit()
        conn.close()

    # ---------------- FACTURAS / ENTREGA ----------------
    @staticmethod
    def facturar_pedido(num_factura, num_pedido):
        """
        1) Calcula total del pedido
        2) Inserta factura
        3) Marca pedido como 'Entregado'
        4) Descuenta inventario de Producto_Terminado según Incluye
        Todo en una transacción.
        """
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        try:
            # total del pedido
            cur.execute("""
                SELECT SUM(pt.precio_venta * i.cantidad)
                FROM Incluye i
                JOIN Producto_Terminado pt ON pt.cod_producto = i.cod_producto
                WHERE i.num_pedido = %s
            """, (num_pedido,))
            total = cur.fetchone()[0]

            if total is None:
                raise Exception("El pedido no tiene productos en Incluye.")

            # insertar factura (num_pedido es UNIQUE en tabla, evita duplicados)
            cur.execute("""
                INSERT INTO Factura(num_factura, fecha, total, num_pedido)
                VALUES (%s, NOW(), %s, %s)
            """, (num_factura, total, num_pedido))

            # descontar inventario
            cur.execute("""
                UPDATE Producto_Terminado pt
                SET cantidad_existente = pt.cantidad_existente - i.cantidad
                FROM Incluye i
                WHERE pt.cod_producto = i.cod_producto
                  AND i.num_pedido = %s
            """, (num_pedido,))

            # marcar pedido entregado
            cur.execute("""
                UPDATE Pedido
                SET estado = 'Entregado'
                WHERE num_pedido = %s
            """, (num_pedido,))

            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

        # ---------------- PEDIDOS / INCLUYE ----------------

    @staticmethod
    def agregar_producto_a_pedido(num_pedido, cod_producto, cantidad):
        conn = ConexionDB.conectar()
        cur = conn.cursor()

        cur.execute("""
               INSERT INTO Incluye(num_pedido, cod_producto, cantidad)
               VALUES (%s, %s, %s)
           """, (num_pedido, cod_producto, cantidad))

        conn.commit()
        conn.close()

    # ----------------- INFORMES -------------------

    # ----------------- INFORME 1 ------------------
    @staticmethod
    def productos_pendientes():
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""
        SELECT 
            pe.num_pedido as numero_de_pedido,
            pe.fecha_encargo as fecha_de_encargo,
            pr.descripcion,
            i.cantidad
        FROM Pedido pe
        JOIN Incluye i ON pe.num_pedido = i.num_pedido
        JOIN Producto_Terminado pr ON i.cod_producto = pr.cod_producto
        WHERE pe.estado <> 'Entregado'
        ORDER BY pe.fecha_encargo
        """)
        datos = cur.fetchall()
        conn.close()
        return datos
    # ----------------- INFORME 2 ------------------
    @staticmethod
    def productos_pendientes_por_cliente():
        conn = ConexionDB.conectar()
        cur = conn.cursor()

        cur.execute("""
        SELECT 
            c.nombre_completo as nombre_completo,
            pe.num_pedido as numero_pedido,
            pr.descripcion,
            i.cantidad,
            pe.estado
        FROM Cliente c
        JOIN Pedido pe ON c.documento = pe.documento_cliente
        JOIN Incluye i ON pe.num_pedido = i.num_pedido
        JOIN Producto_Terminado pr ON i.cod_producto = pr.cod_producto
        WHERE pe.estado <> 'Entregado'
        ORDER BY c.nombre_completo, pe.num_pedido""")
        datos = cur.fetchall()
        conn.close()
        return datos

    # ----------------- INFORME 3 ------------------
    @staticmethod
    @staticmethod
    def stock_real_productos():
        conn = ConexionDB.conectar()
        cur = conn.cursor()

        cur.execute("""
            SELECT
                pr.cod_producto,
                pr.descripcion,
                pr.cantidad_existente,
                COALESCE(SUM(i.cantidad), 0) AS cantidad_encargada,
                pr.cantidad_existente - COALESCE(SUM(i.cantidad), 0) AS stock_real
            FROM Producto_Terminado pr
            LEFT JOIN Incluye i 
                ON pr.cod_producto = i.cod_producto
            LEFT JOIN Pedido p 
                ON i.num_pedido = p.num_pedido
                AND p.estado <> 'Entregado'
            GROUP BY pr.cod_producto, pr.descripcion, pr.cantidad_existente
            ORDER BY pr.cod_producto;
        """)

        datos = cur.fetchall()
        conn.close()
        return datos
    # ----------------- INFORME 4 ------------------
    @staticmethod
    def listar_colegios_con_uniformes():
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""
            SELECT DISTINCT 
                c.id_colegio,
                c.nombre,
                c.direccion,
                c.telefono
            FROM Colegio c
            JOIN Pieza_Uniforme p
                ON c.id_colegio = p.id_colegio
            ORDER BY c.nombre;
        """)
        datos = cur.fetchall()
        conn.close()
        return datos

    # ----------------- INFORME 5 ------------------
    @staticmethod
    def obtener_uniforme_de_colegio(id_colegio):
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""
            SELECT 
                p.id_pieza,
                p.tipo_pieza,
                p.color,
                p.tipo_tela,
                p.lleva_bordado,
                p.lugar_bordado,
                p.tipo_estampado,
                p.borde_mangas,
                p.borde_cuello
            FROM Pieza_Uniforme p
            WHERE p.id_colegio = %s
            ORDER BY p.tipo_pieza;
        """, (id_colegio,))
        datos = cur.fetchall()
        conn.close()
        return datos
    # ----------------- INFORME 7 ------------------
    @staticmethod
    def total_vendido_por_colegio():
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""
            SELECT 
                c.id_colegio,
                c.nombre AS nombre_colegio,
                SUM(i.cantidad) AS total_vendido
            FROM Colegio c
            JOIN Pieza_Uniforme p
                ON c.id_colegio = p.id_colegio
            JOIN Producto_Terminado pt
                ON p.id_pieza = pt.id_pieza
            JOIN Incluye i
                ON pt.cod_producto = i.cod_producto
            JOIN Factura f
                ON f.num_pedido = i.num_pedido
            GROUP BY c.id_colegio, c.nombre
            ORDER BY total_vendido DESC;
        """)
        datos = cur.fetchall()
        conn.close()
        return datos

    #------------------ INFORME 8 ------------------------
    @staticmethod
    def productos_mas_vendidos():
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""
            SELECT SUM(total) AS total_ventas
            FROM Factura;
            """)
        datos = cur.fetchall()
        conn.close()
        return datos

    #------------------ INFORME 9 ------------------------

    @staticmethod
    def clientes_con_mas_compras():
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""
            SELECT 
                c.documento,
                c.nombre_completo,
                COUNT(f.num_factura) AS compras_realizadas
            FROM Cliente c
            JOIN Pedido p 
                ON c.documento = p.documento_cliente
            JOIN Factura f 
                ON f.num_pedido = p.num_pedido
            GROUP BY c.documento, c.nombre_completo
            ORDER BY compras_realizadas DESC;        
        """)
        datos = cur.fetchall()
        conn.close()
        return datos

    #------------------ INFORME 10 ------------------------

    @staticmethod
    def productos_bajo_stock():
        conn = ConexionDB.conectar()
        cur = conn.cursor()
        cur.execute("""
            SELECT
                cod_producto,
                descripcion,
                cantidad_existente
            FROM Producto_Terminado
            WHERE cantidad_existente < 10
            ORDER BY cantidad_existente ASC;
            """)
        datos = cur.fetchall()
        conn.close()
        return datos