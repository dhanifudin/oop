package id.ac.polinema;

import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Statement;
import java.util.ArrayList;
import java.util.List;

/** Plain JDBC: every method opens, uses, and closes its own connection. */
public class JdbcStudentRepository implements StudentRepository {

    private final String url;
    private final String user;
    private final String password;

    /** SQLite: one database file, no user and no password. */
    public JdbcStudentRepository(String databasePath) throws SQLException {
        this("jdbc:sqlite:" + databasePath, null, null);
    }

    /** Any engine: a full JDBC URL, plus a user and password for a server. */
    public JdbcStudentRepository(String url, String user, String password)
            throws SQLException {
        this.url = url;
        this.user = user;
        this.password = password;
        createTable();
    }

    private Connection connect() throws SQLException {
        if (user == null) {
            return DriverManager.getConnection(url);
        }
        return DriverManager.getConnection(url, user, password);
    }

    private void createTable() throws SQLException {
        String sql = "CREATE TABLE IF NOT EXISTS students ("
                + "nim VARCHAR(20) PRIMARY KEY, name VARCHAR(100) NOT NULL, "
                + "year INTEGER, program VARCHAR(100), gender VARCHAR(10), "
                + "status VARCHAR(10) DEFAULT 'Active')";
        try (Connection conn = connect();
                Statement stmt = conn.createStatement()) {
            stmt.execute(sql);
        }
    }

    @Override
    public void insert(Student s) throws SQLException {
        String sql = "INSERT INTO students (nim, name, year, program, gender) "
                + "VALUES (?, ?, ?, ?, ?)";
        try (Connection conn = connect();
                PreparedStatement stmt = conn.prepareStatement(sql)) {
            stmt.setString(1, s.getNim());
            stmt.setString(2, s.getName());
            stmt.setInt(3, s.getYear());
            stmt.setString(4, s.getProgram());
            stmt.setString(5, s.getGender());
            stmt.executeUpdate();
        }
    }

    @Override
    public List<Student> findAll() throws SQLException {
        List<Student> students = new ArrayList<>();
        String sql = "SELECT * FROM students ORDER BY nim";
        try (Connection conn = connect();
                PreparedStatement stmt = conn.prepareStatement(sql);
                ResultSet rs = stmt.executeQuery()) {
            while (rs.next()) {
                students.add(toStudent(rs));
            }
        }
        return students;
    }

    static Student toStudent(ResultSet rs) throws SQLException {
        return new Student(rs.getString("nim"), rs.getString("name"),
                rs.getInt("year"), rs.getString("program"),
                rs.getString("gender"), rs.getString("status"));
    }

    @Override
    public int update(Student s) throws SQLException {
        String sql = "UPDATE students SET name = ?, year = ? WHERE nim = ?";
        try (Connection conn = connect();
                PreparedStatement stmt = conn.prepareStatement(sql)) {
            stmt.setString(1, s.getName());
            stmt.setInt(2, s.getYear());
            stmt.setString(3, s.getNim());
            return stmt.executeUpdate();
        }
    }

    @Override
    public int deactivate(String nim) throws SQLException {
        String sql = "UPDATE students SET status = 'Inactive' WHERE nim = ?";
        try (Connection conn = connect();
                PreparedStatement stmt = conn.prepareStatement(sql)) {
            stmt.setString(1, nim);
            return stmt.executeUpdate();
        }
    }
}
