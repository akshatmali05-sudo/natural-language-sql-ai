
from database import get_schema, execute_query
from sql_generator import generate_sql

# Get database structure
schema = get_schema()

print("DATABASE SCHEMA:")
print(schema)

# Ask a question
question = "Show the top 5 students with the highest marks"

# Generate SQL using AI
sql = generate_sql(question, schema)

print("\nGENERATED SQL:")
print(sql)

# Execute the generated SQL
columns, results = execute_query(sql)

print("\nQUERY RESULTS:")
print(columns)

for row in results:
    print(row)
