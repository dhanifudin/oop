package id.ac.polinema;

import java.sql.SQLException;
import javax.swing.JButton;
import javax.swing.JFrame;
import javax.swing.JOptionPane;
import javax.swing.JPasswordField;
import javax.swing.JTextField;

public class LoginFrame extends JFrame {

    private UserRepository users;

    public LoginFrame() {
        initComponents();
        try {
            users = new UserRepository("students.db");
            if (users.findByUsername("admin") == null) {
                users.save("admin", "secret123");
            }
        } catch (SQLException e) {
            showError(e);
        }
    }

    private void loginButtonActionPerformed(java.awt.event.ActionEvent evt) {
        String username = usernameField.getText().trim();
        String password = new String(passwordField.getPassword());
        try {
            User user = users.findByUsername(username);
            if (user == null
                    || !user.getPasswordHash().equals(PasswordHasher.hash(password))) {
                JOptionPane.showMessageDialog(this, "Invalid username or password.",
                        "Login failed", JOptionPane.ERROR_MESSAGE);
                passwordField.setText("");
                return;
            }
            dispose();
            new RegistrationFrame().setVisible(true);
        } catch (SQLException e) {
            showError(e);
        }
    }

    private void showError(SQLException e) {
        JOptionPane.showMessageDialog(this, e.getMessage(),
                "Database error", JOptionPane.ERROR_MESSAGE);
    }

    private void initComponents() {
        usernameField = new JTextField();
        passwordField = new JPasswordField();
        JButton loginButton = new JButton("Login");
        loginButton.addActionListener(this::loginButtonActionPerformed);
    }

    private JTextField usernameField;
    private JPasswordField passwordField;

    public static void main(String[] args) {
        java.awt.EventQueue.invokeLater(() -> new LoginFrame().setVisible(true));
    }
}
