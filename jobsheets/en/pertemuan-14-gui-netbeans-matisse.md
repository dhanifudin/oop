# Practicum Jobsheet: Meeting 14
## GUI with NetBeans Matisse (Part 2)

| | |
|---|---|
| **Course** | Practicum: Object-Oriented Programming (RTI253008) |
| **Meeting** | 14 (Week 14) |
| **Duration** | 1 &times; 4 &times; 50' practicum; 1 &times; 1 &times; 50' independent assignment/report |

## A. Practicum Outcomes

After completing this jobsheet, students will be able to:

1. Complete the screens of their own case study with choice components, a table or list, and dialogs.
2. Add `JCheckBox`, `JRadioButton` with a `ButtonGroup`, `JComboBox`, `JTable`, `JList`, and `JDialog`, then read the user's choices from code.
3. Enable an action button only when a row is selected, and validate input with `JOptionPane` before using it.
4. Compare arranging a layout in NetBeans Matisse with arranging it in code.

## B. Preparation and Prerequisites

- **Tools**: JDK 17 or newer, NetBeans.
- **Projects**: continue the two projects from Meeting 13: `bank-mini` (the guided example, with `BankMiniFrame` and `CustomerPracticeForm`) and your case study project.
- **Bank Mini not finished yet?** Download the Meeting 14 starter from the course materials site, then open it through **File > Open Project**.
- **Case study card**: add the following rows to the card from Meeting 13.

| Item | Example (Bank Mini) | Your case study |
|-----------------------|-----------------------------|---------------------------------|
| Limited choices | account type, SMS notification | |
| Many records | account list, history | |
| Actions on the selected record | deposit, withdraw | |
| Inputs that must be validated | owner, initial balance | |

> **Without NetBeans?** The form and dialog design steps (using the GUI Builder) require NetBeans. Use a laboratory computer if NetBeans is not installed. The Bank Mini guided example can also be run from the finished `BankMiniFrame.java` and `AddAccountDialog.java` files with `mvn -q compile exec:java`.

## C. Work Steps

Each step contains a **guided example** on Bank Mini, then **your turn** on your own case study. The guided example only needs to run; spend most of the time on your own screens.

| Step | Meeting 14 slide material | Main components | Time |
|---|---|---|---|
| 1. Choices and dialog | Part 1 | `JComboBox`, `JCheckBox`, `JRadioButton`, `JDialog` | 70' |
| 2. Tables and lists | Part 2 | `JTable`, `JList`, the selected row | 70' |
| 3. Layout | Part 3 | Matisse and layout in code | 25' |
| 4. Dialogs and validation | Part 4 | `JOptionPane`, `try`/`catch` | 35' |

### Step 1: Choice Components and the Add-Account Dialog

**Concept from the slides:** Meeting 14, Part 1 (choice components) and Part 4 (`JDialog`).

**Purpose of this step:** offer the user valid choices and read those choices from code.

> **Concept Brief: `JDialog`, a Modal Window.** A `JFrame` suits a main window but not a one-time form such as "add account": once it is finished or cancelled, the window should close and control should return to the calling window. `JDialog` is made for that need. A modal dialog (`true`) blocks interaction with the calling window while it is open.

**Guided example A: the add-account dialog**

1. Right-click package `id.ac.polinema.ui` > **New > Other... > Swing GUI Forms > JDialog Form**. Name it `AddAccountDialog`.
2. From **Swing Containers**, drag a **Panel** onto the form, name it `formPanel`, then **Set Layout > Grid Layout** with rows = 5, columns = 2, hgap and vgap = 6.
3. Drag into `formPanel` in order: Label "Account Number:" and Label `accountNumberValueLabel` (not a Text Field, since its value is generated automatically); Label "Owner:" and Text Field `ownerField`; Label "Phone:" and Text Field `phoneField`; Label "Type:" and Combo Box `accountTypeCombo`; Label "Initial Balance:" and Text Field `initialBalanceField`.
4. In the **Properties** of `accountTypeCombo`, open the **model** property editor and fill in two values: `Savings` and `Checking`.
5. Drag a second **Panel** below it, name it `buttonsPanel`, Grid Layout rows = 1, columns = 2, containing the **Save** (`saveButton`) and **Cancel** (`cancelButton`) buttons.
6. Double-click **Save** and **Cancel** to create their handlers.

