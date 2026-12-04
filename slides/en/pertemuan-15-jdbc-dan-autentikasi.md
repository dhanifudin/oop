---
marp: true
theme: default
paginate: true
size: 16:9
style: |
  section {
    font-family: 'Helvetica Neue', Arial, sans-serif;
    padding: 56px 72px;
    justify-content: center;
  }
  section.lead {
    background: linear-gradient(135deg, #1e3a8a 0%, #1d4ed8 55%, #2563eb 100%);
    color: #fff;
    justify-content: center;
  }
  section.lead h1, section.lead h2, section.lead p {
    color: #fff;
  }
  section.lead a {
    color: #bfdbfe;
  }
  section.divider {
    background: #1d4ed8;
    color: #fff;
  }
  section.divider h1 {
    color: #fff;
    font-size: 2.2em;
  }
  section.divider h2 {
    color: #bfdbfe;
  }
  section.divider p {
    color: #bfdbfe;
  }
  h1 {
    color: #1d4ed8;
    font-size: 1.6em;
  }
  h2 {
    color: #1d4ed8;
  }
  table {
    font-size: 0.72em;
    width: 100%;
  }
  code {
    background: #f1f5f9;
    color: #0f172a;
  }
  .term-box {
    border-left: 6px solid #1d4ed8;
    background: #eff6ff;
    padding: 10px 18px;
    margin: 10px 0;
    font-size: 0.82em;
  }
  .term-box b {
    color: #1d4ed8;
  }
  .tip-box {
    border-left: 6px solid #16a34a;
    background: #f0fdf4;
    padding: 10px 18px;
    margin: 10px 0;
    font-size: 0.8em;
  }
  .warn-box {
    border-left: 6px solid #dc2626;
    background: #fef2f2;
    padding: 10px 18px;
    margin: 10px 0;
    font-size: 0.8em;
  }
  .cols {
    display: flex;
    gap: 28px;
    align-items: center;
  }
  .cols > div {
    flex: 1;
  }
  .cols img {
    display: block;
    margin: 0 auto;
    max-width: 100%;
    max-height: 460px;
  }
  .cols.wide > div:first-child {
    flex: 2;
  }
  .cols.wide > div:last-child {
    flex: 1;
  }
  .cols.wide img {
    max-height: 480px;
  }
  .cols.wide .term-box {
    margin: 0;
  }
  .footnote {
    font-size: 0.55em;
    color: #64748b;
    margin-top: 8px;
  }
  img {
    display: block;
    margin: 0 auto 12px auto;
    max-width: 90%;
    max-height: 420px;
  }
---

<!-- _class: lead -->

# Object-Oriented Programming
## RTI253007 &nbsp;|&nbsp; D-IV Informatics Engineering

Meeting 15: **Persistence with JDBC and an Authentication Mechanism**

Saving the registration form's data to a database, then protecting it with a login

---

## What You Will Learn

- Why the form's data disappears when the application closes, and how a database keeps it
- Basic SQL commands and how to run them from Java through JDBC
- Saving, reading, updating, and deactivating data with `PreparedStatement` and `ResultSet`
- Showing database data in a `JTable`, and shortening the code with Apache Commons DbUtils
- Connecting the same code to server databases: MySQL and PostgreSQL
- A simple login with a hashed password

<div class="tip-box">
Programming exercises for today's material are available in the Practicum: Object-Oriented Programming jobsheet (RTI253008), Meeting 15.
</div>

---

## Today's Session Map

- **Session 1 (50')**: Persistence, SQL, and connecting
- **Session 2 (50')**: Saving and reading data
- **Session 3 (50')**: Updating, deactivating, and displaying data
- **Session 4 (50')**: Login with a hashed password

---

<!-- _class: divider -->

# Part 1
## Persistence, SQL, and Connecting

Session 1 of 4

---

## Form Data Is Lost When the Application Closes

The registration form from Meeting 14 keeps its rows in the table model, which is held in memory (RAM). Memory is like a classroom whiteboard: the writing is wiped off once class ends.

<div class="warn-box">
After the application is closed and opened again, none of the registered students are there.
</div>

---

## Why Does This Matter?

![h:360 Storage in memory is lost when the application restarts, while a database stays intact](../assets/illustrations/persistence-restart.svg)

<div class="term-box">
Almost every application must still have its data after it is closed. Persistence means data lasts longer than the program, usually because it is stored in a database on disk.
</div>

---

## Database, Table, Row, and Column

A database is like a filing cabinet. A table is one drawer, a row is one form, and a column is one field on the form.

| nim | name | year | program | gender | status |
|---|---|---|---|---|---|
| 254107020001 | Nadia | 2025 | Informatics Engineering | Female | Active |
| 254107020002 | Budi | 2025 | Digital Business | Male | Active |

<div class="term-box">
The <code>nim</code> column is the <i>primary key</i>: its value must be unique, so each student can be identified.
</div>

---

## Creating the students Table

```sql
CREATE TABLE IF NOT EXISTS students (
    nim     VARCHAR(20) PRIMARY KEY,
    name    VARCHAR(100) NOT NULL,
    year    INTEGER,
    program VARCHAR(100),
    gender  VARCHAR(10),
    status  VARCHAR(10) DEFAULT 'Active'
)
```

Thanks to `IF NOT EXISTS`, this command is safe to run repeatedly. Because it uses `VARCHAR` types, MySQL and PostgreSQL accept the same command.

---

## The Four Basic SQL Commands

| Command | Use | Example |
|---|---|---|
| `INSERT` | add a row | `INSERT INTO students VALUES (...)` |
| `SELECT` | read rows | `SELECT * FROM students` |
| `UPDATE` | change rows | `UPDATE students SET name = ... WHERE nim = ...` |
| `DELETE` | remove rows | `DELETE FROM drafts WHERE id = ...` |

<div class="tip-box">
The <code>WHERE</code> clause chooses which rows a command affects. Student data is never deleted, so the <code>students</code> table does not use <code>DELETE</code>.
</div>

---

## SQLite and the Maven Dependency

```xml
<dependency>
    <groupId>org.xerial</groupId>
    <artifactId>sqlite-jdbc</artifactId>
    <version>3.45.1.0</version>
</dependency>
```

SQLite keeps a database in one file and needs no server. Java does not include the JDBC library for SQLite, so add it through Maven (in NetBeans: **Properties > Libraries > Add Dependency**).

---

## The JDBC Chain

![h:380 A Java application opens a Connection, prepares a PreparedStatement, sends it to the database, then receives a ResultSet or a row count](../assets/illustrations/jdbc-chain.svg)

JDBC is Java's built-in API for communicating with a database using SQL commands.

---

## Code Example: Opening a Connection

```java
String url = "jdbc:sqlite:students.db";
try (Connection conn = DriverManager.getConnection(url)) {
    System.out.println("Connected: " + !conn.isClosed());
}
```

Trace it: the `url` points to the file `students.db`, which is created if it is missing. Once the connection is open, the program prints `Connected: true`, and the connection closes automatically at the end of the block.

---

## Common Mistake: Forgetting to Close the Connection

<div class="warn-box">
<b>Wrong:</b> opening a <code>Connection</code> without <code>try</code>-with-resources and without <code>close()</code>.
</div>

**Right:** connections, statements, and result sets use system resources. Declare all three inside the `try (...)` parentheses so they close automatically, also when an error occurs.

---

## Exercise

A method opens a `Connection`, runs a query, then finishes without closing it. The method is called thousands of times while the application runs.

What is the risk, and how is it fixed?

---

## Exercise Answer

**A resource leak.** Connections that are never closed pile up until the application slows down or cannot open new connections. To fix it, open the `Connection` inside `try (...)` so it is always closed automatically.

---

## Part 1 Summary

- Data in memory is lost when the application closes; a database keeps it on disk.
- A table has rows and columns; `nim` is the primary key; the four basic commands are `INSERT`, `SELECT`, `UPDATE`, `DELETE`.
- JDBC opens a `Connection` to the database, and `try`-with-resources closes it.

Next: Part 2 saves the student data from the form and reads it back.

---

<!-- _class: divider -->

# Part 2
## Saving and Reading Data

Session 2 of 4

---

## PreparedStatement: A Command with Blanks

Picture a form whose fields are still blank. The command is written first, and the values are filled in afterwards.

<div class="term-box">
Each <code>?</code> is one blank, numbered from 1. Fill in the values with <code>setString</code> or <code>setInt</code>, and do not join them into the command text.
</div>

---

## Code Example: Preparing an INSERT

```java
String sql = "INSERT INTO students (nim, name, year, program, gender) "
        + "VALUES (?, ?, ?, ?, ?)";
try (Connection conn = connect();
        PreparedStatement stmt = conn.prepareStatement(sql)) {
    // fill the five question marks, then execute
}
```

`connect()` is a small method that calls `DriverManager.getConnection(url)`.

---

## Code Example: Filling and Executing

```java
stmt.setString(1, s.getNim());
stmt.setString(2, s.getName());
stmt.setInt(3, s.getYear());
stmt.setString(4, s.getProgram());
stmt.setString(5, s.getGender());
stmt.executeUpdate();
```

`s` is a `Student` object built from the form's input. The `status` column is filled with `Active` automatically.

---

## Trace It: Saving Nadia

1. Numbers 1 to 5 are filled with: `254107020001`, `Nadia`, `2025`, `Informatics Engineering`, `Female`.
2. `executeUpdate()` adds one row and returns `1`.
3. If the same NIM is saved again, Java throws an `SQLException` with the message `A PRIMARY KEY constraint failed`.

---

## Common Mistake: Joining SQL Strings

```java
String sql = "SELECT * FROM students WHERE name = '"
        + name + "'";
```

<div class="warn-box">
<b>Wrong:</b> what the user types is joined straight into the SQL command. If that text contains a piece of SQL, the database runs it too.
</div>

---

## Why Does This Matter? SQL Injection

If `name` is filled with `' OR '1'='1`, the command becomes:

```sql
SELECT * FROM students WHERE name = '' OR '1'='1'
```

In a test with two rows, this command returns both of them, which means all the data can be read. With a `PreparedStatement`, the same input is treated as an ordinary value.

---

## Code Example: Reading Results with ResultSet

```java
try (ResultSet rs = stmt.executeQuery()) {
    while (rs.next()) {
        students.add(toStudent(rs));
    }
}
```

A `ResultSet` works like a pointer that moves row by row. `rs.next()` moves to the next row, and returns `false` when no rows are left.

---

## Code Example: One Row Becomes One Student

```java
return new Student(rs.getString("nim"), rs.getString("name"),
        rs.getInt("year"), rs.getString("program"),
        rs.getString("gender"), rs.getString("status"));
```

Each column is read by its name. After two saves, the result is `254107020001 - Nadia`, then `254107020002 - Budi`.

---

## One Interface for Storage

<div class="cols wide">
<div>

![RegistrationFrame uses the StudentRepository interface implemented by JdbcStudentRepository and DbUtilsStudentRepository](../assets/uml/p15-student-repository.png)

</div>
<div>

The form only knows `StudentRepository` (Dependency Inversion, Meeting 11).

<div class="term-box">
The way data is stored can be replaced, for example with DbUtils, without changing the form's code.
</div>

<div class="tip-box">
There is no delete method: student data is never deleted, only deactivated.
</div>

</div>
</div>

---

## Exercise

The `students` table has three rows, then `findAll()` runs.

How many times does the body of the `while (rs.next())` loop run? What does `findAll()` return if the table is empty?

---

## Exercise Answer

The loop body runs **three times**, once for each row, and `findAll()` returns a list of three `Student` objects. If the table is empty, `rs.next()` is `false` immediately, so the loop does not run and the result is an empty list (not `null`).

---

## Part 2 Summary

- `PreparedStatement` fills the `?` marks with values, so user input cannot change the command.
- `executeUpdate()` is used to add data; `executeQuery()` produces a `ResultSet` read with `while (rs.next())`.
- `StudentRepository` separates the form from the way data is stored.

Next: Part 3 updates and deactivates data, then displays it in a `JTable`.

---

<!-- _class: divider -->

# Part 3
## Updating, Deactivating, and Displaying

Session 3 of 4

---

## Why Does This Matter?

Registration data can still change after it is saved. A mistyped name must be corrected, a student who leaves must be deactivated, and the screen has to follow those changes.

<div class="term-box">
If the table on screen differs from the database, users make decisions based on old data.
</div>

---

## Code Example: Updating Data

```java
String sql = "UPDATE students SET name = ?, year = ? WHERE nim = ?";
// ... prepareStatement(sql), then:
stmt.setString(1, s.getName());
stmt.setInt(2, s.getYear());
stmt.setString(3, s.getNim());
return stmt.executeUpdate();
```

`executeUpdate()` changes the rows that match `WHERE`. The NIM is not changed because it identifies the row.

---

## Deactivate, Do Not Delete

```java
String sql = "UPDATE students SET status = 'Inactive' WHERE nim = ?";
try (Connection conn = connect();
        PreparedStatement stmt = conn.prepareStatement(sql)) {
    stmt.setString(1, nim);
    return stmt.executeUpdate();
}
```

Like an academic archive, student data is kept. Only the status changes to `Inactive`, so the history is not lost (*soft delete*).

---

## executeUpdate Returns the Number of Rows

| Method | NIM | Result |
|---|---|---|
| `update` | `254107020001` (exists) | `1` |
| `update` | `999` (does not exist) | `0` |
| `deactivate` | `254107020002` (exists) | `1` |

<div class="term-box">
A <code>0</code> means that no row matched, and Java does not treat it as an error. Check this value if the user needs to be told.
</div>

---

## Common Mistake: Forgetting WHERE

<div class="warn-box">
<b>Wrong:</b> writing <code>UPDATE students SET status = 'Inactive'</code> without <code>WHERE</code>.
</div>

Without `WHERE`, the command affects every row, so every student becomes `Inactive` at once. Make sure `WHERE nim = ?` is written before running an `UPDATE`.

---

## Showing Data in a JTable

```java
DefaultTableModel model = (DefaultTableModel) studentTable.getModel();
model.setRowCount(0);
for (Student s : repository.findAll()) {
    model.addRow(new Object[]{s.getNim(), s.getName(),
        s.getYear(), s.getProgram(), s.getGender(), s.getStatus()});
}
```

![w:880 The registration table showing two students from the database](../assets/screenshots/pertemuan-15/p15-reg-table.png)

`loadStudents()` empties the table, then fills it from the database (Meeting 14). The table model gains a **Status** column.

---

## Code Example: The Save Button

```java
try {
    repository.insert(student);
    loadStudents();
} catch (SQLException e) {
    showError(e);
}
```

After the data is saved, the table is reloaded from the database. This way the table always matches the database.

---

## Trace It: Save, Close, Open Again

1. The user fills in the form and presses **Save**.
2. `insert` adds a row to `students.db`.
3. `loadStudents()` shows the new row in the table.
4. The application is closed and opened again. The constructor calls `loadStudents()`, and the row is still there.

---

## Showing a Database Error

```java
private void showError(SQLException e) {
    JOptionPane.showMessageDialog(this, e.getMessage(),
            "Database error", JOptionPane.ERROR_MESSAGE);
}
```

![w:1000 A Database error dialog when the same NIM is saved twice](../assets/screenshots/pertemuan-15/p15-reg-db-error.png)

An `SQLException` must be handled. Show its message so the user knows what failed and the program keeps running.

---

## Shorter with DbUtils

```java
String sql = "INSERT INTO students (nim, name, year, program, gender) "
        + "VALUES (?, ?, ?, ?, ?)";
run.update(sql, s.getNim(), s.getName(), s.getYear(),
        s.getProgram(), s.getGender());
```

With Apache Commons DbUtils (dependency `commons-dbutils` 1.8.1), a single `QueryRunner` call opens a connection, fills the `?` marks, runs the command, and closes the connection.

---

## DbUtils: Reading Data

```java
ResultSetHandler<List<Student>> studentList = rs -> {
    List<Student> students = new ArrayList<>();
    while (rs.next()) {
        students.add(JdbcStudentRepository.toStudent(rs));
    }
    return students;
};
```

`run.query(sql, studentList)` runs the `SELECT`, then the handler turns the resulting rows into a list of `Student` objects.

---

## Other Database Engines: MySQL and PostgreSQL

| Item | SQLite | MySQL (and MariaDB) | PostgreSQL |
|---|---|---|---|
| Form | one file | a server | a server |
| Default port | none | `3306` | `5432` |
| Login | none | user and password | user and password |
| Commonly used for | practice, single-computer apps | multi-user web applications | multi-user web applications |

<div class="term-box">
All three are used through JDBC in the same way. They differ in the driver, the URL, the login, and a small part of the SQL.
</div>

---

## Dependencies for MySQL and PostgreSQL

| Engine | groupId | artifactId | version |
|---|---|---|---|
| SQLite | `org.xerial` | `sqlite-jdbc` | `3.45.1.0` |
| MySQL, MariaDB | `com.mysql` | `mysql-connector-j` | `26.10.0` |
| PostgreSQL | `org.postgresql` | `postgresql` | `42.7.15` |

Put the three values into a `<dependency>` as for SQLite, only for the driver of the server you use. In testing, the MySQL driver could also connect to MariaDB, the database that comes with XAMPP.

---

## JDBC URL and Login

| Engine | URL |
|---|---|
| SQLite | `jdbc:sqlite:students.db` |
| MySQL, MariaDB | `jdbc:mysql://localhost:3306/campus` |
| PostgreSQL | `jdbc:postgresql://localhost:5432/campus` |

A server URL contains the engine type, server address, port, and database name. Create the database first (`CREATE DATABASE campus;`), then open the connection with `DriverManager.getConnection(url, user, password)`.

---

## Code Example: Same Repository, Different Server

```java
String url = "jdbc:postgresql://localhost:5432/campus";
String password = System.getenv("DB_PASSWORD");
StudentRepository repository =
        new JdbcStudentRepository(url, "app", password);
```

`JdbcStudentRepository` has a second constructor for a URL, user, and password. The `insert`, `findAll`, `update`, and `deactivate` methods stay the same, and were tried on MySQL 8.4 and PostgreSQL 17.

---

## SQL That Differs

| Need | SQLite | MySQL, MariaDB | PostgreSQL |
|---|---|---|---|
| A `TEXT` primary key | allowed | rejected, use `VARCHAR(20)` | allowed |
| Save or overwrite | `INSERT OR REPLACE` | `ON DUPLICATE KEY UPDATE` or `REPLACE INTO` | `ON CONFLICT (...) DO UPDATE` |

<div class="warn-box">
Saving users in Part 4 uses <code>INSERT OR REPLACE</code>, which works only in SQLite. On a server, use that engine's own command.
</div>

---

## If the Connection Fails

| Cause | MySQL message | PostgreSQL message |
|---|---|---|
| server stopped or wrong port | `Communications link failure` | `Connection ... refused` |
| wrong database name | `Access denied ... to database` | `database "..." does not exist` |
| wrong password | `Access denied for user` | `password authentication failed` |

<div class="tip-box">
The message <code>No suitable driver found</code> means the driver dependency was not added or the URL prefix is wrong.
</div>

---

## Common Mistake: Writing the Password in the Code

<div class="warn-box">
<b>Wrong:</b> <code>new JdbcStudentRepository(url, "app", "secret")</code>. The password spreads with the code and with the zip file you submit.
</div>

**Right:** read the password from an environment variable, for example `System.getenv("DB_PASSWORD")`, or from a configuration file that is not shared. Create a separate database user for the application, and do not use `root` or `postgres`.

---

## Exercise

```java
int row = studentTable.getSelectedRow();
String nim = (String) studentTable.getValueAt(row, 0);
repository.deactivate(nim);
```

The **Deactivate** button from Meeting 14 only changes the Status column in the table. It now calls `repository.deactivate(nim)`, but its code does not call `loadStudents()`. What does the table show, and what does the database hold?

---

## Exercise Answer

In the database the row status is **already `Inactive`**, but the table still shows `Active` because it has not read the database again. Add `loadStudents();` after `repository.deactivate(nim);`. Also make sure the button is enabled only when a row is selected (Meeting 14).

---

## Part 3 Summary

- `UPDATE` uses `WHERE`; student data is not deleted, only deactivated.
- After the data changes, the table is reloaded with `loadStudents()`; an `SQLException` is shown through `JOptionPane`.
- DbUtils shortens JDBC code; for MySQL or PostgreSQL, change the driver, URL, and login.

Next: Part 4 limits the form to legitimate users.

---

<!-- _class: divider -->

# Part 4
## Login with a Hashed Password

Session 4 of 4

---

## Why Does This Matter?

![h:360 Without a login anyone gets full access, while a login gate checks the username and password first](../assets/illustrations/login-gate.svg)

<div class="term-box">
<b>Authentication</b> confirms who the user is. <b>Authorization</b> decides what the user may do. Today we build authentication.
</div>

---

## Hashing: A One-Way Function

Fruit can be made into juice, but juice cannot be turned back into fruit. Hashing works in one direction like that.

<div class="term-box">
The database stores the <i>hash</i> of a password, a string produced by a one-way function. At login, the typed password is hashed the same way, then the two hashes are compared.
</div>

---

## Code Example: PasswordHasher

```java
MessageDigest digest = MessageDigest.getInstance("SHA-256");
byte[] bytes = digest.digest(password.getBytes(StandardCharsets.UTF_8));
StringBuilder hex = new StringBuilder();
for (byte b : bytes) {
    hex.append(String.format("%02x", b));
}
return hex.toString();
```

<div class="warn-box">
SHA-256 is for practice only. Real applications use bcrypt, Argon2, or PBKDF2, which are slow and use a salt.
</div>

---

## Trace It: Saving the admin User

1. `users.save("admin", "secret123")` is called.
2. `PasswordHasher.hash("secret123")` produces text that starts with `fcf730b6d95236ec`.
3. The `users` table stores `admin` together with that hash. The text `secret123` is not stored.
4. The same password always produces the same hash.

---

## Code Example: Finding a User

```java
stmt.setString(1, username);
try (ResultSet rs = stmt.executeQuery()) {
    if (rs.next()) {
        return new User(rs.getString("username"),
                rs.getString("password_hash"));
    }
    return null;
}
```

The command being run is `SELECT * FROM users WHERE username = ?`. If the username is not found, the method returns `null`.

---

## LoginFrame

<div class="cols">
<div>

![A login form with a username and a hidden password](../assets/screenshots/pertemuan-15/p15-reg-login.png)

</div>
<div>

The password field is a `JPasswordField` (Meeting 13), so the typed characters are hidden.

```java
String password = new String(
        passwordField.getPassword());
```

</div>
</div>

---

## Code Example: Checking the Login

```java
User user = users.findByUsername(username);
if (user == null
        || !user.getPasswordHash().equals(PasswordHasher.hash(password))) {
    JOptionPane.showMessageDialog(this, "Invalid username or password.",
            "Login failed", JOptionPane.ERROR_MESSAGE);
    passwordField.setText("");
    return;
}
```

An unregistered username and a wrong password are handled the same way.

---

## Code Example: Opening the Registration Form

```java
dispose();
new RegistrationFrame().setVisible(true);
```

These two lines run only if the check before them passes. The login window closes, then the registration form opens.

<div class="term-box">
<code>dispose()</code> closes the active window and releases its resources.
</div>

---

## Common Mistake: Comparing a Hash with the Real Password

<div class="warn-box">
<b>Wrong:</b> <code>user.getPasswordHash().equals(password)</code> compares a hash with the typed password.
</div>

**Right:** hash the typed password first, then compare with `user.getPasswordHash().equals(PasswordHasher.hash(password))`. The wrong comparison above is almost always `false`, even when the password is correct.

---

## The Application Flow

![h:370 main opens LoginFrame; a match opens RegistrationFrame, otherwise a dialog appears and returns to the login](../assets/illustrations/registration-login-flow.svg)

A wrong username and a wrong password show the same error message, so other people cannot guess which usernames are registered.

---

## Exercise

The user `admin` is registered with the password `secret123`. Someone types the username `admin` and the password `Secret123` (capital S).

What does the login check return, and which message appears?

---

## Exercise Answer

The login is **rejected**. `Secret123` differs from `secret123`, so the hashes differ too. The dialog **Invalid username or password.** appears, the password field is cleared, and the login window stays open.

---

## Part 4 Summary

- A login checks identity before data can be accessed.
- The database stores only hashes, and the login compares a hash with a hash.
- The error message is generic, and SHA-256 here is for practice only.

---

## Meeting 15 Summary

- JDBC saves data to a database through `Connection`, `PreparedStatement`, and `ResultSet`, which are closed with `try`-with-resources.
- The form calls a repository to save, update, deactivate, and reload the table; DbUtils shortens the code.
- The login compares password hashes, so the real password does not need to be stored.

---

<!-- _class: lead -->

# References

Deitel, *Java How to Program*, the JDBC and Security chapters

Oracle Java Tutorials: ["JDBC Basics"](https://docs.oracle.com/javase/tutorial/jdbc/basics/index.html), ["Using Prepared Statements"](https://docs.oracle.com/javase/tutorial/jdbc/basics/prepared.html)

Apache Commons: ["DbUtils"](https://commons.apache.org/proper/commons-dbutils/)

Hands-on practice for this material is available in the Practicum: Object-Oriented Programming (RTI253008) jobsheet, Meeting 15

---

## Group Assignment Stage 3: Screens Connected to a Database

Continue your PBL group's Swing prototype from Meetings 13 and 14.

1. Each member connects their own screen to one SQLite table (MySQL or PostgreSQL is allowed if the PBL product uses it).
2. The screen can add data, show it in a `JTable`, and update or deactivate one row. Build delete only if the application logic needs it.
3. Every value from the user is sent through a `PreparedStatement` (no joined SQL strings).
4. An `SQLException` is shown through `JOptionPane`.

---

## Stage 3: Login, Submission, and Assessment

The group also adds one login screen that appears before the main screen. The password is stored as a hash.

Submit a runnable NetBeans project (zip), the database file or the table creation commands, a screenshot of every screen, and a list of screen owners. Demonstrate: add data, close the application, open it again.

Criteria: data survives a restart, `PreparedStatement` is used, connections are closed, errors are shown, the database password is not written in the code, the login works, and screens are split fairly.
