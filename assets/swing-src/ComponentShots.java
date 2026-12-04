import java.awt.BorderLayout;
import java.awt.Color;
import java.awt.Component;
import java.awt.Dimension;
import java.awt.FlowLayout;
import java.awt.Font;
import java.awt.GridBagConstraints;
import java.awt.GridBagLayout;
import java.awt.GridLayout;
import java.awt.Graphics2D;
import java.awt.Insets;
import java.awt.RenderingHints;
import java.awt.image.BufferedImage;
import java.io.File;
import javax.imageio.ImageIO;
import javax.swing.BorderFactory;
import javax.swing.ButtonGroup;
import javax.swing.DefaultListModel;
import javax.swing.JButton;
import javax.swing.JCheckBox;
import javax.swing.JComboBox;
import javax.swing.JComponent;
import javax.swing.JLabel;
import javax.swing.JList;
import javax.swing.JOptionPane;
import javax.swing.JPanel;
import javax.swing.JPasswordField;
import javax.swing.JRadioButton;
import javax.swing.JScrollPane;
import javax.swing.JTable;
import javax.swing.JTextArea;
import javax.swing.JTextField;
import javax.swing.SwingConstants;
import javax.swing.SwingUtilities;
import javax.swing.UIManager;
import javax.swing.table.DefaultTableModel;

/**
 * Paints real Swing components into PNG files for the Meeting 13 to 15 slides.
 *
 * Works without an X server: it only paints lightweight components
 * (JPanel and friends) into a BufferedImage in headless mode. A JFrame cannot
 * be created headless, so the registration form is rebuilt here as a panel
 * with the same components and layout as the RegistrationFrame sources in
 * registration-v1/ and registration-v2/.
 *
 * Usage: java -Djava.awt.headless=true ComponentShots.java OUT_DIR
 *        (OUT_DIR gets pertemuan-13/, pertemuan-14/ and pertemuan-15/)
 */
public class ComponentShots {

    private static final int SCALE = 2;
    private static File out13;
    private static File out14;
    private static File out15;

    public static void main(String[] args) throws Exception {
        System.setProperty("java.awt.headless", "true");
        File root = new File(args.length > 0 ? args[0] : "build-shots");
        out13 = new File(root, "pertemuan-13");
        out14 = new File(root, "pertemuan-14");
        out13.mkdirs();
        out14.mkdirs();
        out15 = new File(root, "pertemuan-15");
        out15.mkdirs();
        SwingUtilities.invokeAndWait(() -> {
            try {
                UIManager.setLookAndFeel("javax.swing.plaf.nimbus.NimbusLookAndFeel");
                part13();
                part14();
                part15();
            } catch (Exception e) {
                throw new RuntimeException(e);
            }
        });
    }

    // ---------------------------------------------------------------- Meeting 13

