package id.ac.polinema;

import java.awt.Dimension;
import java.awt.GridBagConstraints;
import java.awt.GridBagLayout;
import java.awt.Insets;
import javax.swing.JButton;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JPanel;
import javax.swing.JTextField;

/**
 * Meeting 13 registration form (version 1).
 *
 * initComponents() is a hand-written stand-in for the code NetBeans Matisse
 * generates; the slides show only what comes AFTER initComponents().
 */
public class RegistrationFrame extends JFrame {

    public RegistrationFrame() {
        initComponents();
        setLocationRelativeTo(null);
        nameField.setToolTipText("Full name");
        saveButton.setMnemonic('S');
    }

    private void saveButtonActionPerformed(java.awt.event.ActionEvent evt) {
        String name = nameField.getText().trim();
        String nim = nimField.getText().trim();
        summaryLabel.setText("Registered: " + name + " (" + nim + ")");
    }

    private void clearButtonActionPerformed(java.awt.event.ActionEvent evt) {
        nameField.setText("");
        nimField.setText("");
        summaryLabel.setText(" ");
        nameField.requestFocus();
    }

    public static void main(String[] args) {
        java.awt.EventQueue.invokeLater(() -> new RegistrationFrame().setVisible(true));
    }

    // <editor-fold desc="Generated Code (stand-in)">
    private void initComponents() {
        setTitle("Student Registration");
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);

        nameLabel = new JLabel("Name:");
        nimLabel = new JLabel("NIM:");
        nameField = new JTextField(22);
        nimField = new JTextField(22);
        saveButton = new JButton("Save");
        clearButton = new JButton("Clear");
        summaryLabel = new JLabel(" ");
        saveButton.addActionListener(this::saveButtonActionPerformed);
        clearButton.addActionListener(this::clearButtonActionPerformed);

        JPanel content = new JPanel(new GridBagLayout());
        GridBagConstraints c = new GridBagConstraints();
        c.insets = new Insets(6, 8, 6, 8);
        c.anchor = GridBagConstraints.WEST;
        c.gridx = 0; c.gridy = 0; content.add(nameLabel, c);
        c.gridx = 1; content.add(nameField, c);
        c.gridx = 0; c.gridy = 1; content.add(nimLabel, c);
        c.gridx = 1; content.add(nimField, c);
        JPanel buttons = new JPanel();
        buttons.add(saveButton);
        buttons.add(clearButton);
        c.gridx = 0; c.gridy = 2; c.gridwidth = 2; content.add(buttons, c);
        c.gridy = 3; content.add(summaryLabel, c);
        content.setPreferredSize(new Dimension(360, 210));
        setContentPane(content);
        pack();
    }

    private JLabel nameLabel;
    private JLabel nimLabel;
    private JTextField nameField;
    private JTextField nimField;
    private JButton saveButton;
    private JButton clearButton;
    private JLabel summaryLabel;
    // </editor-fold>
}
