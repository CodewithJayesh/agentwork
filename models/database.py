from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Global database connection
db = None

def init_db(mongodb_uri):
    """Initialize database connection"""
    global db
    try:
        client = MongoClient(mongodb_uri)
        # Test the connection
        client.admin.command('ping')
        db = client.get_database()
        logger.info("Successfully connected to MongoDB")
        return db
    except ConnectionFailure as e:
        logger.error(f"Failed to connect to MongoDB: {e}")
        raise e

def get_db():
    """Get database instance"""
    if db is None:
        raise Exception("Database not initialized. Call init_db() first.")
    return db
