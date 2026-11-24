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

Meeting 13: **GUI with NetBeans Matisse (Part 1)**

Getting to know Swing components and setting their properties, step by step

---

## What You Will Learn

- How a GUI program works: it waits for user actions instead of running sequentially like a console program
- The structure of a window: `JFrame`, the content pane, and the components inside it
- How to use NetBeans Matisse: adding components from the Palette and changing properties in the Properties panel
- How to set component properties through the panel and through code, then read the values back: `JLabel`, `JTextField`, `JTextArea`, `JPasswordField`, `JButton`
- Putting everything together into your first student registration form

<div class="tip-box">
Programming exercises for today's material are available in the Practicum: Object-Oriented Programming jobsheet (RTI253008), Meeting 13.
</div>

---

## Today's Session Map

- **Session 1 (50')**: From the console to a window
- **Session 2 (50')**: Matisse and the Properties panel
- **Session 3 (50')**: Labels, text fields, and buttons
- **Session 4 (50')**: Building the registration form

---

<!-- _class: divider -->

# Part 1
## From the Console to a Window

Session 1 of 4

---

## A Console Program Runs Sequentially, a GUI Program Does Not

A console program is like a queue at a counter: customers are served one by one, in order. A GUI program is like a waiter in a restaurant: the waiter waits, then reacts when a table calls.

<div class="warn-box">
There is no single fixed order that can be written for a GUI program, since the user decides the order of the actions.
</div>

---

## Why Does This Matter?

Nearly every application you use daily, on a desktop, on a phone, even on a web page, is built on the same pattern: the program waits, then reacts when something happens (a button is clicked, the screen is swiped, a notification arrives). This pattern is called event-driven programming.

<div class="term-box">
A programmer who is only used to thinking "sequentially from top to bottom" will be confused about why one GUI method can be called many times, or not at all. Understanding the event pattern early is far cheaper than unlearning sequential thinking later.
</div>

---

## Event, Listener, and Handler

![h:260 One click on a button produces one event that runs one handler method](../assets/illustrations/event-callback-flow.svg)

<div class="term-box">
When the user clicks a button, the button emits an <b>event</b>. A <i>listener</i> attached to the button catches it, then runs the <i>handler</i> method. Only the handler is code you write; when it is called is decided by the user.
</div>

---

## All Swing Components Are Related

<div class="cols wide">
<div>

![JLabel, JPanel, JTextField, JTextArea, JButton, JCheckBox, and JRadioButton are all subclasses of JComponent](../assets/uml/p13-swing-family.png)

</div>
<div>

Swing components inherit from `JComponent` (inheritance, Meeting 6).

<div class="term-box">
That is why <code>setEnabled()</code> and <code>setToolTipText()</code> exist on every component. The property pattern you learn on one component applies to the others.
</div>

</div>
</div>

---

## The Structure of a Window

![h:330 A JFrame contains a content pane, the content pane contains a JPanel, the JPanel contains components](../assets/illustrations/window-containment.svg)

<div class="term-box">
A <code>JFrame</code> does not hold components directly, but through the <i>content pane</i> inside it. Components are grouped in a <code>JPanel</code>, and a panel may contain other panels.
</div>

---

## Code Example: Creating the First Window

```java
JFrame frame = new JFrame("Registration");
frame.setSize(360, 240);
frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
frame.setLocationRelativeTo(null);
frame.setVisible(true);
```

One line, one window property. The window appears on screen when `setVisible(true)` is called.

---

## Frequently Used Window Properties

| Property | Effect | Change | Read |
|---|---|---|---|
| title | title in the title bar | `setTitle("...")` | `getTitle()` |
| size | width and height | `setSize(w, h)` | `getSize()` |
| location | position on screen (`null` = center) | `setLocationRelativeTo(null)` | `getLocation()` |
| defaultCloseOperation | action when the X button is pressed | `setDefaultCloseOperation(...)` | `getDefaultCloseOperation()` |
| resizable | size may be changed | `setResizable(false)` | `isResizable()` |
| visible | shown or hidden | `setVisible(true)` | `isVisible()` |

<div class="tip-box">
The pattern is the same for every component: <code>setXxx(...)</code> changes a property, <code>getXxx()</code> (or <code>isXxx()</code> for true/false values) reads it.
</div>

---

## Common Mistake: The Window Does Not Appear or the Program Does Not Stop

<div class="warn-box">
<b>Wrong:</b> forgetting to call <code>setVisible(true)</code>, or forgetting to set <code>setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE)</code>.
</div>

**Result:** without `setVisible(true)` the program runs but no window appears on screen. Without `EXIT_ON_CLOSE`, the window closes when the X button is pressed, but the program stays alive in the background. Both lines are almost always present.

---

## Exercise

```java
JFrame frame = new JFrame("Hello");
frame.setSize(300, 200);
frame.setLocationRelativeTo(null);
```

What is visible on screen after this program runs? Which lines must be added so that the window appears and the program stops when the window is closed?

---

## Exercise Answer

**No window is visible**, because `setVisible(true)` is never called. Add `frame.setVisible(true);` so that the window appears, and `frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);` so that the program also stops when the window is closed.

---

## Part 1 Summary

- A GUI program does not run sequentially; it waits and reacts through events, listeners, and handlers.
- A window (`JFrame`) holds a content pane, the content pane holds panels and components; all Swing components are related through `JComponent`.
- Properties are changed with `setXxx(...)` and read with `getXxx()` or `isXxx()`.

Next: Part 2 introduces NetBeans Matisse, a tool that adds components and changes their properties without typing code.

---

<!-- _class: divider -->

# Part 2
## Matisse and the Properties Panel

Session 2 of 4

---

## Why Does This Matter?

Writing components and their properties in code is still easy for three components, but quickly becomes tedious for thirty. That is why nearly every platform has a visual tool: Android Studio has the Layout Editor, Xcode has Interface Builder, and many web tools have page builders.

<div class="term-box">
NetBeans has <b>Matisse</b>. You arrange the interface visually and NetBeans writes the code behind the scenes. The idea is the same in every tool: separate "what it looks like" (arranged visually) from "how it behaves" (written as code).
</div>

---

## The Matisse Workspace

![h:400 The four Matisse areas: Palette, Inspector, Design area, and Properties](../assets/illustrations/matisse-workspace.svg)

These four areas are used throughout this meeting: the **Palette** (source of components), the **Inspector** (list of components), the **Design area** (where you arrange), and **Properties** (values of the selected component).

---

## Step 1: Adding a Component

1. Right-click the package, choose **New > JFrame Form**, and name it `RegistrationFrame`.
2. Open the **Design** tab.
3. Pick a component in the **Palette**, for example **Button**.
4. Click in the form area to place it.
5. Right-click the component, choose **Change Variable Name...**, and rename `jButton1` to `saveButton`.

<div class="tip-box">
Clear variable names (<code>saveButton</code>, <code>nameField</code>) make your code readable, and the handler name NetBeans creates becomes clear too: <code>saveButtonActionPerformed</code>.
</div>

---

## Step 2: Changing a Property Through the Panel

1. Click the component in the form or in the Inspector.
2. Find the target property in the **Properties** panel, for example `text`.
3. Type the new value (`Save`), then press Enter.
4. See the result immediately in the **Design** tab.

<div class="tip-box">
The "..." button on the right of some properties (for example <code>font</code>) opens a dedicated editor for that property.
</div>

---

## From the Panel to the Code

![h:350 Three rows in the Properties panel become three setter calls in Generated Code](../assets/illustrations/panel-to-code.svg)

<div class="term-box">
Every row you change in the panel becomes one setter call in the <i>Generated Code</i> block. The panel and the code are two roads to the same result.
</div>

---

## Frequently Used Properties

| Property | Effect | Change |
|---|---|---|
| text | the text on the component | `setText("...")` |
| font | typeface and size | `setFont(...)` |
| foreground | text color | `setForeground(...)` |
| background | background color | `setBackground(...)` |
| opaque | the background is actually painted | `setOpaque(true)` |
| enabled | usable, or grayed out | `setEnabled(false)` |
| visible | shown or hidden | `setVisible(false)` |
| toolTipText | text shown when the cursor rests on the component | `setToolTipText("...")` |

<div class="warn-box">
<code>background</code> on a <code>JLabel</code> is not visible until <code>opaque</code> is set to <code>true</code>.
</div>

---

## Panel or Code? See When the Value Is Decided

| Value | Through | Example |
|---|---|---|
| Already certain at design time | Properties panel | button text, tooltip, font size |
| Depends on data or user action | code in a handler | the text of a result label, a button turning gray after a click |

<div class="term-box">
Behind the scenes both are the same: <b>one setter call</b>. The only difference is when the value is known, while you design or while the program runs.
</div>

---

## Common Mistake: Editing the Generated Code Block Directly

<div class="warn-box">
<b>Wrong:</b> adding your own line (for example changing a component's color) inside <code>initComponents()</code>, the gray block guarded by NetBeans.
</div>

**Right:** NetBeans REWRITES the entire contents of that block every time the design in the Design tab changes, without any warning. A line you add inside it will disappear. Write extra code outside the block, for example in the constructor after `initComponents()`.

---

## Exercise

A student adds `nameField.setBackground(Color.YELLOW);` inside `initComponents()`, then returns to the Design tab and moves `saveButton` slightly.

What happens to the newly added line? Where should that line be written?

---

## Exercise Answer

**The line disappears.** Changing anything in the Design tab makes NetBeans rewrite the contents of `initComponents()` from scratch. The correct place is the constructor, after the call to `initComponents()`, outside the block guarded by NetBeans.

---

## Part 2 Summary

- Matisse has four areas: Palette, Inspector, Design area, and Properties; components are added with a click and their properties are changed in the panel.
- Every row in the panel becomes one setter in Generated Code; values that are only known while the program runs are written through code.
- The Generated Code block is rewritten, so your own code is written outside that block.

Next: Part 3 uses these tools one component at a time, with the same recipe.

---

<!-- _class: divider -->

# Part 3
## Labels, Text Fields, and Buttons

Session 3 of 4

---

## The Same Recipe for Every Component

1. **Get to know it:** what the component is used for.
2. **Add it:** drag it from the Palette to the form.
3. **Set a property through the panel:** change one value in Properties.
4. **See the code:** read the line NetBeans writes in Generated Code.
5. **Write it yourself:** change and read the same value through code (setter and getter).
6. **Trace it:** follow what appears in the window.

<div class="tip-box">
The same recipe is used for every component today and in Meeting 14.
</div>

---

## JLabel: Text the User Does Not Type

<div class="cols wide">
<div>

![A label in its default state, large bold text, blue text, a yellow background, and a disabled button](../assets/screenshots/pertemuan-13/p13-common-properties.png)

</div>
<div>

A label is like a sign beside a form field: it explains, and the user does not type in it.

<div class="term-box">
Main properties: <code>text</code>, <code>font</code>, <code>foreground</code>, <code>horizontalAlignment</code>, and <code>opaque</code> together with <code>background</code>. The label's content is read with <code>getText()</code>.
</div>

</div>
</div>

---

## JTextField: A Single-Line Input Field

![h:130 A Name label, an input field, and a Save button](../assets/screenshots/pertemuan-13/p13-label-field-button.png)

An input field is like a field on a paper form: the user writes one line. From code, its content is read with `getText()` and changed with `setText(...)`.

---

## JTextField Properties

<div class="cols">
<div>

| Property | Change |
|---|---|
| text | `setText("...")` |
| columns | `setColumns(16)` |
| editable | `setEditable(false)` |
| enabled | `setEnabled(false)` |
| horizontalAlignment | `setHorizontalAlignment(...)` |
| toolTipText | `setToolTipText("...")` |

</div>
<div>

![Text fields: default, with text, not editable, disabled, and right-aligned](../assets/screenshots/pertemuan-13/p13-textfield-states.png)

</div>
</div>

---

## Code Example: Reading and Changing a Text Field

```java
String name = nameField.getText().trim();
nameField.setText("");
nameField.setEditable(false);
nameField.requestFocus();
```

`getText()` reads the content, `setText("")` clears it, `setEditable(false)` locks the input, and `requestFocus()` moves the cursor to that field.

---

## Trace It: Reading a Text Field

```java
String name = nameField.getText().trim();
summaryLabel.setText("Hello, " + name);
```

1. The user types `  Nadia ` (with spaces at the start and end).
2. `getText()` returns `"  Nadia "`.
3. `trim()` removes the spaces at both ends: `"Nadia"`.
4. The label shows **Hello, Nadia**.

---

## JTextArea and JPasswordField

<div class="cols">
<div>

![Multi-line text inside a JScrollPane](../assets/screenshots/pertemuan-13/p13-textarea.png)

`JTextArea` is for multi-line text. Place it inside a `JScrollPane`; set `rows`, `columns`, and `lineWrap`.

</div>
<div>

![A plain text field compared with a password field](../assets/screenshots/pertemuan-13/p13-passwordfield.png)

`JPasswordField` masks what is typed. Read it with `getPassword()` (the result is a `char[]`), not `getText()`.

</div>
</div>

---

## JButton: A Button That Triggers an Event

<div class="cols">
<div>

A button is like a doorbell: it is pressed, then something happens.

| Property | Change |
|---|---|
| text | `setText("...")` |
| enabled | `setEnabled(false)` |
| mnemonic | `setMnemonic('S')` |
| toolTipText | `setToolTipText("...")` |
| font | `setFont(...)` |

</div>
<div>

![Buttons: default, text changed, disabled, with a mnemonic, and bold](../assets/screenshots/pertemuan-13/p13-button-states.png)

</div>
</div>

---

## Trace It: A Button Click Runs the Handler

```java
private void saveButtonActionPerformed(java.awt.event.ActionEvent evt) {
    summaryLabel.setText("Saved");
}
```

1. The user clicks `saveButton`.
2. Swing creates an `ActionEvent`.
3. The listener, which NetBeans attached when you double-clicked the button, calls `saveButtonActionPerformed`.
4. The method body runs: the label shows **Saved**. Click again, and the handler runs again.

---

## Common Mistake: Assuming Spaces Mean Empty

<div class="warn-box">
<b>Wrong:</b> checking input with <code>nameField.getText().isEmpty()</code>, then assuming a field containing only spaces has been filled in.
</div>

**Right:** `"   "` is not an empty string, so `isEmpty()` is `false`. Remove the spaces first: `nameField.getText().trim().isEmpty()`.

---

## Exercise

```java
nameField.setEditable(false);
nameField.setText("A001");
```

Can the user type in that field? Can code still change its content with `setText(...)`? How does this differ from `setEnabled(false)`?

---

## Exercise Answer

The user **cannot** type, but code **can still** change the content through `setText(...)`. The field looks normal and its text can still be selected and copied. With `setEnabled(false)`, the field looks gray and cannot be used at all.

---

## Part 3 Summary

- The recipe for every component: get to know it, add it, set it through the panel, see the code, write it yourself, trace it.
- `JLabel` displays text; `JTextField`, `JTextArea`, and `JPasswordField` accept input and are read through `getText()` or `getPassword()`; `JButton` triggers a handler.
- `editable` locks the input from the user, `enabled` disables the whole component.

Next: Part 4 combines all of these components into one registration form.

---

<!-- _class: divider -->

# Part 4
## Building the Registration Form

Session 4 of 4

---

## Plan the Form on Paper First

```
Student Registration
Name:  [______________]
NIM:   [______________]
        [Save] [Clear]
Registered: ...
```

| Data | Component |
|---|---|
| explanatory text | `JLabel` |
| name and NIM | `JTextField` |
| actions | `JButton` |
| result | `JLabel` |

---

## Step A: Arrange the Components

<div class="cols wide">
<div>

![The registration form: a name field, a NIM field, and Save and Clear buttons](../assets/screenshots/pertemuan-13/p13-registration-v1.png)

</div>
<div>

1. Two `JLabel` and two `JTextField`.
2. Two `JButton`: Save and Clear.
3. One `JLabel` for the result.
4. Name the variables: `nameField`, `nimField`, `saveButton`, `clearButton`, `summaryLabel`.

</div>
</div>

---

## Step B: Set the Properties One by One

| Component | Property | Value |
|---|---|---|
| nameLabel, nimLabel | text | `Name:`, `NIM:` |
| nameField, nimField | columns | `22` |
| saveButton | text | `Save` |
| clearButton | text | `Clear` |
| summaryLabel | text | (one space) |

All of these values are certain at design time, so they are set through the Properties panel.

---

## Code Example: The Save Button

```java
private void saveButtonActionPerformed(java.awt.event.ActionEvent evt) {
    String name = nameField.getText().trim();
    String nim = nimField.getText().trim();
    summaryLabel.setText("Registered: " + name + " (" + nim + ")");
}
```

Double-click **Save** in the Design tab; NetBeans creates the method skeleton, and you fill in the three lines inside.

---

## Trace It: Filling in the Form, Then Clicking Save

<div class="cols wide">
<div>

![The form after Save: the result label shows Registered: Nadia Putri (254107020001)](../assets/screenshots/pertemuan-13/p13-registration-v1-saved.png)

</div>
<div>

1. The user fills in Name and NIM.
2. Click **Save**.
3. The handler reads both fields through `getText().trim()`.
4. `summaryLabel.setText(...)` displays the result.

</div>
</div>

---

## Code Example: The Clear Button

```java
private void clearButtonActionPerformed(java.awt.event.ActionEvent evt) {
    nameField.setText("");
    nimField.setText("");
    summaryLabel.setText(" ");
    nameField.requestFocus();
}
```

Both fields and the result label are cleared, then the cursor returns to the Name field so the user can type again right away.

---

## Properties Through Code: The Constructor

```java
public RegistrationFrame() {
    initComponents();
    setLocationRelativeTo(null);
    nameField.setToolTipText("Full name");
    saveButton.setMnemonic('S');
}
```

<div class="warn-box">
<code>initComponents()</code> must come first: before it, <code>nameField</code> and <code>saveButton</code> have not been created (<code>null</code>), so the lines below it throw a <code>NullPointerException</code>.
</div>

---

## EventQueue.invokeLater(): The GUI on the Right Thread

```java
public static void main(String[] args) {
    java.awt.EventQueue.invokeLater(() -> new RegistrationFrame().setVisible(true));
}
```

<div class="term-box">
Swing components must be created and changed from one special thread, the <i>Event Dispatch Thread</i>, where all events are processed one at a time. <code>invokeLater(...)</code> schedules the creation of the window on that thread. NetBeans writes this pattern in <code>main()</code> automatically.
</div>

---

## Exercise

The user fills in Name with `  Budi ` and NIM with `123`, then clicks **Save**, and afterwards **Clear**.

What does `summaryLabel` contain after Save? What do the two fields contain, and where is the cursor, after Clear?

---

## Exercise Answer

After Save: **Registered: Budi (123)** (the spaces around the name were removed by `trim()`). After Clear: both fields are empty, `summaryLabel` holds one space, and the cursor is in the Name field thanks to `nameField.requestFocus()`.

---

## Part 4 Summary

- Plan the form on paper, then choose a component for each piece of data.
- Values that are certain at design time are set through the panel; values that depend on user actions are written in the handler.
- The constructor calls `initComponents()` first, and `main()` creates the window through `invokeLater(...)`.

---

## Meeting 13 Summary

- A GUI program is event-driven: handlers wait and react to user actions.
- Component properties are changed through the Properties panel or through setters in code; both have the same effect.
- `JLabel`, `JTextField`, `JTextArea`, `JPasswordField`, and `JButton` are used with the same recipe: get to know it, add it, set it, see the code, write it yourself, trace it.

---

<!-- _class: lead -->

# References

Deitel, *Java How to Program*, the GUI Components and Event Handling chapters

Oracle Java Tutorials: ["Creating a GUI With Swing"](https://docs.oracle.com/javase/tutorial/uiswing/TOC.html), ["Using Swing Components"](https://docs.oracle.com/javase/tutorial/uiswing/components/index.html)

Apache NetBeans: ["Java GUI Applications Learning Trail"](https://netbeans.apache.org/tutorial/main/kb/docs/matisse/)

Hands-on practice for this material is available in the Practicum: Object-Oriented Programming (RTI253008) jobsheet, Meeting 13

---

## Group Assignment: A Swing Prototype for the PBL Product

Work with your PBL group, on the same PBL product.

- The prototype shows the product's main screens as a Swing desktop application, with no database and no business logic.
- It is done in two stages: Meeting 13 (basic screens) and Meeting 14 (choices, a table, and validation).
- Final result: one runnable NetBeans project, plus a screenshot of every screen.

<div class="tip-box">
Your PBL product is web-based, but its screens (login, data list, add form, detail) can still be designed with the same Swing components.
</div>

---

## Stage 1 (Meeting 13): Basic Screens

1. The group agrees on 4 to 6 main screens of the product (for example login, list, add form, detail). Every member owns at least one screen.
2. Each member builds their screen as a `JFrame Form` in NetBeans, with clear class and variable names, using `JLabel`, `JTextField`, `JButton` (and `JTextArea` or `JPasswordField` when needed). Properties are set through the Properties panel.
3. At least one property per screen is set through code in the constructor, after `initComponents()`.
4. One button (for example Save) shows its result in a label, as in the registration form.

**Result of Stage 1:** every member's screen runs.