| Component | Property | Value |
|---|---|---|
| accountNumberValueLabel | text | `A001` (initial value, replaced through code) |
| accountTypeCombo | model | `Savings`, `Checking` |
| saveButton, cancelButton | text | `Save`, `Cancel` |

> ✅ **Checkpoint (design):** the **Design** tab shows five label and input pairs, then the Save and Cancel buttons below.

In the **Source** tab, change the constructor so it accepts `Bank` and is always modal, then fill in the handlers:

![AddAccountDialog.java, constructor](../assets/code/pertemuan-14/p14-01-addaccountdialog-constructor.png){width=68%}

![AddAccountDialog.java, saveButtonActionPerformed validating input](../assets/code/pertemuan-14/p14-01-addaccountdialog-validate.png){width=72%}

![AddAccountDialog.java, saveButtonActionPerformed creating and saving an Account](../assets/code/pertemuan-14/p14-01-addaccountdialog-build.png){width=72%}

The account number always comes from `Bank.nextAccountNumber()` and is shown in a `JLabel`, so the user cannot type a clashing number: the error is prevented by design.

Connect the dialog to `BankMiniFrame`:

1. In the **Design** tab of `BankMiniFrame`, drag a **Panel** below `accountScrollPane`, name it `buttonsPanel`, Grid Layout rows = 1, columns = 2.
2. Fill the panel with a new **Add Account...** button (`addAccountButton`) and move the **Refresh** button into it.
3. Double-click **Add Account...**, then fill in the methods in the **Source** tab:

![BankMiniFrame.java, field bank and constructor](../assets/code/pertemuan-14/p14-01-bankminiframe-constructor.png){width=60%}

![BankMiniFrame.java, methods seedSampleAccounts and loadAccounts](../assets/code/pertemuan-14/p14-01-bankminiframe-seedload.png){width=68%}

![BankMiniFrame.java, addAccountButtonActionPerformed](../assets/code/pertemuan-14/p14-01-bankminiframe-addaccounthandler.png){width=60%}

<!-- TODO(screenshot): mock-up SVG, bukan tangkapan layar asli (sandbox penulisan tidak punya X server/Xvfb). Ganti dengan screenshot AddAccountDialog sungguhan begitu ada akses ke display; lihat conventions/bank-mini.md bagian "Verifikasi visual GUI tanpa NetBeans/X server". -->
![Mock-up of the Add Account dialog with account number A003 filled in automatically](../assets/uml/p14-add-account-dialog.png){width=55%}

> ✅ **Checkpoint:** **Run Project** (F6), click **Add Account...**. The dialog opens with the account number already filled in. Enter the owner and initial balance, choose the account type, click **Save**: the dialog closes and a new row appears in the table.

> ⚠️ **If it fails:** an "Invalid input" dialog although the input looks correct means the initial balance contains thousand separators or a currency symbol. An empty account number means `accountNumberValueLabel.setText(...)` is not called after `initComponents()`.

**Guided example B: check boxes and radio buttons**

Open `CustomerPracticeForm` from Meeting 13 (or create a new JFrame Form). Drag two **Radio Buttons** (`savingsRadio` with text `Savings`, `checkingRadio` with text `Checking`), one **Button Group** (name it `typeGroup`), one **Check Box** `smsCheck` with text `SMS notification`, and one **Button** `showButton` with text `Show`. Fill in the constructor and the handler:

![Example ButtonGroup, JRadioButton, and JCheckBox with their handler](../assets/code/pertemuan-14/p14-contoh-choices.png){width=76%}

> ✅ **Checkpoint:** run the form (Shift+F6). **Savings** is selected from the start. Choose **Checking**, tick **SMS notification**, click **Show**: the dialog shows `Checking, SMS: true`. Selecting one radio button releases the other.

**Your turn**

1. Pick the data on your card whose answers are limited, then add the matching choice components to your screen: at least one `JComboBox`, and one `JRadioButton` (in a `ButtonGroup`) or `JCheckBox`.
2. Fill the choice list through the **model** property, and set an initial choice.
3. Read every choice in a button handler, then display the result.
4. If your screen has an "add data" form, build it as a modal `JDialog`.

**Checklist:**