    private static void part13() throws Exception {
        // label + text field + button
        JPanel trio = new JPanel(new FlowLayout(FlowLayout.LEFT, 10, 8));
        trio.add(new JLabel("Name:"));
        trio.add(new JTextField(12));
        trio.add(new JButton("Save"));
        save(trio, out13, "p13-label-field-button");

        // common properties
        JLabel plain = new JLabel("Hello");
        JLabel fontLabel = new JLabel("Hello");
        fontLabel.setFont(new Font("SansSerif", Font.BOLD, 20));
        JLabel colorLabel = new JLabel("Hello");
        colorLabel.setForeground(new Color(0x1d4ed8));
        JLabel bgLabel = new JLabel(" Hello ");
        bgLabel.setOpaque(true);
        bgLabel.setBackground(new Color(0xfde68a));
        JButton disabled = new JButton("Hello");
        disabled.setEnabled(false);
        save(captioned(
                row("(default)", plain),
                row("setFont(new Font(\"SansSerif\", Font.BOLD, 20))", fontLabel),
                row("setForeground(blue)", colorLabel),
                row("setOpaque(true) + setBackground(yellow)", bgLabel),
                row("setEnabled(false)", disabled)), out13, "p13-common-properties");

        // text field states
        JTextField f1 = new JTextField(14);
        JTextField f2 = new JTextField("Nadia", 14);
        JTextField f3 = new JTextField("A001", 14);
        f3.setEditable(false);
        JTextField f4 = new JTextField("locked", 14);
        f4.setEnabled(false);
        JTextField f5 = new JTextField("12345", 14);
        f5.setHorizontalAlignment(SwingConstants.RIGHT);
        save(captioned(
                row("(default)", f1),
                row("setText(\"Nadia\")", f2),
                row("setEditable(false)", f3),
                row("setEnabled(false)", f4),
                row("setHorizontalAlignment(JTextField.RIGHT)", f5)), out13, "p13-textfield-states");

        // button states
        JButton b1 = new JButton("Save");
        JButton b2 = new JButton("Submit");
        JButton b3 = new JButton("Save");
        b3.setEnabled(false);
        JButton b4 = new JButton("Save");
        b4.setMnemonic('S');
        JButton b5 = new JButton("Save");
        b5.setFont(new Font("SansSerif", Font.BOLD, 16));
        save(captioned(
                row("(default)", b1),
                row("setText(\"Submit\")", b2),
                row("setEnabled(false)", b3),
                row("setMnemonic('S')   (Alt+S)", b4),
                row("setFont(... BOLD, 16)", b5)), out13, "p13-button-states");

        // text area
        JTextArea area = new JTextArea("Student notes:\nFirst line\nSecond line\nThird line\nFourth line", 4, 24);
        area.setLineWrap(true);
        JScrollPane scroll = new JScrollPane(area);
        save(scroll, out13, "p13-textarea");

        // password field
        JPasswordField pass = new JPasswordField("secret", 14);
        JTextField plainField = new JTextField("secret", 14);
        save(captioned(
                row("JTextField", plainField),
                row("JPasswordField", pass)), out13, "p13-passwordfield");

        // registration form v1, empty and after Save
        save(formV1("", "", " "), out13, "p13-registration-v1");
        save(formV1("Nadia Putri", "254107020001", "Registered: Nadia Putri (254107020001)"), out13, "p13-registration-v1-saved");
    }

    private static JPanel formV1(String name, String nim, String summary) {
        JPanel content = new JPanel(new GridBagLayout());
        GridBagConstraints c = new GridBagConstraints();
        c.insets = new Insets(6, 8, 6, 8);
        c.anchor = GridBagConstraints.WEST;
        c.gridx = 0;
        c.gridy = 0;
        content.add(new JLabel("Name:"), c);
        c.gridx = 1;
        content.add(new JTextField(name, 22), c);
        c.gridx = 0;
        c.gridy = 1;
        content.add(new JLabel("NIM:"), c);
        c.gridx = 1;
        content.add(new JTextField(nim, 22), c);
        JPanel buttons = new JPanel();
        buttons.add(new JButton("Save"));
        buttons.add(new JButton("Clear"));
        c.gridx = 0;
        c.gridy = 2;
        c.gridwidth = 2;
        content.add(buttons, c);
        c.gridy = 3;
        JLabel summaryLabel = new JLabel(summary);
        // headless font metrics are a pixel or two short, so pad the right edge
        summaryLabel.setBorder(BorderFactory.createEmptyBorder(0, 0, 0, 8));
        content.add(summaryLabel, c);
        content.setPreferredSize(new Dimension(360, 210));
        return framed("Student Registration", content);
    }

    // ---------------------------------------------------------------- Meeting 14

