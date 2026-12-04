package id.ac.polinema;

import java.awt.BorderLayout;
import java.awt.GridBagConstraints;
import java.awt.GridBagLayout;
import java.awt.Insets;
import javax.swing.BorderFactory;
import javax.swing.ButtonGroup;
import javax.swing.JButton;
import javax.swing.JCheckBox;
import javax.swing.JComboBox;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JOptionPane;
import javax.swing.JPanel;
import javax.swing.JRadioButton;
import javax.swing.JScrollPane;
import javax.swing.JTable;
import javax.swing.JTextField;
import javax.swing.table.DefaultTableModel;

/**
 * Meeting 14 registration form (version 2): choice components, a table,
 * dialogs and validation. initComponents() stands in for Matisse's code.
 */
public class RegistrationFrame extends JFrame {

    public RegistrationFrame() {
        initComponents();
        setLocationRelativeTo(null);
        deactivateButton.setEnabled(false);
        configureSelectionListener();
    }

    private void configureSelectionListener() {
        studentTable.getSelectionModel().addListSelectionListener(evt -> {
            deactivateButton.setEnabled(studentTable.getSelectedRow() >= 0);
        });
    }

    private void saveButtonActionPerformed(java.awt.event.ActionEvent evt) {
        String name = nameField.getText().trim();
        if (name.isEmpty()) {
            JOptionPane.showMessageDialog(this, "Name is required.",
                    "Invalid input", JOptionPane.ERROR_MESSAGE);
            return;
        }
        int year;
        try {
            year = Integer.parseInt(yearField.getText().trim());
        } catch (NumberFormatException e) {
            JOptionPane.showMessageDialog(this, "Entry year must be a number.",
                    "Invalid input", JOptionPane.ERROR_MESSAGE);
            return;
        }
        String program = (String) programCombo.getSelectedItem();
        String gender = maleRadio.isSelected() ? "Male" : "Female";
        int choice = JOptionPane.showConfirmDialog(this, "Save " + name + "?",
                "Confirm", JOptionPane.YES_NO_OPTION);
        if (choice != JOptionPane.YES_OPTION) {
            return;
        }
        DefaultTableModel model = (DefaultTableModel) studentTable.getModel();
        model.addRow(new Object[]{nimField.getText().trim(), name, year, program, gender, "Active"});
    }

    private void deactivateButtonActionPerformed(java.awt.event.ActionEvent evt) {
        int row = studentTable.getSelectedRow();
        // student data is never deleted: only the status changes
        ((DefaultTableModel) studentTable.getModel()).setValueAt("Inactive", row, 5);
    }

    private String hobbies() {
        StringBuilder text = new StringBuilder();
        if (readingCheck.isSelected()) {
            text.append("Reading ");
        }
        if (codingCheck.isSelected()) {
            text.append("Coding ");
        }
        if (musicCheck.isSelected()) {
            text.append("Music ");
        }
        return text.toString().trim();
    }

    public static void main(String[] args) {
        java.awt.EventQueue.invokeLater(() -> new RegistrationFrame().setVisible(true));
    }

    // <editor-fold desc="Generated Code (stand-in)">
    private void initComponents() {
        setTitle("Student Registration");
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);

        nimField = new JTextField(14);
        nameField = new JTextField(14);
        yearField = new JTextField(6);
        programCombo = new JComboBox<>(new String[]{
            "Informatics Engineering", "Information Systems", "Digital Business"});
        maleRadio = new JRadioButton("Male", true);
        femaleRadio = new JRadioButton("Female");
        genderGroup = new ButtonGroup();
        genderGroup.add(maleRadio);
        genderGroup.add(femaleRadio);
        readingCheck = new JCheckBox("Reading");
        codingCheck = new JCheckBox("Coding");
        musicCheck = new JCheckBox("Music");
        saveButton = new JButton("Save");
        deactivateButton = new JButton("Deactivate");
        studentTable = new JTable(new DefaultTableModel(
                new Object[]{"NIM", "Name", "Year", "Program", "Gender", "Status"}, 0));
        saveButton.addActionListener(this::saveButtonActionPerformed);
        deactivateButton.addActionListener(this::deactivateButtonActionPerformed);

        JPanel form = new JPanel(new GridBagLayout());
        form.setBorder(BorderFactory.createTitledBorder("Student data"));
        GridBagConstraints c = new GridBagConstraints();
        c.insets = new Insets(4, 8, 4, 8);
        c.anchor = GridBagConstraints.WEST;
        addRow(form, c, 0, "NIM:", nimField);
        addRow(form, c, 1, "Name:", nameField);
        addRow(form, c, 2, "Entry year:", yearField);
        addRow(form, c, 3, "Program:", programCombo);
        JPanel gender = new JPanel();
        gender.add(maleRadio);
        gender.add(femaleRadio);
        addRow(form, c, 4, "Gender:", gender);
        JPanel hobbies = new JPanel();
        hobbies.add(readingCheck);
        hobbies.add(codingCheck);
        hobbies.add(musicCheck);
        addRow(form, c, 5, "Hobbies:", hobbies);

        JPanel buttons = new JPanel();
        buttons.add(saveButton);
        buttons.add(deactivateButton);

        JPanel content = new JPanel(new BorderLayout(8, 8));
        content.setBorder(BorderFactory.createEmptyBorder(8, 8, 8, 8));
        content.add(form, BorderLayout.NORTH);
        content.add(buttons, BorderLayout.CENTER);
        content.add(new JScrollPane(studentTable), BorderLayout.SOUTH);
        setContentPane(content);
        pack();
    }

    private static void addRow(JPanel panel, GridBagConstraints c, int row, String label, java.awt.Component field) {
        c.gridy = row;
        c.gridx = 0;
        panel.add(new JLabel(label), c);
        c.gridx = 1;
        panel.add(field, c);
    }

    private JTextField nimField;
    private JTextField nameField;
    private JTextField yearField;
    private JComboBox<String> programCombo;
    private JRadioButton maleRadio;
    private JRadioButton femaleRadio;
    private ButtonGroup genderGroup;
    private JCheckBox readingCheck;
    private JCheckBox codingCheck;
    private JCheckBox musicCheck;
    private JButton saveButton;
    private JButton deactivateButton;
    private JTable studentTable;
    // </editor-fold>
}