- [ ] Each choice component matches the kind of data (one choice or many).
- [ ] Radio buttons are in one `ButtonGroup`.
- [ ] There is a sensible initial choice.
- [ ] The choices are read and displayed after the button is pressed.

### Step 2: Tables, Lists, and the Selected Row

**Concept from the slides:** Meeting 14, Part 2 (lists and tables).

**Purpose of this step:** display many records and run an action only on the selected one.

> **Concept Brief: The Selected Row on a `JTable`.** `getSelectedRow()` returns the index of the highlighted row, or `-1` if nothing is selected, and `getValueAt(row, column)` reads a cell. Instead of checking for `-1` in every button and showing a warning, the selection is watched through a `ListSelectionListener` to enable or disable the buttons, so that error is prevented by design.

**Guided example A: deposit and withdraw**

1. In `BankMiniFrame` (Design), change `buttonsPanel` to rows = 1, columns = 4.
2. Drag two new buttons between **Add Account...** and **Refresh**: **Deposit...** (`depositButton`) and **Withdraw...** (`withdrawButton`).
3. In the **Properties** of both buttons, clear the **enabled** checkbox, then double-click each to create its handler.

| Component | Property | Value |
|---|---|---|
| depositButton, withdrawButton | text | `Deposit...`, `Withdraw...` |
| depositButton, withdrawButton | enabled | unchecked |

**See the code:** the Generated Code block contains `depositButton.setEnabled(false);`. This initial value is set through the panel because it is certain at design time, while the change that follows the user's selection is written in code in `configureSelectionListener()`.

![BankMiniFrame.java, configureSelectionListener](../assets/code/pertemuan-14/p14-02-selectionlistener.png){width=62%}

![BankMiniFrame.java, getSelectedAccount](../assets/code/pertemuan-14/p14-02-getselectedaccount.png){width=60%}

![BankMiniFrame.java, depositButtonActionPerformed](../assets/code/pertemuan-14/p14-02-deposithandler.png){width=72%}

![BankMiniFrame.java, withdrawButtonActionPerformed validating input](../assets/code/pertemuan-14/p14-02-withdrawhandler-validate.png){width=72%}

![BankMiniFrame.java, withdrawButtonActionPerformed calling withdraw](../assets/code/pertemuan-14/p14-02-withdrawhandler-call.png){width=60%}

Call `configureSelectionListener()` in the constructor, after `loadAccounts()`.

<!-- TODO(screenshot): mock-up SVG, bukan tangkapan layar asli. Ganti dengan screenshot BankMiniFrame sungguhan begitu ada akses ke display; lihat conventions/bank-mini.md bagian "Verifikasi visual GUI tanpa NetBeans/X server". -->
![Mock-up of the BankMiniFrame window with one row selected and the Deposit and Withdraw buttons enabled](../assets/uml/p14-window-selected.png){width=62%}

> ✅ **Checkpoint:** **Run Project** (F6). **Deposit...** and **Withdraw...** stay disabled until a row is selected. **Deposit...** increases the balance, and a **Withdraw...** beyond the limit shows an error dialog.

> ⚠️ **If it fails:** buttons that stay enabled without a selection mean the **enabled** property was not cleared or `configureSelectionListener()` is not called.

**Guided example B: `JList`**

On the practice form, drag a **List** (NetBeans wraps it in a Scroll Pane), name it `historyList`, and call the following method in the constructor after `initComponents()`:

![Example of filling a JList through DefaultListModel](../assets/code/pertemuan-14/p14-contoh-list.png){width=62%}

> ✅ **Checkpoint:** the list shows two items, `DEPOSIT 100000` and `WITHDRAW 50000`, and one item can be selected.

**Your turn**

1. Add a screen that displays the many records from your card with a `JTable` (or a `JList` if the data has one column).
2. Set the columns through **Table Contents**, then fill the rows through `DefaultTableModel` in code.
3. Add a button that works on the selected record (for example Deactivate or Detail), disabled at first and enabled only when a row is selected:

![Example of enabling a button only when a row is selected](../assets/code/pertemuan-14/p14-contoh-selection.png){width=72%}

**Checklist:**

- [ ] The table or list is inside a Scroll Pane with suitable column titles.
- [ ] Data is added through the model, not typed in Design.
- [ ] The action button is disabled without a selection and enabled after one.
- [ ] The action works on the correct row.

### Step 3: Layout, Matisse or Code

