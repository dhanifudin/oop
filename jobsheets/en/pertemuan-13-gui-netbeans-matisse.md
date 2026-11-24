# Practicum Jobsheet: Meeting 13
## GUI with NetBeans Matisse (Part 1)

| | |
|---|---|
| **Course** | Practicum: Object-Oriented Programming (RTI253008) |
| **Meeting** | 13 (Week 13) |
| **Duration** | 1 &times; 4 &times; 50' practicum session; 1 &times; 1 &times; 50' independent assignment/report |

## A. Practicum Outcomes

After completing this jobsheet, students will be able to:

1. Organize the existing Bank Mini classes into the subpackages `model`, `repository`, and `ui` inside a Maven project.
2. Add Swing components (`JScrollPane`, `JTable`, `JButton`) from the NetBeans Matisse Palette and set their properties through the Properties panel.
3. Read the line of code NetBeans writes for a property, then write the same change in code outside the Generated Code block.
4. Connect GUI components to business classes (`Bank`, `AccountRepository`) already built since previous meetings, with no line of their logic changed.

## B. Preparation and Prerequisites

- **Tools**: JDK 17 or newer, NetBeans (the main editor, already including built-in Maven and GUI Builder/Matisse support).
- **Project**: starting this meeting, Bank Mini switches from a plain `javac`/`java` project to a **Maven** project. Create a new project: **File > New Project > Java with Maven > Java Application**, name it `bank-mini`, Group Id `id.ac.polinema`.
- **Quick verification** before starting:
  ```bash
  java -version
  mvn -version
  ```
  If both display a version number with no errors, the process may proceed.

> **Without NetBeans?** Step 1 (package reorganization) can still be followed using a plain text editor and command-line Maven:
> ```bash
> mvn -q compile exec:java
> ```
> Step 2 (GUI design with Matisse) requires NetBeans, since the GUI Builder is a built-in NetBeans feature with no command-line equivalent. Students without NetBeans may use the finished `BankMiniFrame.java` file from the checkpoint directly (complete, with no `.form`) and compile it with `mvn -q compile exec:java`; the checkpoint and resulting GUI display remain exactly the same.

## C. Work Steps

### Step 1: Package Reorganization model/repository/ui

**Purpose of this step:** group the Bank Mini classes by their role so the project stays organized once GUI classes start to be added.

> **Concept Brief: Packages (`package`).** A package groups classes by their role, like a folder groups files, and the package name follows the folder structure: a class in `id.ac.polinema.model` lives in the folder `id/ac/polinema/model`. Moving a class to another package requires two things. First, the `package` line in that file must be updated. Second, any class from a different package that uses it must be given an `import`. If either is missed, the compiler reports the error `package ... does not exist` or `cannot find symbol`.

So far, every Bank Mini class has sat directly in package `id.ac.polinema`. As the project grows with the addition of a GUI interface, these classes are grouped by their role: `id.ac.polinema.model` for data classes and core business rules (`Account` and its subclasses, `Customer`, `Transaction`, exceptions, interfaces), `id.ac.polinema.repository` for data storage classes (`AccountRepository`, `InMemoryAccountRepository`), while `Bank` and `Main` stay in the parent package `id.ac.polinema` as the connector between layers. Package `id.ac.polinema.ui` is prepared for the GUI interface classes to be built in Step 2.

Move each file into its new package (right-click `src/main/java` > **New > Java Package**, then move files by drag-and-drop in the Projects window), update the `package` declaration on each file's first line, and add `import` for classes that now come from a different package:

![Bank.java with cross-package imports for model and repository](../assets/code/pertemuan-13/p13-01-bank.png){width=68%}

![Account.java with package model](../assets/code/pertemuan-13/p13-01-account.png){width=55%}

`Bank` also gets a new method, `getAllAccounts()`, returning every account without printing it, since the GUI in Step 2 needs the raw data, not text printed to the console:

