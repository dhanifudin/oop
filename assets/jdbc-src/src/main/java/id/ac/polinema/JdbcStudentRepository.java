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

    public JdbcStudentRepository(String databasePath) throws SQLException {
        this.url = "jdbc:sqlite:" + databasePath;
        createTable();
    }

    private Connection connect() throws SQLException {
        return DriverManager.getConnection(url);
    }

    private void createTable() throws SQLException {
        String sql = "CREATE TABLE IF NOT EXISTS students ("
                + "nim TEXT PRIMARY KEY, name TEXT NOT NULL, "
                + "year INTEGER, program TEXT, gender TEXT)";
        try (Connection conn = connect();
                Statement stmt = conn.createStatement()) {
            stmt.execute(sql);
        }
    }

    @Override
    public void insert(Student s) throws SQLException {
        String sql = "INSERT INTO students VALUES (?, ?, ?, ?, ?)";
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
                rs.getString("gender"));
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
    public int delete(String nim) throws SQLException {
        String sql = "DELETE FROM students WHERE nim = ?";
        try (Connection conn = connect();
                PreparedStatement stmt = conn.prepareStatement(sql)) {
            stmt.setString(1, nim);
            return stmt.executeUpdate();
        }
    }
}
