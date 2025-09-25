## MSSQL Connection Tester

A simple Python utility that verifies a connection to Microsoft SQL Server using `pymssql`.

## Setup

### 1) Clone this repo

```bash
git clone https://github.com/lshung/mssql-connection-tester.git
cd mssql-connection-tester
```

### 2) Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
```

### 4) Create a `.env` file

```bash
cp env.sample .env
```

### 5) Open `.env` and fill in your connection details

```ini
SERVER=your_server
DATABASE=your_database
USERNAME=your_username
PASSWORD=your_password
PORT=your_port
```

## Run

```bash
python main.py
```

On success, you'll see connection info and a list of databases printed to the console.

## Notes

- The default port is 1433 if you did not change it.
- Ensure your network and firewall settings allow outbound connections to the SQL Server host and port.
