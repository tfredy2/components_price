import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

load_dotenv()  # Cargar variables del .env

class SqlAlchemyConnection:
    def __init__(self):
        self.server = os.getenv("SQL_SERVER")
        self.database = os.getenv("SQL_DATABASE")
        self.username = os.getenv("SQL_USERNAME")
        self.password = os.getenv("SQL_PASSWORD")
        self.driver = os.getenv("SQL_DRIVER", "ODBC Driver 17 for SQL Server")
        self.trusted_connection = os.getenv("SQL_TRUSTED_CONNECTION", "False").lower() == "true"
        self.engine = None
        self.Session = None
        self.session = None
        self._create_engine()

    def _create_engine(self):
        if self.trusted_connection:
            conn_str = f"mssql+pyodbc://@{self.server}/{self.database}?driver={self.driver.replace(' ', '+')}&trusted_connection=yes"
        else:
            conn_str = f"mssql+pyodbc://{self.username}:{self.password}@{self.server}/{self.database}?driver={self.driver.replace(' ', '+')}"

        self.engine = create_engine(conn_str, echo=False, future=True)
        self.Session = sessionmaker(bind=self.engine)
        print(f"Conexión establecida a la base de datos {self.database} en el servidor {self.server}.")

    def __enter__(self):
        self.session = self.Session()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            if exc_type is None:
                self.session.commit()
            else:
                self.session.rollback()
            self.session.close()

    # Ejecutar consulta ORM o SQL crudo
    def execute_query(self, query, params=None):
        if params is None:
            params = {}
        return self.session.execute(text(query), params)

    # Ejecutar Stored Procedure
    def execute_sp(self, sp_name, params=None):
        if params is None:
            params = {}
        # Crear la cadena de parámetros
        param_str = ", ".join([f":{k}" for k in params.keys()])
        sql = f"EXEC {sp_name} {param_str}" if param_str else f"EXEC {sp_name}"
        return self.session.execute(text(sql), params)
