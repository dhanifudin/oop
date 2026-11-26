# Practicum Jobsheet: Meeting 13
## GUI with NetBeans Matisse (Part 1)

| | |
|---|---|
| **Course** | Practicum: Object-Oriented Programming (RTI253008) |
| **Meeting** | 13 (Week 13) |
| **Duration** | 1 &times; 4 &times; 50' practicum; 1 &times; 1 &times; 50' independent assignment/report |

## A. Practicum Outcomes

After completing this jobsheet, students will be able to:

1. Design and build GUI screens for their own case study using NetBeans Matisse.
2. Add `JLabel`, `JTextField`, `JTextArea`, `JPasswordField`, and `JButton`, then set their properties through the Properties panel and through code.
3. Write button handlers that read the user's input and display the result.
4. Apply every technique demonstrated on Bank Mini to their own case study.

## B. Preparation and Prerequisites

- **Tools**: JDK 17 or newer, NetBeans (the main editor, with built-in support for Maven and the GUI Builder/Matisse).
- **Two Maven projects**: `bank-mini` as the guided example (from this meeting on, Bank Mini moves from a plain `javac`/`java` project to a **Maven** project), and one project of your own for your case study. Create both through **File > New Project > Java with Maven > Java Application** with Group Id `id.ac.polinema`.
- **Case study card**: fill it in before the practicum. The recommended case study is the screens you own in your group's PBL product (the same as the group assignment at the end of the slides). Any other real case is allowed.

| Item | Example (Bank Mini) | Your case study |
|-----------------------|-----------------------------|---------------------------------|
| Product | a bank account application | |
| Screens to build | account list, customer data | |
| Data entered or displayed | owner, PIN, note | |
| Actions (buttons) | Refresh, Save | |

- **Quick verification** before starting:
  ```bash
  java -version
  mvn -version
  ```
  If both print a version number without an error, you may continue.

> **Without NetBeans?** Step 1 (packages) can still be followed with a plain text editor and command-line Maven:
> ```bash
> mvn -q compile exec:java
> ```
> Steps 2 and 3 use Matisse, a built-in NetBeans feature with no command-line equivalent. Use a laboratory computer if NetBeans is not installed.

## C. Work Steps

Each step contains a **guided example** on Bank Mini, then **your turn** on your own case study. The guided example only needs to run; spend most of the time on your own screens.

| Step | Meeting 13 slide material | Main components | Time |
|---|---|---|---|
| 1. Packages | (project introduction) | packages and the Maven project | 30' |
| 2. Window and button | Parts 1 and 2 | `JFrame`, `JButton`, Properties | 70' |
| 3. Input components | Parts 3 and 4 | `JLabel`, `JTextField`, `JTextArea`, `JPasswordField` | 100' |

### Step 1: The model/repository/ui Packages

**Purpose of this step:** group classes by their role so the project stays organized once GUI classes start to be added.

> **Concept Brief: Packages (`package`).** A package groups classes by their role, like a folder groups files, and the package name follows the folder structure: a class in `id.ac.polinema.model` lives in the folder `id/ac/polinema/model`. Moving a class to another package requires two things. First, the `package` line in that file must be updated. Second, any class from a different package that uses it must be given an `import`. If either is missed, the compiler reports the error `package ... does not exist` or `cannot find symbol`.

**Guided example: Bank Mini**

So far, every Bank Mini class has sat directly in package `id.ac.polinema`. These classes are grouped into `id.ac.polinema.model` for data classes and core business rules (`Account` and its subclasses, `Customer`, `Transaction`, exceptions, interfaces), and `id.ac.polinema.repository` for data storage (`AccountRepository`, `InMemoryAccountRepository`). `Bank` and `Main` stay in the parent package `id.ac.polinema`, while package `id.ac.polinema.ui` is prepared for the GUI classes.

Move each file into its new package (right-click `src/main/java` > **New > Java Package**, then move files by drag-and-drop in the Projects window), update the `package` declaration on each file's first line, and add `import` for classes that now come from a different package:

![Bank.java with cross-package imports for model and repository](../assets/code/pertemuan-13/p13-01-bank.png){width=68%}

![Account.java with package model](../assets/code/pertemuan-13/p13-01-account.png){width=55%}

`Bank` also gets a new method, `getAllAccounts()`, which returns every account without printing it, since the GUI in Step 2 needs the raw data:

![Bank.java with method getAllAccounts](../assets/code/pertemuan-13/p13-01-bank-getall.png){width=60%}