    private static void part14() throws Exception {
        // check box and radio button
        JCheckBox reading = new JCheckBox("Reading", true);
        JCheckBox coding = new JCheckBox("Coding");
        JCheckBox music = new JCheckBox("Music");
        JPanel checks = new JPanel(new FlowLayout(FlowLayout.LEFT, 6, 0));
        checks.add(reading);
        checks.add(coding);
        checks.add(music);
        JRadioButton male = new JRadioButton("Male", true);
        JRadioButton female = new JRadioButton("Female");
        ButtonGroup group = new ButtonGroup();
        group.add(male);
        group.add(female);
        JPanel radios = new JPanel(new FlowLayout(FlowLayout.LEFT, 6, 0));
        radios.add(male);
        radios.add(female);
        save(captioned(
                row("JCheckBox: each box is independent", checks),
                row("JRadioButton + ButtonGroup: only one", radios)), out14, "p14-checkbox-radio");

        // radio without group
        JRadioButton r1 = new JRadioButton("Male", true);
        JRadioButton r2 = new JRadioButton("Female", true);
        JPanel noGroup = new JPanel(new FlowLayout(FlowLayout.LEFT, 6, 0));
        noGroup.add(r1);
        noGroup.add(r2);
        save(captioned(row("no ButtonGroup: both stay selected", noGroup)), out14, "p14-radio-nogroup");

        // combo box closed and open
        String[] programs = {"Informatics Engineering", "Information Systems", "Digital Business"};
        JComboBox<String> combo = new JComboBox<>(programs);
        combo.setSelectedIndex(1);
        JComboBox<String> disabledCombo = new JComboBox<>(programs);
        disabledCombo.setEnabled(false);
        JList<String> open = new JList<>(programs);
        open.setSelectedIndex(1);
        open.setBorder(BorderFactory.createLineBorder(Color.GRAY));
        JPanel comboPanel = new JPanel(new BorderLayout(0, 2));
        comboPanel.add(new JComboBox<>(programs), BorderLayout.NORTH);
        comboPanel.add(open, BorderLayout.CENTER);
        save(captioned(
                row("setSelectedIndex(1)", combo),
                row("setEnabled(false)", disabledCombo),
                row("(opened: one item is chosen)", comboPanel)), out14, "p14-combo");

        // list and table
        DefaultListModel<String> courses = new DefaultListModel<>();
        courses.addElement("OOP");
        courses.addElement("Database");
        courses.addElement("Networks");
        courses.addElement("Algorithms");
        JList<String> list = new JList<>(courses);
        list.setSelectedIndex(1);
        JScrollPane listScroll = new JScrollPane(list);
        listScroll.setPreferredSize(new Dimension(150, 90));
        DefaultTableModel tm = new DefaultTableModel(new Object[]{"NIM", "Name", "Program"}, 0);
        tm.addRow(new Object[]{"254107020001", "Nadia", "Informatics"});
        tm.addRow(new Object[]{"254107020002", "Sari", "Information Systems"});
        tm.addRow(new Object[]{"254107020003", "Budi", "Digital Business"});
        JTable table = new JTable(tm);
        table.setRowSelectionInterval(1, 1);
        JScrollPane tableScroll = scrollTable(table);
        tableScroll.setPreferredSize(new Dimension(420, 100));
        JPanel both = new JPanel(new FlowLayout(FlowLayout.LEFT, 14, 6));
        both.add(listScroll);
        both.add(tableScroll);
        save(both, out14, "p14-list-table");

        // table selection and the button state
        save(selectionPanel(false), out14, "p14-selection-none");
        save(selectionPanel(true), out14, "p14-selection-row");

        // titled border
        JPanel data = new JPanel(new GridLayout(2, 2, 6, 6));
        data.add(new JLabel("NIM:"));
        data.add(new JTextField(10));
        data.add(new JLabel("Name:"));
        data.add(new JTextField(10));
        data.setBorder(BorderFactory.createTitledBorder("Student data"));
        save(data, out14, "p14-titledborder");

        // dialogs
        save(dialog("Invalid input", new JOptionPane("Name is required.", JOptionPane.ERROR_MESSAGE)),
                out14, "p14-dialog-error");
        save(dialog("Confirm", new JOptionPane("Save Nadia?", JOptionPane.QUESTION_MESSAGE, JOptionPane.YES_NO_OPTION)),
                out14, "p14-dialog-confirm");
        JOptionPane input = new JOptionPane("Entry year:", JOptionPane.QUESTION_MESSAGE, JOptionPane.OK_CANCEL_OPTION);
        input.setWantsInput(true);
        save(dialog("Input", input), out14, "p14-dialog-input");

        // registration form v2
        save(formV2(false), out14, "p14-registration-v2");
        save(formV2(true), out14, "p14-registration-v2-rows");
    }

    /** A table in a scroll pane with its header attached (it is only attached automatically once shown). */
    private static JScrollPane scrollTable(JTable table) {
        JScrollPane scroll = new JScrollPane(table);
        scroll.setColumnHeaderView(table.getTableHeader());
        return scroll;
    }

    private static JPanel selectionPanel(boolean selected) {
        DefaultTableModel tm = new DefaultTableModel(new Object[]{"NIM", "Name", "Status"}, 0);
        tm.addRow(new Object[]{"254107020001", "Nadia", "Active"});
        tm.addRow(new Object[]{"254107020002", "Sari", "Active"});
        JTable table = new JTable(tm);
        if (selected) {
            table.setRowSelectionInterval(0, 0);
        }
        JScrollPane scroll = scrollTable(table);
        scroll.setPreferredSize(new Dimension(300, 90));
        JButton remove = new JButton("Deactivate");
        remove.setEnabled(selected);
        JPanel p = new JPanel(new BorderLayout(0, 8));
        p.add(scroll, BorderLayout.CENTER);
        JPanel south = new JPanel(new FlowLayout(FlowLayout.LEFT, 0, 0));
        south.add(remove);
        p.add(south, BorderLayout.SOUTH);
        return p;
    }

