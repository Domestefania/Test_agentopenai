# test_db.py
from db import get_engine
from sqlalchemy import text

print("🔍 Probando conexión a Azure SQL...")

try:
    print("📡 Obteniendo engine...")
    engine = get_engine()
    print("✅ Engine creado")
    
    print("🔌 Conectando a la base de datos...")
    with engine.connect() as conn:
        print("✅ ¡Conexión exitosa!")
        
        result = conn.execute(text("SELECT @@VERSION"))
        version = result.fetchone()[0]
        print(f"📊 SQL Server: {version[:100]}...")
        
        # Listar tablas
        result = conn.execute(text("""
            SELECT TABLE_NAME 
            FROM INFORMATION_SCHEMA.TABLES 
            WHERE TABLE_TYPE = 'BASE TABLE'
        """))
        tables = [row[0] for row in result.fetchall()]
        print(f"📋 Tablas: {tables}")
        
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()