from sqlalchemy import Column, Integer, String, Table
from db import metadata

users = Table(
    "Users",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("username", String(50), unique=True, index=True, nullable=False),    
    Column("email", String, unique=True,nullable=False),
    Column("password", String)
)  







