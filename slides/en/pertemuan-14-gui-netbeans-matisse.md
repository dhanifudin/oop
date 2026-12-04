---
marp: true
theme: default
paginate: true
size: 16:9
style: |
  section {
    font-family: 'Helvetica Neue', Arial, sans-serif;
    padding: 56px 72px;
    justify-content: center;
  }
  section.lead {
    background: linear-gradient(135deg, #1e3a8a 0%, #1d4ed8 55%, #2563eb 100%);
    color: #fff;
    justify-content: center;
  }
  section.lead h1, section.lead h2, section.lead p {
    color: #fff;
  }
  section.lead a {
    color: #bfdbfe;
  }
  section.divider {
    background: #1d4ed8;
    color: #fff;
  }
  section.divider h1 {
    color: #fff;
    font-size: 2.2em;
  }
  section.divider h2 {
    color: #bfdbfe;
  }
  section.divider p {
    color: #bfdbfe;
  }
  h1 {
    color: #1d4ed8;
    font-size: 1.6em;
  }
  h2 {
    color: #1d4ed8;
  }
  table {
    font-size: 0.72em;
    width: 100%;
  }
  code {
    background: #f1f5f9;
    color: #0f172a;
  }
  .term-box {
    border-left: 6px solid #1d4ed8;
    background: #eff6ff;
    padding: 10px 18px;
    margin: 10px 0;
    font-size: 0.82em;
  }
  .term-box b {
    color: #1d4ed8;
  }
  .tip-box {
    border-left: 6px solid #16a34a;
    background: #f0fdf4;
    padding: 10px 18px;
    margin: 10px 0;
    font-size: 0.8em;
  }
  .warn-box {
    border-left: 6px solid #dc2626;
    background: #fef2f2;
    padding: 10px 18px;
    margin: 10px 0;
    font-size: 0.8em;
  }
  .cols {
    display: flex;
    gap: 28px;
    align-items: center;
  }
  .cols > div {
    flex: 1;
  }
  .cols img {
    display: block;
    margin: 0 auto;
    max-width: 100%;
    max-height: 460px;
  }
  .cols.wide > div:first-child {
    flex: 2;
  }
  .cols.wide > div:last-child {
    flex: 1;
  }
  .cols.wide img {
    max-height: 480px;
  }
  .cols.wide .term-box {
    margin: 0;
  }
  .footnote {
    font-size: 0.55em;
    color: #64748b;
    margin-top: 8px;
  }
  img {
    display: block;
    margin: 0 auto 12px auto;
    max-width: 90%;
    max-height: 420px;
  }
---

<!-- _class: lead -->

# Object-Oriented Programming
## RTI253007 &nbsp;|&nbsp; D-IV Informatics Engineering

Meeting 14: **GUI with NetBeans Matisse (Part 2)**

Choice components, lists, tables, and dialogs

---

## What You Will Learn

- Choice components: `JCheckBox`, `JRadioButton` (with `ButtonGroup`), and `JComboBox`, and how to read the user's choice
- Lists and tables: `JList` and `JTable` with their models, and how to find the row that is currently selected
- A comparison of arranging the layout with code and with NetBeans Matisse
- Dialogs (`JOptionPane` and `JDialog`) and validating input before using it
- Finishing the student registration form from Meeting 13

<div class="tip-box">
Programming exercises for today's material are available in the Practicum: Object-Oriented Programming jobsheet (RTI253008), Meeting 14.
</div>

---

## Today's Session Map

- **Session 1 (50')**: Choice components
- **Session 2 (50')**: Lists and tables
- **Session 3 (50')**: Arranging the layout, with code or with NetBeans
- **Session 4 (50')**: Dialogs and validation

---

<!-- _class: divider -->

# Part 1
## Choice Components

Session 1 of 4

---

## Why Does This Matter?

A text field lets the user type anything: "Informatics Engineering", "Informatics", or a typo. A choice component provides the valid answers, so the user only chooses instead of guessing.

<div class="term-box">
Preventing wrong input at design time is cheaper than checking and rejecting it after it has been typed. That is why real applications use check boxes, radio buttons, and drop-down lists wherever the answers are limited.
</div>

---

## JCheckBox: A Choice That Allows Many

<div class="cols wide">
<div>

![Three check boxes with one checked, and two radio buttons with one selected](../assets/screenshots/pertemuan-14/p14-checkbox-radio.png)

</div>
<div>

Like a checklist: each box stands alone and can be checked all, some, or none.

<div class="term-box">
Properties: <code>text</code>, <code>selected</code>, <code>enabled</code>.<br>
Change: <code>setSelected(true)</code><br>
Read: <code>isSelected()</code>
</div>

</div>
</div>

---

## JRadioButton: Choose Exactly One

A radio button works like the buttons on an old radio: pressing one releases the others. For several buttons to exclude each other, they must belong to one `ButtonGroup`.

1. In Matisse, drag a **Button Group** from the Palette onto the form (it appears in the Inspector as `buttonGroup1`).
2. Select each radio button and set its `buttonGroup` property to `buttonGroup1`.
3. Set `selected = true` on one radio button as the initial choice.

```java
genderGroup.add(maleRadio);
genderGroup.add(femaleRadio);
```

---

## Common Mistake: Radio Buttons Without a ButtonGroup

<div class="cols">
<div>

<div class="warn-box">
<b>Wrong:</b> leaving two <code>JRadioButton</code> without a <code>ButtonGroup</code>.
</div>

**Result:** both buttons can be selected at the same time, so `maleRadio.isSelected()` and `femaleRadio.isSelected()` are both `true`. The "choose exactly one" rule no longer holds.

</div>
<div>

![Two radio buttons, Male and Female, both selected because there is no ButtonGroup](../assets/screenshots/pertemuan-14/p14-radio-nogroup.png)

</div>
</div>

---

## JComboBox: Choosing from a Closed List

<div class="cols">
<div>

Like a menu: the list stays hidden until it is opened, then one item is chosen.

| Property | Change |
|---|---|
| model | the list of items ("..." editor) |
| selectedIndex | `setSelectedIndex(1)` |
| editable | `setEditable(false)` |
| enabled | `setEnabled(false)` |

</div>
<div>

![A combo box: the second item selected, a disabled version, and the opened view](../assets/screenshots/pertemuan-14/p14-combo.png)

</div>
</div>

---

## Code Example: Reading the User's Choice

```java
boolean reading = readingCheck.isSelected();
String gender = maleRadio.isSelected() ? "Male" : "Female";
String program = (String) programCombo.getSelectedItem();
int index = programCombo.getSelectedIndex();
```

`isSelected()` reads check boxes and radio buttons. `getSelectedItem()` returns an `Object`, so it must be cast to `String`; `getSelectedIndex()` returns the item's position (starting from 0).

---

## Trace It: Reading Three Choices

1. The user checks **Reading**.
2. The user selects the **Female** radio button.
3. The user opens the combo box and chooses **Information Systems** (the second item).
4. The result: `readingCheck.isSelected()` is `true`, `maleRadio.isSelected()` is `false`, `getSelectedItem()` returns `"Information Systems"`, and `getSelectedIndex()` returns `1`.

---

## Exercise

The user checks **Coding** and **Music**, leaves **Reading** unchecked, then selects the **Female** radio button.

What are the values of `readingCheck.isSelected()`, `codingCheck.isSelected()`, `musicCheck.isSelected()`, and `maleRadio.isSelected()`?

---

## Exercise Answer

`readingCheck.isSelected()` is **false**, `codingCheck.isSelected()` is **true**, `musicCheck.isSelected()` is **true**, and `maleRadio.isSelected()` is **false**, because selecting **Female** automatically releases **Male** within the same `ButtonGroup`. Check boxes do not affect one another.

---

## Part 1 Summary

- `JCheckBox` stands alone; `JRadioButton` excludes the others only when they are in one `ButtonGroup`.
- `JComboBox` chooses from a closed list; its content is set through the `model` property.
- Choices are read with `isSelected()`, `getSelectedItem()`, and `getSelectedIndex()`.

Next: Part 2 covers components that display many pieces of data at once: lists and tables.

---

<!-- _class: divider -->

# Part 2
## Lists and Tables

Session 2 of 4

---

## Why Does This Matter?

Nearly every application displays a collection of data: a contact list, an inbox, products, or students who have registered. The user then picks one row and runs an action on it.

<div class="term-box">
The pattern "show many items, pick one, run an action" exists in e-mail clients, file managers, and spreadsheet applications. Mastering it once means you know how list-based interfaces work everywhere.
</div>

---

## JList: A List That Can Be Selected

Like a shopping list: items are arranged downward and one item can be marked.

```java
DefaultListModel<String> model = new DefaultListModel<>();
model.addElement("OOP");
model.addElement("Database");
courseList.setModel(model);
```

Main properties: `model` (the content of the list) and `selectionMode` (one or many items).

---

## The View and the Data Are Separate: The Model

![A course list on the left and a student table on the right](../assets/screenshots/pertemuan-14/p14-list-table.png)

<div class="term-box">
<code>JList</code> and <code>JTable</code> only <i>display</i> data; what stores it is the <b>model</b> (<code>DefaultListModel</code>, <code>DefaultTableModel</code>). Changing the model automatically changes the display, like a bulletin board that follows the contents of its archive.
</div>

---

## JTable: A Table of Rows and Columns

1. Drag a **Table** from the Palette onto the form; NetBeans automatically wraps it in a **Scroll Pane**.
2. Select the table, open the `model` property, click "...", then set the columns in **Table Contents** (for example `NIM`, `Name`, `Program`).
3. Clear the data rows: the table will be filled through code.
4. Name the variable `studentTable`.

<div class="tip-box">
A table is always placed inside a <code>JScrollPane</code> so that the column headers appear and the rows can be scrolled.
</div>

---

## Code Example: Changing the Table Content

```java
DefaultTableModel model = (DefaultTableModel) studentTable.getModel();
model.addRow(new Object[]{"254107020001", "Nadia", "Informatics"});
model.removeRow(0);
model.setRowCount(0);
```

`addRow` adds one row, `removeRow` deletes a specific row, and `setRowCount(0)` empties the whole table.

---

## Trace It: Adding Rows to a Table

```java
model.addRow(new Object[]{"254107020001", "Nadia", "Informatics"});
model.addRow(new Object[]{"254107020002", "Sari", "Information Systems"});
```

1. Two rows are added to the model, in order from the top.
2. `JTable` redraws itself from the model.
3. Two rows appear: **Nadia** in row 0 and **Sari** in row 1. Row indexes start at 0.

---

## The Selected Row: getSelectedRow()

<div class="cols">
<div>

```java
int row = studentTable.getSelectedRow();
if (row < 0) {
    return;
}
Object nim = studentTable.getValueAt(row, 0);
```

`getSelectedRow()` returns the index of the highlighted row, or `-1` if nothing is selected. `getValueAt(row, column)` reads a cell.

</div>
<div>

![A table with one row selected and the Deactivate button enabled](../assets/screenshots/pertemuan-14/p14-selection-row.png)

</div>
</div>

---

## Prevent, Not Just Handle: A Button That Follows the Selection

<div class="cols">
<div>

![With no row selected, the Deactivate button is disabled](../assets/screenshots/pertemuan-14/p14-selection-none.png)

</div>
<div>

```java
studentTable.getSelectionModel()
    .addListSelectionListener(evt -> {
        deactivateButton.setEnabled(
            studentTable.getSelectedRow() >= 0);
    });
```

The Deactivate button stays disabled until a row is selected, so the "no row selected" error is prevented by design.

</div>
</div>

---

## Common Mistake: Casting to TableModel

<div class="warn-box">
<b>Wrong:</b> writing <code>TableModel model = studentTable.getModel();</code> and then calling <code>model.addRow(...)</code>.
</div>

**Right:** the `TableModel` interface has no `addRow()` or `removeRow()`; only `DefaultTableModel` does. Use an explicit cast: `(DefaultTableModel) studentTable.getModel()`.

---

## Exercise

No row of the table is selected. The following code runs:

```java
int row = studentTable.getSelectedRow();
String nim = (String) studentTable.getValueAt(row, 0);
```

What happens, and how can it be prevented in two ways?

---

## Exercise Answer

`getSelectedRow()` returns `-1`, then `getValueAt(-1, 0)` throws an `ArrayIndexOutOfBoundsException`. **Way 1:** check `if (row < 0) { return; }` before using the index. **Way 2:** disable the action button through a `ListSelectionListener` so that this code is never reached without a selected row.

---

## Part 2 Summary

- `JList` and `JTable` display data from a model; changing the model changes the display.
- Table rows are added with `addRow`, removed with `removeRow`, and cleared with `setRowCount(0)` through `DefaultTableModel`.
- `getSelectedRow()` is `-1` when nothing is selected; a `ListSelectionListener` enables a button only when a row is selected.

Next: Part 3 compares two ways of arranging a form: with code and with NetBeans.

---

<!-- _class: divider -->

# Part 3
## Arranging the Layout: with Code or with NetBeans

Session 3 of 4

---

## Why Does This Matter?

Components that are only added without being arranged pile up in one place. Arranging the layout is often the most time-consuming part of building a GUI.

<div class="term-box">
That is why it is important to know two ways of arranging it and the strengths of each: through code, or through NetBeans Matisse. Choosing the right way saves time and reduces layout bugs.
</div>

---

## Who Decides the Position? The Layout Manager

A component does not decide its own position. A panel has a <i>layout manager</i>, an object that decides where each component is placed, like a venue planner who places the tables and chairs.

<div class="term-box">
The panel calls the layout manager every time its size changes. The choice of layout manager determines the arrangement: in a row, in a grid, or filling the edges. We do not study every kind; it is enough to know that something does the arranging, and that code and Matisse both use it.
</div>

---

## Arranging with Code

```java
JPanel form = new JPanel(new GridLayout(2, 2, 6, 6));
form.add(new JLabel("NIM:"));
form.add(new JTextField(10));
form.add(new JLabel("Name:"));
form.add(new JTextField(10));
form.setBorder(BorderFactory.createTitledBorder("Student data"));
frame.add(form);
frame.pack();
```

The panel is created with a 2 x 2 grid layout, components are added in order, then `pack()` sizes the window to fit its content.

---

## Arranging with NetBeans Matisse

1. Drag a component from the Palette onto the form.
2. Snap guides appear when the component is near an edge or another component; release it on a guide.
3. Drag the component's handles to resize it.
4. NetBeans writes the `GroupLayout` code in Generated Code:

```java
layout.setHorizontalGroup(
    layout.createParallelGroup(GroupLayout.Alignment.LEADING)
        .addGroup(layout.createSequentialGroup()
            .addContainerGap()
            .addComponent(nameLabel)
            .addComponent(nameField))
);
```

---

## Comparison: with Code and with NetBeans

| Aspect | With code | With NetBeans Matisse |
|---|---|---|
| How it works | type code, run to see the result | drag in the Design tab, the result is visible immediately |
| Layout code | written by you, short | generated, long |
| Changing a position | edit code, run again | drag the component again |
| Control | full, down to the detail | enough for most forms |
| What to watch | position and size calculations | do not edit the Generated Code block |
| Needs NetBeans | no | yes |

---

## When to Choose Which?

<div class="cols">
<div>

<div class="term-box">
<b>With code</b> when the layout is simple, the components are created while the program runs (for example the number of buttons depends on data), or you are not using NetBeans.
</div>

</div>
<div>

<div class="term-box">
<b>With Matisse</b> when the form is fixed and has many components, or its appearance changes often.
</div>

</div>
</div>

<div class="tip-box">
The two can be combined: arrange the skeleton of the form in Matisse, and write anything that depends on data or user actions in code, outside the Generated Code block.
</div>

---

## Appearance Properties: Border and Size

<div class="cols">
<div>

| Property | Change |
|---|---|
| border | `setBorder(...)` |
| preferredSize | `setPreferredSize(...)` |
| pack | `pack()` |
| location | `setLocationRelativeTo(null)` |
| resizable | `setResizable(false)` |

</div>
<div>

![A panel with a titled border, Student data, holding two label and field pairs](../assets/screenshots/pertemuan-14/p14-titledborder.png)

</div>
</div>

---

## Common Mistake: Arranging with Fixed Coordinates

<div class="warn-box">
<b>Wrong:</b> using <code>setLayout(null)</code> and then fixing every component's position with <code>setBounds(x, y, width, height)</code>.
</div>

**Result:** the layout looks right on your screen, but is cut off or messy on other screens and font sizes, and the window does not adapt when it is resized. Layout managers (including the `GroupLayout` that Matisse generates) adapt automatically.

---

## Exercise

A student builds a form with `setLayout(null)` and `setBounds(...)`. On a friend's laptop, which has a smaller screen and a larger system font, the Save button is cut off.

Why does this happen, and which way of arranging is safer?

---

## Exercise Answer

Coordinates and sizes are written as fixed numbers, so they do not adapt to a different font size or screen. A safer way is to use a layout manager, either written in code (for example `GridLayout`) or arranged in Matisse (`GroupLayout`), because positions and sizes are recalculated according to the conditions while the program runs.

---

## Part 3 Summary

- A layout manager decides the position of components; code and Matisse both use it.
- With code: short and fully controllable, but the result only shows when the program runs. With Matisse: visual and quick to change, but the code is long and must not be edited.
- The two can be combined; avoid fixed coordinates.

Next: Part 4 completes the form with dialogs and input validation.

---

<!-- _class: divider -->

# Part 4
## Dialogs and Validation

Session 4 of 4

---

## Why Does This Matter?

Most bugs reported by users of real applications come from unexpected input that was never validated: a field left empty, letters typed into a number, a format that differs from what was expected.

<div class="term-box">
Checking input at its entry point, then telling the user through a readable dialog, prevents the program from crashing and closes security holes that come from trusting data blindly.
</div>

---

## JOptionPane: A Ready-Made Dialog

<div class="cols">
<div>

```java
JOptionPane.showMessageDialog(this,
        "Name is required.",
        "Invalid input",
        JOptionPane.ERROR_MESSAGE);
```

One call shows a message dialog. The last parameter sets the icon: `ERROR_MESSAGE`, `WARNING_MESSAGE`, or `INFORMATION_MESSAGE`.

</div>
<div>

![An error message dialog titled Invalid input](../assets/screenshots/pertemuan-14/p14-dialog-error.png)

</div>
</div>

---

## Confirmation and Input Dialogs

<div class="cols">
<div>

![h:150 A confirmation dialog, Save Nadia, with Yes and No buttons](../assets/screenshots/pertemuan-14/p14-dialog-confirm.png)

![h:150 An input dialog, Entry year, with a text field](../assets/screenshots/pertemuan-14/p14-dialog-input.png)

</div>
<div>

```java
int choice = JOptionPane.showConfirmDialog(
    this, "Save Nadia?", "Confirm",
    JOptionPane.YES_NO_OPTION);

String input = JOptionPane.showInputDialog(
    this, "Entry year:");
```

`showConfirmDialog` returns the chosen option as a number (`YES_OPTION`), and `showInputDialog` returns the input as a `String`.

</div>
</div>

---

## JDialog: Your Own Dialog Window

<div class="term-box">
<code>JOptionPane</code> is enough for messages, confirmations, and a single input. For a small one-time form, create a subclass of <code>JDialog</code> through Matisse (<b>New > JDialog Form</b>) with the constructor <code>super(parent, true)</code>. A <b>modal</b> dialog blocks interaction with its parent window until it is closed.
</div>

Arranging components inside it works the same way as in a `JFrame`: the Palette, the Properties panel, then handlers.

---

## Validating with try and catch

```java
int year;
try {
    year = Integer.parseInt(yearField.getText().trim());
} catch (NumberFormatException e) {
    // show a dialog, then return
}
```

`Integer.parseInt(...)` throws a `NumberFormatException` when the input is not a number. This `try`/`catch` pattern is the same as the exception handling in Meeting 10; the difference is that the failure message now appears as a dialog.

---

## Common Mistake: Forgetting return After a Dialog

<div class="warn-box">
<b>Wrong:</b> showing an error dialog inside <code>catch</code> but not writing <code>return;</code> afterwards.
</div>

**Right:** a dialog only shows a message; it does not stop the method. Without `return;`, the code below still runs with an invalid value (or does not compile because `year` has not been assigned).

---

## Cancel Returns null

<div class="warn-box">
<b>Wrong:</b> calling <code>input.trim()</code> directly on the result of <code>showInputDialog(...)</code>.
</div>

**Right:** when the user presses Cancel, `showInputDialog` returns `null`, not an empty string. Calling `trim()` on `null` throws a `NullPointerException`, not a `NumberFormatException`. Check `if (input == null) { return; }` first.

---

## Code Example: Saving to the Table

```java
String program = (String) programCombo.getSelectedItem();
String gender = maleRadio.isSelected() ? "Male" : "Female";
DefaultTableModel model = (DefaultTableModel) studentTable.getModel();
model.addRow(new Object[]{nim, name, year, program, gender});
```

After every input passes validation and the user answers **Yes**, the data is read from the choice components and added to the table model.

---

## The Complete Registration Form

<div class="cols wide">
<div>

![The complete registration form: three input fields, a program combo box, gender radio buttons, three hobby check boxes, Save and Deactivate buttons, and a table](../assets/screenshots/pertemuan-14/p14-registration-v2-rows.png)

</div>
<div>

Components used: `JTextField` x3, `JComboBox`, `JRadioButton` x2 with a `ButtonGroup`, `JCheckBox` x3, `JButton` x2, `JTable`, `JOptionPane`.

</div>
</div>

---

## Trace It: Pressing Save

1. Name is empty: the dialog **Name is required.** appears and the method stops (`return`).
2. Entry year is filled with `20x5`: `parseInt` throws a `NumberFormatException`, the dialog **Entry year must be a number.** appears, and the method stops.
3. Every input is correct: the confirmation dialog **Save Nadia?** appears.
4. The user answers **No**: the method stops. The user answers **Yes**: a new row is added to the table.

---

## Exercise

```java
try {
    year = Integer.parseInt(yearField.getText().trim());
} catch (NumberFormatException e) {
    JOptionPane.showMessageDialog(this, "Year must be a number.");
}
model.addRow(new Object[]{nim, name, year});
```

This code does not write `return;` inside `catch`. What can go wrong, and how is it fixed?

---

## Exercise Answer

Without `return;`, `addRow` still runs even though `year` is not valid: the compiler rejects it because `year` may not have been assigned, or, if `year` already has an initial value, a row with the wrong year is saved. Add `return;` as the last line inside `catch`.

---

## Part 4 Summary

- `JOptionPane` provides ready-made message, confirmation, and input dialogs; `JDialog` is for small forms of your own.
- Validation uses `try`/`catch` (`NumberFormatException`) and must end with `return;`; the result of `showInputDialog` can be `null` when Cancel is pressed.
- The complete form combines text, choice, table components, and dialogs.

---

## Meeting 14 Summary

- Choice components (`JCheckBox`, `JRadioButton` + `ButtonGroup`, `JComboBox`) limit input to valid answers and are read through `isSelected()` or `getSelectedItem()`.
- `JList` and `JTable` display data from a model; the selected row is read through `getSelectedRow()` and used to disable buttons until something is selected.
- The layout can be arranged with code or with Matisse; dialogs and validation protect the program from unexpected input.

---

<!-- _class: lead -->

# References

Deitel, *Java How to Program*, the GUI Components and Exception Handling chapters

Oracle Java Tutorials: ["How to Use Tables"](https://docs.oracle.com/javase/tutorial/uiswing/components/table.html), ["How to Make Dialogs"](https://docs.oracle.com/javase/tutorial/uiswing/components/dialog.html), ["How to Use Combo Boxes"](https://docs.oracle.com/javase/tutorial/uiswing/components/combobox.html)

Hands-on practice for this material is available in the Practicum: Object-Oriented Programming (RTI253008) jobsheet, Meeting 14

---

## Stage 2 (Meeting 14): Choices, a Table, and Validation

1. Each member adds at least one choice component to their screen: a `JCheckBox`, a `JRadioButton` with a `ButtonGroup`, or a `JComboBox`.
2. At least one group screen shows data in a `JTable`, and its action button is enabled only when a row is selected.
3. Every screen validates its input (`try`/`catch` or an empty check), shows a message through `JOptionPane`, and ends with `return;`.
4. For each screen, decide whether its layout was arranged in Matisse or in code, and write one sentence of reasoning.

---

## Submission and Assessment Criteria

Submit one NetBeans project (zip), one screenshot per screen, and a list of who owns each screen. The group leader combines the screen classes into one project by copying the files. Each group demonstrates its prototype for about five minutes.

Assessment criteria:

- Fit of the screens with the PBL product
- Choosing the right components
- Properties set through the panel and through code
- Input validation and dialog messages
- Consistency across screens and a fair split of the screens