    private static JPanel formV2(boolean withRows) {
        JTextField nim = new JTextField(withRows ? "254107020003" : "", 14);
        JTextField name = new JTextField(withRows ? "Budi" : "", 14);
        JTextField year = new JTextField(withRows ? "2025" : "", 6);
        JComboBox<String> program = new JComboBox<>(new String[]{
            "Informatics Engineering", "Information Systems", "Digital Business"});
        JRadioButton male = new JRadioButton("Male", true);
        JRadioButton female = new JRadioButton("Female");
        ButtonGroup group = new ButtonGroup();
        group.add(male);
        group.add(female);
        JCheckBox reading = new JCheckBox("Reading", withRows);
        JCheckBox coding = new JCheckBox("Coding");
        JCheckBox music = new JCheckBox("Music");

        JPanel form = new JPanel(new GridBagLayout());
        form.setBorder(BorderFactory.createTitledBorder("Student data"));
        GridBagConstraints c = new GridBagConstraints();
        c.insets = new Insets(4, 8, 4, 8);
        c.anchor = GridBagConstraints.WEST;
        addRow(form, c, 0, "NIM:", nim);
        addRow(form, c, 1, "Name:", name);
        addRow(form, c, 2, "Entry year:", year);
        addRow(form, c, 3, "Program:", program);
        JPanel genderPanel = new JPanel();
        genderPanel.add(male);
        genderPanel.add(female);
        addRow(form, c, 4, "Gender:", genderPanel);
        JPanel hobbies = new JPanel();
        hobbies.add(reading);
        hobbies.add(coding);
        hobbies.add(music);
        addRow(form, c, 5, "Hobbies:", hobbies);

        JPanel buttons = new JPanel();
        buttons.add(new JButton("Save"));
        JButton remove = new JButton("Deactivate");
        remove.setEnabled(false);
        buttons.add(remove);

        DefaultTableModel tm = new DefaultTableModel(new Object[]{"NIM", "Name", "Year", "Program", "Gender", "Status"}, 0);
        if (withRows) {
            tm.addRow(new Object[]{"254107020001", "Nadia", 2025, "Informatics Engineering", "Female", "Active"});
            tm.addRow(new Object[]{"254107020002", "Sari", 2025, "Information Systems", "Female", "Active"});
        }
        JTable table = new JTable(tm);
        JScrollPane scroll = scrollTable(table);
        scroll.setPreferredSize(new Dimension(480, 100));

        JPanel content = new JPanel(new BorderLayout(8, 8));
        content.setBorder(BorderFactory.createEmptyBorder(8, 8, 8, 8));
        content.add(form, BorderLayout.NORTH);
        content.add(buttons, BorderLayout.CENTER);
        content.add(scroll, BorderLayout.SOUTH);
        return framed("Student Registration", content);
    }

    private static void addRow(JPanel panel, GridBagConstraints c, int row, String label, Component field) {
        c.gridy = row;
        c.gridx = 0;
        panel.add(new JLabel(label), c);
        c.gridx = 1;
        panel.add(field, c);
    }

    // ---------------------------------------------------------------- Meeting 15

    private static void part15() throws Exception {
        JPanel login = new JPanel(new GridBagLayout());
        GridBagConstraints c = new GridBagConstraints();
        c.insets = new Insets(6, 8, 6, 8);
        c.anchor = GridBagConstraints.WEST;
        // trailing spaces: headless font metrics are a pixel or two short
        addRow(login, c, 0, "Username: ", new JTextField("admin", 14));
        addRow(login, c, 1, "Password: ", new JPasswordField("secret123", 14));
        c.gridy = 2;
        c.gridx = 1;
        login.add(new JButton("Login"), c);
        login.setPreferredSize(new Dimension(300, 140));
        save(framed("Login", login), out15, "p15-reg-login");

        save(errorDialog("Login failed", "Invalid username or password."),
                out15, "p15-reg-login-failed");

        DefaultTableModel tm = new DefaultTableModel(
                new Object[]{"NIM", "Name", "Year", "Program", "Gender", "Status"}, 0);
        tm.addRow(new Object[]{"254107020001", "Nadia Putri", 2025, "Informatics Engineering", "Female",
            "Active"});
        tm.addRow(new Object[]{"254107020002", "Budi", 2025, "Digital Business", "Male", "Inactive"});
        JScrollPane scroll = scrollTable(new JTable(tm));
        scroll.setPreferredSize(new Dimension(680, 80));
        save(framed("Student Registration", scroll), out15, "p15-reg-table");

        save(errorDialog("Database error", "[SQLITE_CONSTRAINT_PRIMARYKEY] A PRIMARY KEY constraint failed"
                + " (UNIQUE constraint failed: students.nim)"), out15, "p15-reg-db-error");
    }

