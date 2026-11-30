package id.ac.polinema;

import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;
import java.sql.Statement;

/**
 * Checks the MySQL and PostgreSQL information of the Meeting 15 slides against
 * a running server.
 *
 * <pre>
 * mvn -q compile exec:java -Dexec.mainClass=id.ac.polinema.EngineDemo \
 *     -Dexec.args="jdbc:postgresql://localhost:5432/campus app secret"
 * </pre>
 */
public class EngineDemo {

    public static void main(String[] args) throws SQLException {
        String url = args[0];
        String user = args[1];
        String password = args[2];

        try (Connection conn = DriverManager.getConnection(url, user, password)) {
            System.out.println("Connected: " + !conn.isClosed() + " ("
                    + conn.getMetaData().getDatabaseProductName() + " "
                    + conn.getMetaData().getDatabaseProductVersion() + ")");
        }
        run(url, user, password, "DROP TABLE IF EXISTS students");
        run(url, user, password, "DROP TABLE IF EXISTS text_key");
        attempt(url, user, password, "TEXT primary key",
                "CREATE TABLE text_key (nim TEXT PRIMARY KEY)");

        StudentRepository repository = new JdbcStudentRepository(url, user, password);
        Student nadia = new Student("254107020001", "Nadia", 2025,
                "Informatics Engineering", "Female");
        repository.insert(nadia);
        System.out.println("Rows after insert: " + repository.findAll().size());
        try {
            repository.insert(nadia);
        } catch (SQLException e) {
            System.out.println("Insert same NIM again: " + e.getMessage().split("\n")[0]);
        }
        Student renamed = new Student("254107020001", "Nadia Putri", 2025,
                "Informatics Engineering", "Female");
        System.out.println("Update rows: " + repository.update(renamed));
        System.out.println("Read back: " + repository.findAll().get(0));
        System.out.println("Safe deactivate for injection input: "
                + repository.deactivate("' OR '1'='1"));

        String values = "INTO students (nim, name, year, program, gender) "
                + "VALUES ('254107020001', 'Nadia', 2025, 'x', 'Female')";
        attempt(url, user, password, "INSERT OR REPLACE", "INSERT OR REPLACE " + values);
        attempt(url, user, password, "REPLACE INTO", "REPLACE " + values);
        attempt(url, user, password, "ON DUPLICATE KEY UPDATE",
                "INSERT " + values + " ON DUPLICATE KEY UPDATE name = 'Nadia'");
        attempt(url, user, password, "ON CONFLICT",
                "INSERT " + values + " ON CONFLICT (nim) DO UPDATE SET name = 'Nadia'");
        System.out.println("Deactivate rows: "
                + repository.deactivate("254107020001"));
        System.out.println("Read back: " + repository.findAll().get(0));
    }

    /** The server example of the slides, kept here so it is compile-checked. */
    static StudentRepository serverExample() throws SQLException {
        String url = "jdbc:postgresql://localhost:5432/campus";
        String password = System.getenv("DB_PASSWORD");
        StudentRepository repository =
                new JdbcStudentRepository(url, "app", password);
        return repository;
    }

    private static void run(String url, String user, String password, String sql)
            throws SQLException {
        try (Connection conn = DriverManager.getConnection(url, user, password);
                Statement stmt = conn.createStatement()) {
            stmt.execute(sql);
        }
    }

    private static void attempt(String url, String user, String password,
            String label, String sql) {
        try {
            run(url, user, password, sql);
            System.out.println(label + ": OK");
        } catch (SQLException e) {
            System.out.println(label + ": error, " + e.getMessage().split("\n")[0]);
        }
    }
}
