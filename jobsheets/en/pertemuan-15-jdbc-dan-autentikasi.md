# Practicum Jobsheet: Meeting 15
## Persistence with JDBC and an Authentication Mechanism

| | |
|---|---|
| **Course** | Practicum: Object-Oriented Programming (RTI253008) |
| **Meeting** | 15 (Week 15) |
| **Duration** | 1 &times; 4 &times; 50' practicum session; 1 &times; 1 &times; 50' independent assignment/report |

## A. Practicum Outcomes

After completing this jobsheet, students will be able to:

1. Replace the `AccountRepository` implementation from in-memory storage to JDBC/SQLite storage, with only small changes to the `Bank` and `BankMiniFrame` that use it (one constructor and one saving method).
2. Explain why a method that changes data (`deposit()`, `withdraw()`, `processMonthEnd()`) must explicitly call storage again on a database-backed store, unlike in-memory storage.
3. Build a simple login mechanism (username and hashed password) that restricts access to `BankMiniFrame` to only the user whose credentials are stored in the database.

## B. Preparation and Prerequisites

- **Tools**: JDK 17 or newer, NetBeans.
- **Project**: this meeting continues the Maven `bank-mini` project from the GUI with NetBeans Matisse (Part 2) topic. Add two dependencies to `pom.xml` (right-click the project > **Properties > Libraries > Add Dependency**): SQLite JDBC Driver (`org.xerial:sqlite-jdbc:3.45.1.0`) and Apache Commons DbUtils (`commons-dbutils:commons-dbutils:1.8.1`), which simplify writing JDBC code in Steps 1 and 2.
- **Bank Mini not finished yet?** Download the Meeting 15 starter from the course materials site, then open it through **File > Open Project** before adding the dependencies.

> **Without NetBeans?** Add both dependencies below manually to `pom.xml`, inside the `<dependencies>` element:
> ```xml
> <dependency>
>   <groupId>org.xerial</groupId>
>   <artifactId>sqlite-jdbc</artifactId>
>   <version>3.45.1.0</version>
> </dependency>
> <dependency>
>   <groupId>commons-dbutils</groupId>
>   <artifactId>commons-dbutils</artifactId>
>   <version>1.8.1</version>
> </dependency>
> ```
> Every work step in this jobsheet can be followed without NetBeans using `mvn -q compile exec:java`. In NetBeans, `LoginFrame` is created as a new **JFrame Form**. Without NetBeans, type `LoginFrame` as an ordinary class from the code in the images.

## C. Work Steps

### Step 1: JdbcAccountRepository, Accounts Stored in a Database

> **Concept Brief: JDBC.** JDBC (Java Database Connectivity) is Java's built-in API for communicating with a relational database through plain SQL commands. It has three main elements. `Connection` is a connection to one database file or server. `Statement`/`PreparedStatement` carries an SQL command; `PreparedStatement` uses a question mark `?` as a value placeholder to stay safe from SQL injection. `ResultSet` holds the result rows of a query, read one at a time through `next()`. SQLite stores an entire database in a single ordinary file on disk (`bankmini.db`) and needs no separate database server, so it suits a practicum exercise.

> **Concept Brief: Apache Commons DbUtils.** When `Connection`, `PreparedStatement`, and `ResultSet` code is written by hand in every method, the code repeats and it is easy to forget to close these objects. `QueryRunner` from Apache Commons DbUtils wraps this pattern: `run.update(sql, params...)` for `INSERT`/`UPDATE`/`CREATE TABLE`, `run.query(sql, handler, params...)` for `SELECT`. `QueryRunner` is built once from a `SQLiteDataSource` (not directly from a `Connection`), so every call to `run.update(...)`/`run.query(...)` gets and closes its own connection. This removes the risk of forgetting to call `close()`.

