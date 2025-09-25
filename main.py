import os
import sys
import pymssql
from dotenv import load_dotenv


class ConnectionTester:
    def __init__(self):
        self.connection = None
        self.cursor = None

    def run(self):
        print("SQL Server Connection Tester using pymssql")
        print("=" * 68)

        if not self.is_pymssql_installed():
            sys.exit(1)

        if not self.is_dot_env_file_exists():
            sys.exit(1)

        self.load_dot_env_file()
        self.print_connection_variables()
        self.connect_to_database()

        if self.cursor:
            self.get_version()
            self.get_server_name()
            self.list_databases()
            self.close_connection()

    def is_pymssql_installed(self):
        try:
            import pymssql
            print("[INFO] Pymssql is installed")
            return True
        except ImportError:
            print("[ERROR] Pymssql is not installed")
            return False

    def is_dot_env_file_exists(self):
        if not os.path.exists('.env'):
            print("[ERROR] File .env is not found")
            return False
        return True

    def load_dot_env_file(self):
        load_dotenv()

    def print_connection_variables(self):
        print("[INFO] Connection configuration:")
        print(f"\t- Server: {os.getenv('SERVER')}")
        print(f"\t- Database: {os.getenv('DATABASE')}")
        print(f"\t- Username: {os.getenv('USERNAME')}")
        print(f"\t- Port: {os.getenv('PORT')}")

    def connect_to_database(self):
        try:
            self.connection = pymssql.connect(
                server=os.getenv('SERVER'),
                user=os.getenv('USERNAME'),
                password=os.getenv('PASSWORD'),
                database=os.getenv('DATABASE'),
                port=os.getenv('PORT'),
                timeout=10,
                login_timeout=10
            )
            self.cursor = self.connection.cursor()

            print("[INFO] Successfully connected to SQL Server")

        except Exception as e:
            print(f"[ERROR] Failed to connect to SQL Server: {e}")

    def get_version(self):
        try:
            self.cursor.execute("SELECT @@VERSION as version")
            version = self.cursor.fetchone()[0]
            print(f"[INFO] Version: {version}")
        except Exception as e:
            print(f"[ERROR] Failed to get version: {e}")

    def get_server_name(self):
        try:
            self.cursor.execute("SELECT @@SERVERNAME as server_name")
            server_name = self.cursor.fetchone()[0]
            print(f"[INFO] Server name: {server_name}")
        except Exception as e:
            print(f"[ERROR] Failed to get server name: {e}")

    def list_databases(self):
        try:
            self.cursor.execute("SELECT name, state_desc, create_date FROM sys.databases ORDER BY name")
            databases = self.cursor.fetchall()
            print(f"[INFO] Databases:")
            for database in databases:
                print(f"\t- {database[0]}")
        except Exception as e:
            print(f"[ERROR] Failed to list databases: {e}")

    def close_connection(self):
        try:
            if self.cursor:
                self.cursor.close()
            if self.connection:
                self.connection.close()
            print("[INFO] Connection closed successfully")
        except Exception as e:
            print(f"[ERROR] Failed to close connection: {e}")


if __name__ == "__main__":
    tester = ConnectionTester()
    tester.run()