> ✅ **Checkpoint:** run **Run Project** (F6). The output remains identical to before, from the SOLID Principle and Collections topic (the `Withdrawal failed`, `Withdrawal succeeded`, `interest applied`, `monthly fee`, and A003 transaction history lines).

> ⚠️ **If it fails:** if the error `package id.ac.polinema does not exist` or `cannot find symbol` appears, check that every moved file has had its `package` declaration updated, and that classes used across packages have been `import`ed.

**Your turn**

1. Open your case study project.
2. Create the package `id.ac.polinema.ui` for screen classes. If you already have data classes, put them in `id.ac.polinema.model`.
3. Write on your Case Study Card which screen you will build today.

**Checklist:**

- [ ] The case study project was created with Maven and runs.
- [ ] The `ui` package exists in your project.

### Step 2: Window, Button, and the Properties Panel

**Concept from the slides:** Meeting 13, Part 1 (windows and events) and Part 2 (Matisse and the Properties panel).

**Purpose of this step:** build one window with Matisse and practice the recipe for every component: add it from the Palette, set a property in the Properties panel, read the line NetBeans writes, then write the same change in code.

> **Concept Brief: The Table as a Preview.** The Bank Mini example displays the account list with a `JTable`. This component is covered fully in Meeting 14; today just follow the steps. A table only displays data from its model, so the code fills that model row by row.

**Guided example: BankMiniFrame**

The sketch of the screen: an `Account Number | Owner | Balance` table on top, one **Refresh** button below.

1. Right-click package `id.ac.polinema.ui` > **New > Other... > Swing GUI Forms > JFrame Form**. Name it `BankMiniFrame`.
2. From **Palette** > **Swing Containers**, drag a **Scroll Pane** onto the form, then drag a **Table** from **Swing Controls** INTO that Scroll Pane.
3. Right-click the table > **Table Contents...**. Delete the default columns, add three columns of type `Object`: `Account Number`, `Owner`, `Balance`, with 0 rows.
4. Drag a **Button** below the Scroll Pane, then in the **Properties** panel change **text** to `Refresh`.
5. Right-click each component > **Change Variable Name...**: `accountScrollPane`, `accountTable`, `refreshButton`.

| Component | Property | Value |
|---|---|---|
| accountTable | model | three columns, zero rows |
| refreshButton | text | `Refresh` |

**See the code:** open the **Source** tab and find `initComponents()`. Your settings become lines such as `refreshButton.setText("Refresh");` in the gray block. Read them only, do not edit them.

**Write it yourself:** double-click the **Refresh** button to create the handler, then fill in the following constructor, supporting methods, and handler (outside the gray block):

![BankMiniFrame.java, field bank and constructor](../assets/code/pertemuan-13/p13-02-bankminiframe-constructor.png){width=60%}

![BankMiniFrame.java, methods seedSampleAccounts and loadAccounts](../assets/code/pertemuan-13/p13-02-bankminiframe-seedload.png){width=68%}

![BankMiniFrame.java, refreshButtonActionPerformed](../assets/code/pertemuan-13/p13-02-bankminiframe-handler.png){width=60%}

Update `Main.java` so it runs `BankMiniFrame`:

![Main.java running BankMiniFrame](../assets/code/pertemuan-13/p13-02-main.png){width=68%}

Finally, set window and button properties through code. Add the following lines to the constructor, AFTER `initComponents()` (keep the other lines):

![Example of setting window and button properties in the constructor](../assets/code/pertemuan-13/p13-contoh-window.png){width=68%}

**Expected output:**

```
A window titled "Bank Mini" appears in the middle of the screen, cannot be resized,
and contains two rows:
A001 | Nadia | 500000.0
A002 | Sari  | 200000.0
Resting the cursor on the Refresh button shows "Reload the account list".
```

![BankMiniFrame display after running, showing two sample accounts](../assets/screenshots/pertemuan-13/p13-account-list.png){width=50%}

> ✅ **Checkpoint:** **Run Project** (F6) shows the window as in the output above, and Alt+R triggers the **Refresh** button.

> ⚠️ **If it fails:** an empty table means `loadAccounts()` is not called after `seedSampleAccounts()`, or the model is not cast to `DefaultTableModel`. A line you write inside `initComponents()` disappears when the design changes, so move it to the constructor.

**Your turn**

1. Right-click package `ui` in your project > **New > JFrame Form**, and name it after your screen (for example `BookingFrame`).
2. Set **title** in the Properties panel, then set `setResizable(false)` and `setLocationRelativeTo(null)` in the constructor.
3. Add one **Button** that matches your screen's action. Set **text** and **toolTipText** in the panel, and `setMnemonic(...)` in code.
4. Double-click that button, then write one line in the handler that changes the text of a `JLabel`.

