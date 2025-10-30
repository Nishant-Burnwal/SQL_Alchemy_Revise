from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base

# Step 1: Define the database connection
DATABASE_URL = "mysql+pymysql://root:Mysql%2310@localhost/"
engine = create_engine(DATABASE_URL, echo=True)

Base = declarative_base()

# Step 2: Define the Employee model
class Employee(Base):
    __tablename__ = 'employees'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), nullable=False)
    department = Column(String(50), nullable=False)
    salary = Column(Integer, nullable=False)
    
# Step 3: Create the table in the database
Base.metadata.create_all(engine)

# Step 4: Create a session
Session = sessionmaker(bind=engine)
session = Session()

# Step 5: Insert a new employee record
new_employee = Employee(name="John Doe", department="Engineering", salary=75000)
session.add(new_employee)
session.commit()

# Step 6: Query all employee records
for employee in session.query(Employee).filter(Employee.salary > 50000):
    print(f"ID: {employee.id}, Name: {employee.name}, Department: {employee.department}, Salary: {employee.salary}")