Since the SOLID Principle and Collections topic, `Bank` has depended on the `AccountRepository` interface, not directly on its concrete implementation (Dependency Inversion Principle). Because of this, in-memory storage can be replaced with JDBC storage by writing a new implementation. The way `Bank` finds and reads accounts does not change; only one extra method is added, explained below. `InMemoryAccountRepository` stays in the project for testing:

![JdbcAccountRepository.java, fields and constructor](../assets/code/pertemuan-15/p15-01-jdbcaccountrepository-construct.png){width=72%}

![JdbcAccountRepository.java, createTableIfNotExists](../assets/code/pertemuan-15/p15-01-jdbcaccountrepository-createtable.png){width=72%}

![JdbcAccountRepository.java, save](../assets/code/pertemuan-15/p15-01-jdbcaccountrepository-save.png){width=72%}

![JdbcAccountRepository.java, findByNumber and findAll](../assets/code/pertemuan-15/p15-01-jdbcaccountrepository-find.png){width=72%}

![JdbcAccountRepository.java, mapRow](../assets/code/pertemuan-15/p15-01-jdbcaccountrepository-maprow.png){width=72%}

![JdbcAccountRepository.java, ResultSetHandler for one row and many rows](../assets/code/pertemuan-15/p15-01-jdbcaccountrepository-handlers.png){width=72%}

The constructor calls `createTableIfNotExists()`, which creates the `accounts` table automatically the first time the database is accessed. This checkpoint therefore needs no separate database setup step. Column `account_type` stores `"SAVINGS"` or `"CHECKING"` so `mapRow()` knows which `Account` subclass to recreate when reading a row.

Update `BankMiniFrame` to use `JdbcAccountRepository`, no longer `InMemoryAccountRepository`:

![BankMiniFrame.java, constructor using JdbcAccountRepository](../assets/code/pertemuan-15/p15-01-bankminiframe-constructor.png){width=72%}

![BankMiniFrame.java, seedSampleAccountsIfEmpty](../assets/code/pertemuan-15/p15-01-bankminiframe-seedifempty.png){width=72%}

The method `seedSampleAccountsIfEmpty()` adds the two sample accounts only if the `accounts` table is still empty. Without this check, both sample accounts would be rewritten with their initial balance every time the application runs. Balance changes from an earlier session would be overwritten, although persistence exists to keep them.

With in-memory storage, a change is "saved" automatically because the changed `Account` object is the same object held in the map. With JDBC storage, changing an `Account` object in memory does not rewrite its row in the database. For this reason, `Bank` gets a new method:

![Bank.java, method saveAccount](../assets/code/pertemuan-15/p15-01-bank-saveaccount.png){width=68%}

![Bank.java, processMonthEnd calling repository.save after interest is applied](../assets/code/pertemuan-15/p15-01-bank-processmonthend.png){width=68%}

`BankMiniFrame` calls `bank.saveAccount(account)` after every successful transaction:

![BankMiniFrame.java, depositButtonActionPerformed calling saveAccount](../assets/code/pertemuan-15/p15-01-bankminiframe-deposithandler.png){width=72%}

![BankMiniFrame.java, withdrawButtonActionPerformed, input validation](../assets/code/pertemuan-15/p15-01-bankminiframe-withdrawhandler-validate.png){width=72%}

![BankMiniFrame.java, withdrawButtonActionPerformed calling withdraw then saveAccount](../assets/code/pertemuan-15/p15-01-bankminiframe-withdrawhandler-call.png){width=72%}

> **Note:** only the `accounts` row is stored. Every `findAccount()` builds a new `Account` object from the row, so `getHistory()` is always empty. Storing the transaction history needs a separate `transactions` table and is not covered in this jobsheet.

> ✅ **Checkpoint:** run **Run Project** (F6), select one of the accounts in the table, click **Deposit...**, then fill in the amount input dialog. After the balance increases, **close the application completely** and run it again. The new balance still shows and does not revert to its original value. This proves that the data is stored in the `bankmini.db` file, not only in memory while the application runs. The `bankmini.db` file is created in the project folder (the working directory of **Run Project**). Deleting it while the application is closed restores the sample accounts and users to their initial state.