**Checklist:**

- [ ] The window title matches your case study and the window appears in the middle of the screen.
- [ ] Variable names are clear, not `jButton1`.
- [ ] At least one property is set through the panel and one through code.
- [ ] Pressing the button produces a visible change.

### Step 3: Input Components

**Concept from the slides:** Meeting 13, Part 3 (labels, text fields, buttons) and Part 4 (building a form).

**Purpose of this step:** build a data-entry screen that uses `JLabel`, `JTextField`, `JTextArea`, and `JPasswordField`, then read what was entered.

**Guided example: a customer data practice form**

1. In package `id.ac.polinema.ui` of project `bank-mini`, create a **JFrame Form** named `CustomerPracticeForm`. This form is practice only and is not used in later meetings.
2. Drag from the Palette: three **Labels**, one **Text Field**, one **Text Area** (NetBeans wraps it in a Scroll Pane), one **Password Field**, one **Button**, and one **Label** for the result.
3. Set properties and variable names:

| Component | Variable name | Property |
|---|---|---|
| Labels | (any) | text `Owner:`, `Note:`, `PIN:` |
| Text Field | `nameField` | columns `20` |
| Text Area | `noteArea` | rows `4`, columns `20` |
| Password Field | `pinField` | columns `10` |
| Button | `saveButton` | text `Save` |
| Result label | `resultLabel` | text (one space) |

4. Set the remaining properties through code in the constructor, after `initComponents()`:

![Example of setting input component properties in the constructor](../assets/code/pertemuan-13/p13-contoh-inputs.png){width=62%}

5. Double-click **Save** and fill in its handler:

![Example Save handler that reads three input components](../assets/code/pertemuan-13/p13-contoh-save.png){width=80%}

**Why does it work this way?** `getText().trim()` removes spaces at both ends, so a field containing only spaces counts as empty. The content of a `JPasswordField` is read with `getPassword()` (a `char[]`), not `getText()`.

> ✅ **Checkpoint:** right-click `CustomerPracticeForm` > **Run File** (Shift+F6). Enter owner `Nadia` and PIN `1234`, then click **Save**: the label shows `Saved: Nadia (4 PIN digits)`. Clear the owner and click **Save**: the label shows `Owner name is required.`

> ⚠️ **If it fails:** a `NullPointerException` on start means a property line was written before `initComponents()`. A PIN that shows in plain text means a Text Field was used instead of a Password Field.

**Your turn**

1. Add components to your screen according to the data on your Case Study Card: at least two `JTextField`s, one `JTextArea`, and one `JPasswordField` if there is secret data (if there is none, build a simple login screen).
2. Give every input a `JLabel` that explains it, and a clear variable name.
3. Set `columns` in the panel and one other property (for example `setToolTipText`) in code.
4. Write a handler that reads every input, rejects empty required fields, and shows a summary in a label.

**Checklist:**

- [ ] Every input has a label and a clear variable name.
- [ ] Each component matches the kind of data it holds.
- [ ] At least one property is set through the panel and one through code, outside the gray block.
- [ ] An empty required field is rejected with a message in the label.
- [ ] Valid input shows a summary matching what was typed.

## D. Assignment and Deliverables

Submit the following according to the format requested by the instructor:

- Screenshots of the guided examples: `BankMiniFrame` and `CustomerPracticeForm` (valid input and empty input).
- Your case study project (zip), with a screenshot of every screen.
- The completed Case Study Card and all checklists ticked.
- **Short explanation** (2 to 3 sentences per question):
  1. Why did you choose that component for each piece of data on your screen?
  2. Name three properties you set. For each, why through the panel or through code?
  3. Which inputs are required, and what happens when they are left empty?

The result of this jobsheet can be used directly as your screens in the group assignment, the Swing prototype for the PBL product.

**Extra challenge (not graded):** add a **Type** column to the `BankMiniFrame` table that shows `"Savings"` or `"Checking"` using `instanceof`.

## E. Grading Criteria

| Component | Weight | Full Marks (100%) | Minimum Criteria |
|---|---:|---|---|
| Bank Mini guided example | 25% | Both windows run as in the checkpoints | One window runs as in its checkpoint |
| Your own case study screens | 60% | All checklists of Steps 2 and 3 are met | The screen runs, some checklist items are met |
| Short explanation | 15% | All three answers are accurate and about your own screens | Answers exist even if incomplete |
