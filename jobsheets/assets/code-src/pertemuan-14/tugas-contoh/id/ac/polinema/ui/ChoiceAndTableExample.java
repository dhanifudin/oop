package id.ac.polinema.ui;

import javax.swing.ButtonGroup;
import javax.swing.DefaultListModel;
import javax.swing.JButton;
import javax.swing.JCheckBox;
import javax.swing.JList;
import javax.swing.JOptionPane;
import javax.swing.JRadioButton;
import javax.swing.JTable;
import javax.swing.JTextField;

public class ChoiceAndTableExample extends javax.swing.JFrame {

    private void configureChoices() {
        // in the constructor, after initComponents()
        typeGroup.add(savingsRadio);
        typeGroup.add(checkingRadio);
        savingsRadio.setSelected(true);
    }

    private void showButtonActionPerformed(java.awt.event.ActionEvent evt) {
        boolean sms = smsCheck.isSelected();
        String type = savingsRadio.isSelected() ? "Savings" : "Checking";
        JOptionPane.showMessageDialog(this, type + ", SMS: " + sms);
    }

    private void fillHistory() {
        DefaultListModel<String> history = new DefaultListModel<>();
        history.addElement("DEPOSIT 100000");
        history.addElement("WITHDRAW 50000");
        historyList.setModel(history);
    }

    private void configureSelectionListener() {
        removeButton.setEnabled(false);
        itemTable.getSelectionModel().addListSelectionListener(evt -> {
            removeButton.setEnabled(itemTable.getSelectedRow() >= 0);
        });
    }

    private void addButtonActionPerformed(java.awt.event.ActionEvent evt) {
        int quantity;
        try {
            quantity = Integer.parseInt(quantityField.getText().trim());
        } catch (NumberFormatException e) {
            JOptionPane.showMessageDialog(this, "Quantity must be a number.");
            return;
        }
        System.out.println(quantity);
    }

    private final ButtonGroup typeGroup = new ButtonGroup();
    private JRadioButton savingsRadio;
    private JRadioButton checkingRadio;
    private JCheckBox smsCheck;
    private JButton removeButton;
    private JList<String> historyList;
    private JTable itemTable;
    private JTextField quantityField;
}
