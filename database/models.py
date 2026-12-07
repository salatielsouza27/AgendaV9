from sqlalchemy import *
from database.connection import Base
class Cliente(Base):
 __tablename__="clientes"
 id=Column(Integer,primary_key=True)
 nome=Column(String)
class Profissional(Base):
 __tablename__="profissionais"
 id=Column(Integer,primary_key=True)
 nome=Column(String)
class Servico(Base):
 __tablename__="servicos"
 id=Column(Integer,primary_key=True)
 descricao=Column(String)
 valor=Column(Float)