> ⚠️ **If it fails:** if the balance reverts to its original value every time the application is run again, check two possibilities: (1) `bank.saveAccount(account)` is actually called after `account.deposit(amount)`/`account.withdraw(amount)`, not just `loadAccounts()`; (2) `seedSampleAccountsIfEmpty()` checks `bank.getAllAccounts().isEmpty()` before adding the sample accounts, instead of adding them unconditionally.

### Step 2: A Simple Login with a Hashed Password

> **Concept Brief: Password Hashing.** Storing a password as-is (plain text) in a database is very risky, because anyone who accesses the database file can read every user's password. Hashing turns a password into a string of random-looking characters (a hash) through a one-way function, so the original password cannot be recovered from the hash. At login, the password the user types is hashed with the same function, then the result is compared with the stored hash. The original password is never stored or compared directly.

Bank Mini uses SHA-256 (available directly through `java.security.MessageDigest`, with no extra dependency) for this exercise:

![PasswordHasher.java](../assets/code/pertemuan-15/p15-02-passwordhasher.png){width=68%}

> ⚠️ **Not for production.** Plain SHA-256 (no salt, a single hash pass) is easily attacked with a rainbow table on a production system. A real application uses an algorithm designed for passwords, such as bcrypt, Argon2, or PBKDF2, which add a random salt and are deliberately made slow to compute. `PasswordHasher` in this jobsheet is simplified for practice and is not ready for use in a real application.

User credentials use the same structure as `AccountRepository` in the SOLID Principle and Collections topic: an interface and an in-memory implementation as a preview, then a JDBC version.

![InMemoryUserRepository.java](../assets/code/pertemuan-15/p15-02-inmemoryuserrepository.png){width=68%}

`InMemoryUserRepository` above shows that, for testing, a `HashMap` is enough to implement `UserRepository`. But since credentials must still exist even after the application closes, this checkpoint uses the JDBC version:

![JdbcUserRepository.java, fields, constructor, and createTableIfNotExists](../assets/code/pertemuan-15/p15-02-jdbcuserrepository-setup.png){width=72%}

![JdbcUserRepository.java, seedDefaultUsers and addUserIfMissing](../assets/code/pertemuan-15/p15-02-jdbcuserrepository-seed.png){width=72%}

`addUserIfMissing()` checks a single username, not the whole table. This way a new user can still be added to a database that already contains older users.

![JdbcUserRepository.java, save and findByUsername](../assets/code/pertemuan-15/p15-02-jdbcuserrepository-find.png){width=72%}

![JdbcUserRepository.java, ResultSetHandler for one User row](../assets/code/pertemuan-15/p15-02-jdbcuserrepository-handler.png){width=72%}

Build a class `LoginFrame` (an ordinary JFrame, a login form: `Username` as a `JTextField`, `Password` as a **`JPasswordField`**, not a plain `JTextField`, so the typed characters are hidden as dots) with one **Login** button. Fill in the button's handler:

![LoginFrame.java, loginButtonActionPerformed](../assets/code/pertemuan-15/p15-02-loginhandler.png){width=75%}

> **Concept Brief: Switching to Another Window.** In the last two lines for a successful login, `dispose()` closes and releases the resources of the currently active `LoginFrame` window, then `new BankMiniFrame().setVisible(true)` creates and displays a new window. Calling `dispose()` and then `new SomeFrame().setVisible(true)` is Swing's standard way to switch windows. The idea was introduced in the GUI with NetBeans Matisse (Part 1) topic, and `LoginFrame` is the first place you practice it. Until now, both parts of the GUI topic opened only one window (`BankMiniFrame`) directly from `Main.java`.

