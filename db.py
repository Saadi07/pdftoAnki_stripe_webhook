import pymongo
import sys
from config.logger import logger
from config.configuration import DB_HOST , DB_PORT
try:
    # client = MongoClient("mongodb://localhost:27017/",maxPoolSize=30)
    myclient = pymongo.MongoClient(f"mongodb://{DB_HOST}:{DB_PORT}/",maxPoolSize=10,serverSelectionTimeoutMS=2000)
    try:
        db = myclient["PDF2ANKI01"]
        column = db["db_connections"]
        document = {"user_id": 1, "user": "test"}
        column.insert_one(document)
    except:
        pass
    
    server_info = myclient.server_info()
    logger.info("Database connected")
   
except Exception as e:
    logger.error(f"Cannot connect to database : {e}")
    sys.exit("Exiting the code as database is not available")
