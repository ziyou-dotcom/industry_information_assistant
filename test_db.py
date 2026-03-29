import os
# Clear any environment variables that might cause issues
for key in list(os.environ.keys()):
    if 'PGSYSCONFDIR' in key or 'PG' in key.upper():
        del os.environ[key]

os.environ['PGSSLMODE'] = 'disable'
os.environ['PGCONNECT_TIMEOUT'] = '10'

import psycopg2
from urllib.parse import quote_plus

# Use URL format
password = quote_plus('postgres123')
dsn = f"postgresql://postgres:{password}@127.0.0.1:5432/industry_assistant"

try:
    conn = psycopg2.connect(dsn)
    print('Database connection successful!')
    conn.close()
except Exception as e:
    print(f'Error: {type(e).__name__}: {e}')
