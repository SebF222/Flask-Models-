from datetime import date
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import String, Date, ForeignKey, Float, Table, Integer, Column

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(model_class=Base)

db.init_app(app)


ticket_mechanics = Table(
    'ticket_mechanic',
    Base.metadata,
    Column('ticket_id', Integer, primary_key=True),
    Column('mechanic_id', Integer, ForeignKey('mechanics.id'), nullable=False, unique=True)
)

class Customers(Base):
    __tablename__ = 'customers'

    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(250), nullable=False)
    last_name: Mapped[str] = mapped_column(String(250), nullable=False)
    email: Mapped[str] = mapped_column(String(360), unique=True, nullable=False)
    phone: Mapped[str] = mapped_column(String(12), unique=True, nullable=False)
    address: Mapped[str] = mapped_column(String(1000), nullable=True)

    Service_tickets: Mapped[list['Service_tickets']] = relationship('Service_tickets', back_populates='Customers')



class Service_tickets(Base):
    __tablename__ = 'service_tickets'

    id: Mapped[int] = mapped_column(primary_key=True)
    customers_id: Mapped[int] = mapped_column(ForeignKey('customers.id'), nullable=False)
    description: Mapped[str] = mapped_column(String(500))
    price: Mapped[float] = mapped_column(Float)
    vin: Mapped[str] = mapped_column(String(17), unique=True, nullable=False)


    Customers: Mapped[list['Customers']] = relationship('Customers', back_populates='Service_tickets')

    Mechanics: Mapped[list['Mechanics']] = relationship(
        'Mechanics',
        secondary=ticket_mechanics,
        back_populates='Service_tickets'
    )

class Mechanics(Base):
    __tablename__ = 'mechanics'

    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(250), nullable=False)
    last_name: Mapped[str] = mapped_column(String(250), nullable=False)
    email: Mapped[str] = mapped_column(String(360), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(15), nullable=False)
    salary: Mapped[float] = mapped_column(Float, nullable=False)
    address: Mapped[str] = mapped_column(String(1000), nullable=False)


    Service_tickets: Mapped[list['Service_tickets']] = relationship(
        'Service_tickets',
        secondary=ticket_mechanics,
        back_populates='Mechanics'
    )


with app.app_context():
    db.create_all()

app.run
