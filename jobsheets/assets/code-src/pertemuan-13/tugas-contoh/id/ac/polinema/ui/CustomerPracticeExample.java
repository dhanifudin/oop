package id.ac.polinema.ui;

import javax.swing.JButton;
import javax.swing.JLabel;
import javax.swing.JPasswordField;
import javax.swing.JTextArea;
import javax.swing.JTextField;

public class CustomerPracticeExample extends javax.swing.JFrame {

    private void configureWindow() {
        // after initComponents(), keep the other lines
        setTitle("Bank Mini");
        setResizable(false);
        setLocationRelativeTo(null);
        refreshButton.setToolTipText("Reload the account list");
        refreshButton.setMnemonic('R');
    }

    private void configureInputs() {
        // in the constructor, after initComponents()
        nameField.setToolTipText("Full name of the account owner");
        noteArea.setLineWrap(true);
        noteArea.setWrapStyleWord(true);
        pinField.setEchoChar('*');
        resultLabel.setText(" ");
    }

    private void saveButtonActionPerformed(java.awt.event.ActionEvent evt) {
        String owner = nameField.getText().trim();
        String note = noteArea.getText().trim();
        String pin = new String(pinField.getPassword());
        if (owner.isEmpty()) {
            resultLabel.setText("Owner name is required.");
            return;
        }
        resultLabel.setText("Saved: " + owner + " (" + pin.length() + " PIN digits)");
        System.out.println("Note: " + note);
    }

    private JButton refreshButton;
    private JButton saveButton;
    private JLabel resultLabel;
    private JTextField nameField;
    private JTextArea noteArea;
    private JPasswordField pinField;
}
