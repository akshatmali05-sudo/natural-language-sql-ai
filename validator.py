
import sqlglot
from sqlglot import exp


def validate_sql(sql):
    # Remove markdown formatting if the AI adds it
    sql = sql.strip()

    if sql.startswith("```"):
        sql = sql.replace("```sql", "").replace("```", "").strip()

    try:
        statements = sqlglot.parse(sql, read="sqlite")

        # Only one SQL statement is allowed
        if len(statements) != 1 or statements[0] is None:
            return False, "Only one SQL statement is allowed."

        query = statements[0]

        # Allow SELECT queries only
        if not isinstance(query, (exp.Select, exp.Union)):
            return False, "Only SELECT queries are allowed."

        # Reject queries containing write operations
        forbidden = (
            exp.Insert,
            exp.Update,
            exp.Delete,
            exp.Drop,
            exp.Alter,
            exp.Create,
            exp.Command,
        )

        if any(query.find_all(*forbidden)):
            return False, "Unsafe SQL operation detected."

        return True, sql

    except Exception:
        return False, "Invalid SQL syntax."