![Bank.java with method getAllAccounts](../assets/code/pertemuan-13/p13-01-bank-getall.png){width=60%}

> ✅ **Checkpoint:** after every file is moved and its `import` fixed, run **Run Project** (F6). The output remains identical to before, from the SOLID Principle and Collections topic (the `Withdrawal failed`, `Withdrawal succeeded`, `interest applied`, `monthly fee`, and A003 transaction history lines).

> ⚠️ **If it fails:** if the error `package id.ac.polinema does not exist` or `cannot find symbol` appears, check whether every moved file has had its `package` declaration updated to match its new location, and whether classes used across packages have been `import`ed.

### Step 2: BankMiniFrame, an Account List with Matisse

**Purpose of this step:** build Bank Mini's first window with Matisse while practicing the same recipe for every component: add it from the Palette, set a property in the Properties panel, read the line NetBeans writes, then write the same change in code.

> **Concept Brief: The GUI Builder (Matisse) and the Properties Panel.** Writing components and their layout in code is tedious for large forms. NetBeans provides a GUI Builder (Matisse): components are added with a click from the **Palette**, their values are set in the **Properties** panel, and NetBeans writes the Java code in the gray **Generated Code** block inside `initComponents()`. Every row you change in the panel becomes one setter call, for example the `text` property becomes `setText(...)`. That block is rewritten every time the design changes, so your own code is always written outside it.

> **Concept Brief: Planning a Display Before Building It.** Before dragging components, sketch it roughly: which components are needed and where they sit. For `BankMiniFrame` at this step, the sketch is as simple as:
> ```
> [ Table: Account Number | Owner | Balance ]
>                                  [ Refresh ]
> ```
> The sketch only needs to answer two things: which component (a table for a data list, a button for an action) and where it sits (the button below the table).

**2.1 The form and the table**

1. Right-click package `id.ac.polinema.ui` > **New > Other... > Swing GUI Forms > JFrame Form**. Name the class `BankMiniFrame`.
2. NetBeans opens `BankMiniFrame` in **Design** mode. From the **Palette** panel, group **Swing Containers**, drag a **Scroll Pane** component onto the form.
3. From group **Swing Controls**, drag a **Table** component INTO the Scroll Pane just added.
4. Right-click the table > **Table Contents...**. Delete the default columns, then add three columns of type `Object`: `Account Number`, `Owner`, `Balance`. Leave the data rows empty (0 rows), since the table will be filled by code.
5. Right-click the Scroll Pane and the table in turn, select **Change Variable Name...**, and name them `accountScrollPane` and `accountTable`.

Properties set in this step:

| Component | Property | Value |
|---|---|---|
| accountTable | model | three columns, zero rows |
| accountTable | variable name | `accountTable` |
| accountScrollPane | variable name | `accountScrollPane` |

**See the code:** open the **Source** tab and find `initComponents()`. The columns you set through Table Contents are now a single line `accountTable.setModel(new DefaultTableModel(...))` in the gray block. Read it only, do not edit it.

> ✅ **Checkpoint (design):** the **Design** tab shows an empty table with three columns.

**2.2 The Refresh button and its properties**

1. From group **Swing Controls**, drag a **Button** component below the Scroll Pane.
2. In that button's **Properties** panel, change the **text** property to `Refresh`.
3. Right-click the button, select **Change Variable Name...**, and name it `refreshButton`.

| Component | Property | Value |
|---|---|---|
| refreshButton | text | `Refresh` |
| refreshButton | variable name | `refreshButton` |

**See the code:** in the Generated Code block there is the line `refreshButton.setText("Refresh");`. The Properties panel and this line of code are two roads to the same result.

**Write it yourself (experiment):** in the `BankMiniFrame` constructor, AFTER the call to `initComponents()`, add the following two lines. They set properties that were not changed through the panel:

```
refreshButton.setToolTipText("Reload the account list");
refreshButton.setMnemonic('R');
```

