from http.server import BaseHTTPRequestHandler, HTTPServer
import psycopg2
import os

DB_HOST = os.getenv("DB_HOST", "192.168.56.104")
DB_NAME = os.getenv("DB_NAME", "hrmsdb")
DB_USER = os.getenv("DB_USER", "hrms_app")
DB_PASSWORD = os.getenv("DB_PASSWORD")


def get_employees():
    conn = psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )

    cursor = conn.cursor()

    cursor.execute("""
        SELECT employee_id, first_name, last_name,
               email, department, salary
        FROM employees
        ORDER BY employee_id
    """)

    employees = cursor.fetchall()

    cursor.close()
    conn.close()

    return employees


class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/":

            response = """
            <html>
            <head>
                <title>HRMS Application</title>
            </head>
            <body>
                <h1>HRMS Application</h1>
                <p>Application is running inside Docker.</p>
                <p>PostgreSQL database connection is configured.</p>
                <a href="/employees">View Employees</a>
            </body>
            </html>
            """

        elif self.path == "/employees":

            try:
                employees = get_employees()

                rows = ""

                for employee in employees:
                    rows += f"""
                    <tr>
                        <td>{employee[0]}</td>
                        <td>{employee[1]} {employee[2]}</td>
                        <td>{employee[3]}</td>
                        <td>{employee[4]}</td>
                        <td>{employee[5]}</td>
                    </tr>
                    """

                response = f"""
                <html>
                <head>
                    <title>Employees</title>
                </head>
                <body>

                    <h1>Employee List</h1>

                    <table border="1" cellpadding="10">

                        <tr>
                            <th>ID</th>
                            <th>Name</th>
                            <th>Email</th>
                            <th>Department</th>
                            <th>Salary</th>
                        </tr>

                        {rows}

                    </table>

                    <br>

                    <a href="/">Home</a>

                </body>
                </html>
                """

            except Exception as e:

                response = f"""
                <html>
                <body>
                    <h1>Database Connection Error</h1>
                    <p>{e}</p>
                </body>
                </html>
                """

        else:

            response = """
            <html>
            <body>
                <h1>404 - Page Not Found</h1>
            </body>
            </html>
            """

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        self.wfile.write(response.encode())


server = HTTPServer(("0.0.0.0", 8080), MyHandler)

print("HRMS Application started on port 8080")

server.serve_forever()
