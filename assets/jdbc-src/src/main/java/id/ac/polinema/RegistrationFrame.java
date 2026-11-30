package id.ac.polinema;

import java.sql.SQLException;
import javax.swing.JButton;
import javax.swing.JComboBox;
import javax.swing.JFrame;
import javax.swing.JOptionPane;
import javax.swing.JRadioButton;
import javax.swing.JTable;
import javax.swing.JTextField;
import javax.swing.table.DefaultTableModel;

/**
 * The Meeting 14 form connected to a database. Only the database-related code
 * is shown in the slides; initComponents() stands in for Matisse's code and is
 * compile-checked only.
 */
public class RegistrationFrame extends JFrame {

    private StudentRepository repository;

    public RegistrationFrame() {
        initComponents();
        try {
            repository = new JdbcStudentRepository("students.db");
            loadStudents();
        } catch (SQLException e) {
            showError(e);
        }
    }

    private void loadStudents() throws SQLException {
        DefaultTableModel model = (DefaultTableModel) studentTable.getModel();
        model.setRowCount(0);
        for (Student s : repository.findAll()) {
            model.addRow(new Object[]{s.getNim(), s.getName(),
                s.getYear(), s.getProgram(), s.getGender(), s.getStatus()});
        }
    }

    private void saveButtonActionPerformed(java.awt.event.ActionEvent evt) {
        Student student = new Student(nimField.getText().trim(),
                nameField.getText().trim(),
                Integer.parseInt(yearField.getText().trim()),
                (String) programCombo.getSelectedItem(),
                maleRadio.isSelected() ? "Male" : "Female");
        try {
            repository.insert(student);
            loadStudents();
        } catch (SQLException e) {
            showError(e);
        }
    }

    private void deactivateButtonActionPerformed(java.awt.event.ActionEvent evt) {
        int row = studentTable.getSelectedRow();
        String nim = (String) studentTable.getValueAt(row, 0);
        try {
            repository.deactivate(nim);
            loadStudents();
        } catch (SQLException e) {
            showError(e);
        }
    }

    private void showError(SQLException e) {
        JOptionPane.showMessageDialog(this, e.getMessage(),
                "Database error", JOptionPane.ERROR_MESSAGE);
    }

    private void initComponents() {
        nimField = new JTextField();
        nameField = new JTextField();
        yearField = new JTextField();
        programCombo = new JComboBox<>();
        maleRadio = new JRadioButton("Male");
        studentTable = new JTable();
        JButton saveButton = new JButton("Save");
        JButton deactivateButton = new JButton("Deactivate");
        saveButton.addActionListener(this::saveButtonActionPerformed);
        deactivateButton.addActionListener(this::deactivateButtonActionPerformed);
    }

    private JTextField nimField;
    private JTextField nameField;
    private JTextField yearField;
    private JComboBox<String> programCombo;
    private JRadioButton maleRadio;
    private JTable studentTable;
}