**Concept from the slides:** Meeting 14, Part 3.

**Purpose of this step:** feel the difference between arranging a layout in Matisse and in code on the same display.

**Guided example: a panel in code**

`formPanel` in Step 1 was arranged in Matisse. Now build a similar display in code: **New > Java Class** (not a JFrame Form) named `LayoutByCodeExample`, declare `public class LayoutByCodeExample extends JFrame`, add the following constructor and `main`, then add the imports with **Ctrl+Shift+I**:

![Example of arranging a panel with GridLayout in code](../assets/code/pertemuan-14/p14-contoh-layout.png){width=76%}

> ✅ **Checkpoint:** run it with **Run File** (Shift+F6). The window shows a panel titled `Customer` with two label and field pairs.

| Aspect | Matisse | Code |
|---|---|---|
| Seeing the result | immediately in the Design tab | after the program runs |
| Changing the arrangement | drag components | edit lines of code |

**Your turn**

1. Arrange one small panel of your case study in code (a new class like the example).
2. Arrange the same panel in Matisse.
3. Write one sentence: which way you choose for that screen, and why.

**Checklist:**

- [ ] Both versions of the panel run.
- [ ] The reason for your choice is written.

### Step 4: Dialogs and Validation

**Concept from the slides:** Meeting 14, Part 4.

**Purpose of this step:** make sure wrong data is rejected with a clear message.

**Guided example: validation in Bank Mini**

Run `BankMiniFrame`, trigger each condition below, and observe the result:

| Condition | Result |
|---|---|
| Owner left empty in the add dialog | dialog "Owner name is required." |
| Letters typed as the initial balance | dialog "Initial balance must be a number." |
| The amount dialog closed with Cancel | nothing happens (`input == null`) |
| Letters typed as the deposit amount | dialog "Amount must be a number." |
| A withdrawal beyond the limit | dialog "Withdrawal failed" |

**Why does it work this way?** Every failed check ends with `return`, so the lines below it never run with invalid data.

**Your turn**

1. Write at least three validation rules on your card (required field, number, value range).
2. Apply them in the handler: show a message with `JOptionPane` and end with `return`. An example number check, which catches `NumberFormatException`:

![Example number validation with try, catch, a dialog, and return](../assets/code/pertemuan-14/p14-contoh-validation.png){width=76%}

3. Add a confirmation dialog (`showConfirmDialog`) before deleting or saving important data.

**Checklist:**

- [ ] Three validation rules are applied, each with a message that explains how to fix it.
- [ ] The program never crashes on wrong input or a cancelled dialog.
- [ ] There is at least one confirmation dialog.

## D. Assignment and Deliverables

Submit the following according to the format requested by the instructor:

- Screenshots of the guided examples: `BankMiniFrame` (including one failed Withdraw), `CustomerPracticeForm`, and `LayoutByCodeExample`.
- Your case study project (zip), with a screenshot of every screen and one screenshot of a validation dialog.
- The completed Case Study Card and all checklists ticked.
- **Short explanation** (2 to 3 sentences per question):
  1. Why did you choose those choice components and that table or list?
  2. Which properties did you set through the panel and which through code (for example `enabled`), and why?
  3. Name one of your validation rules and what happens when it is broken.

The result of this jobsheet can be used directly as your screens in the group assignment, the Swing prototype for the PBL product.

**Extra challenge (not graded):** add a **Process Month End** button to `BankMiniFrame` (columns = 5) that calls `bank.processMonthEnd()` and then shows the dialog "Month-end processing complete.". The following diagram is only a sketch:

![Sketch of BankMiniFrame.processMonthEndButtonActionPerformed, calling Bank.processMonthEnd](../assets/uml/p14-tugas-processmonthend.png){width=55%}

Note that `BankMiniFrame` can still be opened without a login. The Persistence with JDBC and Authentication Mechanism topic adds a login and database storage.

## E. Grading Criteria

| Component | Weight | Full Marks (100%) | Minimum Criteria |
|---|---:|---|---|
| Bank Mini guided example | 25% | All example checkpoints are met | The add dialog and a deposit or withdraw button work |
| Your own case study screens | 60% | All checklists of Steps 1 to 4 are met | The screen runs, some checklist items are met |
| Short explanation | 15% | All three answers are accurate and about your own screens | Answers exist even if incomplete |