These two lines are only an experiment and are not part of the checkpoint; keep or delete them. At the Checkpoint below, rest the cursor on the button and press Alt+R to see the effect.

> ✅ **Checkpoint (design):** the **Design** tab shows the **Refresh** button below the table.

**2.3 The handler method and the data**

Double-click the **Refresh** button in the Design view. NetBeans opens the **Source** tab and creates an empty method `refreshButtonActionPerformed`.

Fill in the method NetBeans created, plus a few supporting methods and fields, all in the **Source** tab (outside the gray code block guarded by NetBeans):

![BankMiniFrame.java, field bank and constructor](../assets/code/pertemuan-13/p13-02-bankminiframe-constructor.png){width=60%}

![BankMiniFrame.java, methods seedSampleAccounts and loadAccounts](../assets/code/pertemuan-13/p13-02-bankminiframe-seedload.png){width=68%}

![BankMiniFrame.java, refreshButtonActionPerformed](../assets/code/pertemuan-13/p13-02-bankminiframe-handler.png){width=60%}

**Why does it work this way?** A `JTable` only displays data from its model (`DefaultTableModel`). That is why `loadAccounts()` empties the model, then adds one row for each account; the table redraws itself from that model.

Update `Main.java` so it runs `BankMiniFrame`, no longer printing to the console:

![Main.java running BankMiniFrame](../assets/code/pertemuan-13/p13-02-main.png){width=68%}

**Expected output:**

```
The BankMiniFrame window appears with two rows:
A001 | Nadia | 500000.0
A002 | Sari  | 200000.0
```

![BankMiniFrame display after running, showing two sample accounts](../assets/screenshots/pertemuan-13/p13-account-list.png){width=60%}

> ✅ **Checkpoint:** run **Run Project** (F6). The `BankMiniFrame` window appears, displaying a table containing two sample accounts (A001 - Nadia - 500000.0, A002 - Sari - 200000.0). Pressing the **Refresh** button changes nothing for now (there is no way yet to add a new account through the GUI), but shows no error.

> ⚠️ **If it fails:** if the table appears empty, check whether `loadAccounts()` is genuinely called in the constructor AFTER `seedSampleAccounts()`, and whether `accountTable.getModel()` is cast to `DefaultTableModel` (not the plain `TableModel`, which has no `addRow`/`setRowCount` method). If a line you added inside `initComponents()` disappears after changing the design, move that line to the constructor.

## D. Assignment and Deliverables

Submit the following according to the format requested by the instructor:

- Screenshot of the `BankMiniFrame` window after running Step 2.
- **Independent assignment:**
  1. Add a new column to the table, **Type**, displaying `"Savings"` or `"Checking"` according to the account kind (use `instanceof` as learned in the Polymorphism and Exception Handling topic).
  2. Property practice: (a) set the `toolTipText` property of `refreshButton` through the Properties panel, then find the line NetBeans wrote in the Generated Code block; (b) through code in the constructor, change the table row height to 28 pixels with `accountTable.setRowHeight(28);`. Explain why the line in (b) is not written inside `initComponents()`.
  3. Answer briefly (2 to 3 sentences for each question):
     - (a) why does `Bank.getAllAccounts()` return a `Collection<Account>`, rather than printing it directly like `printAllAccounts()`?
     - (b) What would happen to `BankMiniFrame`'s code if `InMemoryAccountRepository` were someday replaced with a different implementation (e.g. connected to a database)? Relate your answer to the Dependency Inversion Principle learned in the SOLID Principle and Collections topic.

## E. Grading Criteria

| Component | Weight | Full Criteria (100%) | Minimum Criteria |
|---|---:|---|---|
| Work steps completed | 40% | All steps carried out and functioning | Most steps completed, final result runs |
| Checkpoints verified | 35% | All checkpoints reached and demonstrated (screenshot) | Some checkpoints demonstrated |
| Independent assignment | 25% | Type column correct and conceptual answers accurate | Some of the assignment completed even though answers are incomplete |