    private static JPanel errorDialog(String title, String message) {
        JLabel text = new JLabel(message);
        // padding for the headless font metrics, so the last characters are not clipped
        text.setBorder(BorderFactory.createEmptyBorder(0, 0, 0, 24));
        return dialog(title, new JOptionPane(text, JOptionPane.ERROR_MESSAGE));
    }

    // ---------------------------------------------------------------- helpers

    /** A fake window: title strip plus the content, since a JFrame cannot be painted headless. */
    private static JPanel framed(String title, JComponent content) {
        JLabel bar = new JLabel("  " + title);
        bar.setOpaque(true);
        bar.setBackground(new Color(0x3b5b92));
        bar.setForeground(Color.WHITE);
        bar.setFont(bar.getFont().deriveFont(Font.BOLD));
        bar.setPreferredSize(new Dimension(10, 26));
        JPanel p = new JPanel(new BorderLayout());
        p.add(bar, BorderLayout.NORTH);
        p.add(content, BorderLayout.CENTER);
        p.setBorder(BorderFactory.createLineBorder(new Color(0x3b5b92), 2));
        return p;
    }

    private static JPanel dialog(String title, JOptionPane pane) {
        return framed(title, pane);
    }

    private static JPanel titled(String title, JComponent c) {
        JPanel p = new JPanel(new BorderLayout());
        p.setBorder(BorderFactory.createTitledBorder(title));
        p.add(c, BorderLayout.CENTER);
        return p;
    }

    private static JComponent[] row(String code, Component comp) {
        JLabel caption = new JLabel(code);
        caption.setFont(new Font(Font.MONOSPACED, Font.PLAIN, 12));
        caption.setForeground(new Color(0x334155));
        return new JComponent[]{caption, (JComponent) comp};
    }

    private static JPanel captioned(JComponent[]... rows) {
        JPanel p = new JPanel(new GridBagLayout());
        GridBagConstraints c = new GridBagConstraints();
        c.insets = new Insets(5, 8, 5, 14);
        c.anchor = GridBagConstraints.WEST;
        int y = 0;
        for (JComponent[] r : rows) {
            c.gridy = y++;
            c.gridx = 0;
            p.add(r[1], c);
            c.gridx = 1;
            p.add(r[0], c);
        }
        return p;
    }

    private static void save(JComponent comp, File dir, String name) throws Exception {
        JPanel holder = new JPanel(new BorderLayout());
        holder.setBackground(Color.WHITE);
        holder.setBorder(BorderFactory.createEmptyBorder(10, 10, 10, 10));
        holder.add(comp, BorderLayout.CENTER);
        Dimension d = holder.getPreferredSize();
        holder.setSize(d);
        layoutAll(holder);
        BufferedImage img = new BufferedImage(d.width * SCALE, d.height * SCALE, BufferedImage.TYPE_INT_RGB);
        Graphics2D g = img.createGraphics();
        g.setColor(Color.WHITE);
        g.fillRect(0, 0, img.getWidth(), img.getHeight());
        g.scale(SCALE, SCALE);
        g.setRenderingHint(RenderingHints.KEY_TEXT_ANTIALIASING, RenderingHints.VALUE_TEXT_ANTIALIAS_ON);
        g.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);
        holder.printAll(g);
        g.dispose();
        File file = new File(dir, name + ".png");
        ImageIO.write(img, "png", file);
        System.out.println("==> " + file.getPath() + " (" + d.width + "x" + d.height + ")");
    }

    private static void layoutAll(Component c) {
        c.doLayout();
        if (c instanceof java.awt.Container) {
            for (Component child : ((java.awt.Container) c).getComponents()) {
                layoutAll(child);
            }
        }
    }
}
