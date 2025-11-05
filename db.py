import motor.motor_asyncio

#MONGO_URL = "mongodb://localhost:27017"  # Cambia si usas Atlas

MONGO_URL = "mongodb+srv://Yonaiker:0139stiw15cd@proyectoiec.es90nbz.mongodb.net/?appName=ProyectoIEC"

client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_URL)

# Selecciona la base de datos
db = client.miDB