![An empty LoginFrame window before being filled in](../assets/screenshots/pertemuan-15/p15-login-screen.png){width=55%}

![An error dialog after attempting a login with the wrong password](../assets/screenshots/pertemuan-15/p15-login-failed.png){width=55%}

Finally, `Main.java` runs `LoginFrame` first, instead of opening `BankMiniFrame` directly:

![Main.java running LoginFrame](../assets/code/pertemuan-15/p15-02-main.png){width=68%}

<!-- TODO(screenshot): mock-up SVG, not a genuine screenshot. Replace with a genuine BankMiniFrame screenshot once display access is available; see conventions/bank-mini.md, section "Verifikasi visual GUI tanpa NetBeans/X server". -->
![Mock-up of the BankMiniFrame window after a successful login](../assets/uml/p15-window-selected.png){width=60%}

The following diagram summarizes the Bank Mini application flow so far, from `Main.java` to a transaction in `BankMiniFrame`:

![Bank Mini application flow: Main.java, LoginFrame, and BankMiniFrame](../assets/uml/p15-application-flow.png){width=75%}

> ✅ **Checkpoint:** run **Run Project** (F6). The `LoginFrame` window appears first. Try logging in with username `teller1` and a wrong password; an error dialog "Invalid username or password." appears and the login window stays open. Log in again with the correct password, `teller123`; the login window closes and `BankMiniFrame` opens, displaying the account list as usual.

> ⚠️ **If it fails:** if a login with correct credentials is still rejected, check whether the typed password is hashed first through `PasswordHasher.hash()` before being compared, rather than compared directly with `user.getPasswordHash()` (a hash will never match plain text).

## D. Assignment and Deliverables

Submit the following according to the format requested by the instructor:

- Screenshot of the `LoginFrame` window, the error dialog from a failed login attempt, and `BankMiniFrame` after a successful login.
- **Independent assignment:**
  1. Change `BankMiniFrame`'s constructor to accept a `username` parameter, then display `"Bank Mini - Logged in as: <username>"` as the window title. Adjust `LoginFrame` to pass the successfully logged-in username to that constructor (the `new BankMiniFrame()` part of the Login button handler). The diagram below is only a sketch of the constructor to change, not finished code. You decide what goes in its body:

     ![Sketch of the BankMiniFrame constructor accepting a username](../assets/uml/p15-tugas-bankminiframe-constructor.png){width=45%}

  2. Add a second user in `seedDefaultUsers()` (e.g. `teller2` with password `teller456`) with one `addUserIfMissing(...)` line like the first user. Because the check is made per username, the new user is added even when `bankmini.db` already contains `teller1`. The expected result after logging in as the second user:

     <!-- TODO(screenshot): mock-up SVG, not a genuine screenshot. Replace with a genuine BankMiniFrame screenshot once display access is available; see conventions/bank-mini.md, section "Verifikasi visual GUI tanpa NetBeans/X server". -->
     ![Mock-up of the BankMiniFrame window displaying the username in its title after logging in as teller2](../assets/uml/p15-window-logged-in.png){width=60%}

  3. Answer briefly (2 to 3 sentences for each question):
     - (a) why does `seedSampleAccountsIfEmpty()` check whether the table is empty, while `addUserIfMissing()` checks one username at a time? What happens to each if its check is removed?
     - (b) `UserRepository` and `AccountRepository` are two different interfaces, but both follow the same design pattern. Name that pattern, and explain one concrete benefit of following it here.

## E. Grading Criteria

| Component | Weight | Full Criteria (100%) | Minimum Criteria |
|---|---:|---|---|
| Work steps completed | 40% | All steps carried out and functioning | Most steps completed, final result runs |
| Checkpoints verified | 35% | All checkpoints reached and demonstrated (screenshot) | Some checkpoints demonstrated |
| Independent assignment | 25% | Window title and second user correct, conceptual answers accurate | Some of the assignment completed even though answers are incomplete |
