
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

CFG = dict(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

def get_conn():
    return psycopg2.connect(**CFG)

def add_employee( first_name: str, last_name: str, age: int, salary: float) -> int:
    sql = """
    INSERT INTO employees( first_name, last_name, age, salary)
    VALUES (%s, %s, %s, %s) RETURNING id;
    """
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute(sql, (first_name, last_name, age, salary))
        return cur.fetchone()[0]

def get_all_employees():
    sql = "SELECT id, first_name, last_name, age, salary FROM employees ORDER BY id;"
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute(sql)
        rows = cur.fetchall()
        return [
            {"id": r[0], "first_name": r[1], "last_name": r[2], "age": r[3], "salary": float(r[4])}
            for r in rows
        ]

def delete_employee_by_id(emp_id: int) -> int:
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("DELETE FROM employees WHERE id=%s;", (emp_id,))
        return cur.rowcount

def get_median_age():
    sql = "SELECT percentile_disc(0.5) WITHIN GROUP (ORDER BY age) FROM employees;"
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute(sql)
        return cur.fetchone()[0]

def get_median_salary():
    sql = "SELECT percentile_disc(0.5) WITHIN GROUP (ORDER BY salary) FROM employees;"
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute(sql)
        val = cur.fetchone()[0]
        return float(val) if val is not None else None