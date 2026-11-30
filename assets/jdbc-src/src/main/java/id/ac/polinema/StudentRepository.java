package id.ac.polinema;

import java.sql.SQLException;
import java.util.List;

public interface StudentRepository {

    void insert(Student student) throws SQLException;

    List<Student> findAll() throws SQLException;

    int update(Student student) throws SQLException;

    /** Student data is never deleted: the status becomes Inactive. */
    int deactivate(String nim) throws SQLException;
}
