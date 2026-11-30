package id.ac.polinema;

import java.io.File;
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Statement;
import java.util.List;

/** Runs every step shown in the Meeting 15 slides and prints the results. */
public class Demo {

    private static final String DATABASE = "target/demo.db";

    public static void main(String[] args) throws SQLException {
        new File(DATABASE).delete();

        openConnection();

        StudentRepository repository = new JdbcStudentRepository(DATABASE);
        Student nadia = new Student("254107020001", "Nadia", 2025,
                "Informatics Engineering", "Female");
        Student budi = new Student("254107020002", "Budi", 2025,
                "Digital Business", "Male");
        repository.insert(nadia);
        repository.insert(budi);
        print("After two inserts", repository.findAll());

        try {
            repository.insert(nadia);
        } catch (SQLException e) {
            System.out.println("Insert same NIM again: " + e.getMessage());
        }

        Student renamed = new Student("254107020001", "Nadia Putri", 2025,
                "Informatics Engineering", "Female");
        System.out.println("Update rows: " + repository.update(renamed));
        Student unknown = new Student("999", "Nobody", 2025, "-", "-");
        System.out.println("Update unknown NIM rows: " + repository.update(unknown));
        System.out.println("Deactivate rows: " + repository.deactivate("254107020002"));
        print("Before restart", repository.findAll());

        StudentRepository afterRestart = new JdbcStudentRepository(DATABASE);
        print("After restart", afterRestart.findAll());

        String input = "' OR '1'='1";
        System.out.println("Unsafe search rows: " + unsafeSearch(input));
        System.out.println("Safe deactivate rows for the same input: "
                + repository.deactivate(input));

        StudentRepository dbUtils = new DbUtilsStudentRepository(DATABASE);
        dbUtils.insert(new Student("254107020003", "Sari", 2025,
                "Informatics Engineering", "Female"));
        System.out.println("DbUtils deactivate rows: "
                + dbUtils.deactivate("254107020003"));
        print("Through DbUtils", dbUtils.findAll());

        UserRepository users = new UserRepository(DATABASE);
        users.save("admin", "secret123");
        System.out.println("Stored hash starts with: "
                + users.findByUsername("admin").getPasswordHash().substring(0, 16));
        System.out.println("Correct password: " + canLogin(users, "admin", "secret123"));
        System.out.println("Wrong password: " + canLogin(users, "admin", "secret124"));
        System.out.println("Unknown user: " + canLogin(users, "nadia", "secret123"));
    }

    /** The first connection example of the slides (creates students.db). */
    private static void openConnection() throws SQLException {
        String url = "jdbc:sqlite:students.db";
        try (Connection conn = DriverManager.getConnection(url)) {
            System.out.println("Connected: " + !conn.isClosed());
        }
    }

    /** Deliberately unsafe: the input becomes part of the SQL command. */
    private static int unsafeSearch(String name) throws SQLException {
        String sql = "SELECT * FROM students WHERE name = '" + name + "'";
        int rows = 0;
        try (Connection conn = DriverManager.getConnection("jdbc:sqlite:" + DATABASE);
                Statement stmt = conn.createStatement();
                ResultSet rs = stmt.executeQuery(sql)) {
            while (rs.next()) {
                rows++;
            }
        }
        return rows;
    }

    private static boolean canLogin(UserRepository users, String username, String password)
            throws SQLException {
        User user = users.findByUsername(username);
        return user != null && user.getPasswordHash().equals(PasswordHasher.hash(password));
    }

    private static void print(String title, List<Student> students) {
        System.out.println(title + ":");
        for (Student s : students) {
            System.out.println("  " + s);
        }
    }
}
