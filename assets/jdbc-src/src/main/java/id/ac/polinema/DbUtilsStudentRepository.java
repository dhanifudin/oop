package id.ac.polinema;

import java.sql.SQLException;
import java.util.ArrayList;
import java.util.List;
import org.apache.commons.dbutils.QueryRunner;
import org.apache.commons.dbutils.ResultSetHandler;
import org.sqlite.SQLiteDataSource;

/** The same repository with Apache Commons DbUtils. */
public class DbUtilsStudentRepository implements StudentRepository {

    private final QueryRunner run;

    public DbUtilsStudentRepository(String databasePath) {
        SQLiteDataSource dataSource = new SQLiteDataSource();
        dataSource.setUrl("jdbc:sqlite:" + databasePath);
        this.run = new QueryRunner(dataSource);
    }

    private final ResultSetHandler<List<Student>> studentList = rs -> {
        List<Student> students = new ArrayList<>();
        while (rs.next()) {
            students.add(JdbcStudentRepository.toStudent(rs));
        }
        return students;
    };

    @Override
    public void insert(Student s) throws SQLException {
        run.update("INSERT INTO students VALUES (?, ?, ?, ?, ?)",
                s.getNim(), s.getName(), s.getYear(),
                s.getProgram(), s.getGender());
    }

    @Override
    public List<Student> findAll() throws SQLException {
        return run.query("SELECT * FROM students ORDER BY nim", studentList);
    }

    @Override
    public int update(Student s) throws SQLException {
        return run.update("UPDATE students SET name = ?, year = ? WHERE nim = ?",
                s.getName(), s.getYear(), s.getNim());
    }

    @Override
    public int delete(String nim) throws SQLException {
        return run.update("DELETE FROM students WHERE nim = ?", nim);
    }
}
