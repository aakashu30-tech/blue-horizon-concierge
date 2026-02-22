import os
import asyncpg
from dotenv import load_dotenv
 
load_dotenv()
 
async def get_db_connection():
    """Return an asyncpg connection to Neon PostgreSQL."""
    return await asyncpg.connect(os.getenv('DATABASE_URL'))
 
async def test_db_connection():
    conn = await get_db_connection()
    version = await conn.fetchval('SELECT version()')
    print(f'Database connection: OK')
    print(f'PostgreSQL version: {version[:40]}...')
    await conn.close()
 
if __name__ == '__main__':
    import asyncio
    asyncio.run(test_db_connection())
