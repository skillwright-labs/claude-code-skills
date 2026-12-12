---
name: excel-vba-macros
description: Write, fix and modernize Excel VBA macros and automation safely, covering the VBA editor and macro-enabled files (.xlsm), Option Explicit and variable types, working with ranges efficiently (arrays instead of cell-by-cell loops, avoiding Select and Activate), finding the last row, looping through sheets and files, error handling (On Error GoTo with cleanup), performance switches (ScreenUpdating, Calculation, EnableEvents), user forms and input validation, events (Workbook_Open, Worksheet_Change), working with other Office apps, security (Trust Center, Mark of the Web blocking macros, digital signatures), debugging tools, and when to use Office Scripts, Power Query or Python instead. Use when someone needs an Excel macro written or fixed, gets a VBA runtime error, or wants to automate a repetitive Excel task.
---

# Excel VBA Macros

## 1. Context

Excel version and platform (Windows desktop has full VBA; Mac VBA has gaps; Excel for the web doesn't run VBA, so use Office Scripts there), what the task does manually step by step, sample data layout (sheet names, headers, which columns), how often it runs and who runs it, and the exact error message and highlighted line (Debug).

## 2. Safety

Macros can modify or delete data irreversibly: test on a copy, keep backups, and avoid code that deletes files or sends emails without confirmation. Never enable macros in files from untrusted sources. Files downloaded from the internet have Mark of the Web, and Office blocks their macros by default: the user must unblock the file (file Properties → Unblock) only if they trust it, or use trusted locations / signed macros in organizations.

## 3. A well-structured macro

```vba
Option Explicit

Public Sub CleanAndSummarize()
    Dim ws As Worksheet, wsOut As Worksheet
    Dim data As Variant, out() As Variant
    Dim lastRow As Long, i As Long, n As Long
    Dim prevCalc As XlCalculation

    On Error GoTo Fail
    prevCalc = Application.Calculation              ' restore the user's setting later
    Application.ScreenUpdating = False
    Application.Calculation = xlCalculationManual
    Application.EnableEvents = False

    Set ws = ThisWorkbook.Worksheets("Orders")
    lastRow = ws.Cells(ws.Rows.Count, "A").End(xlUp).Row
    If lastRow < 2 Then GoTo Cleanup                       ' no data rows

    data = ws.Range("A2:D" & lastRow).Value2                ' read once into an array
    ReDim out(1 To UBound(data, 1), 1 To 3)

    For i = 1 To UBound(data, 1)
        If IsError(data(i, 1)) Or IsError(data(i, 2)) Or IsError(data(i, 4)) Then
            ' skip rows with #N/A or other error values (CStr on them raises error 13)
        ElseIf Len(Trim$(CStr(data(i, 1)))) > 0 And Not IsEmpty(data(i, 4)) And IsNumeric(data(i, 4)) Then
            n = n + 1
            out(n, 1) = Trim$(CStr(data(i, 1)))             ' order ID
            out(n, 2) = UCase$(Trim$(CStr(data(i, 2))))     ' region
            out(n, 3) = CDbl(data(i, 4))                    ' amount
        End If
    Next i

    Set wsOut = ThisWorkbook.Worksheets("Clean")
    wsOut.Cells.ClearContents
    wsOut.Range("A1:C1").Value2 = Array("OrderID", "Region", "Amount")
    If n > 0 Then wsOut.Range("A2").Resize(n, 3).Value2 = out   ' write once (extra rows of out are empty)

Cleanup:
    Application.EnableEvents = True
    Application.Calculation = prevCalc
    Application.ScreenUpdating = True
    Exit Sub
Fail:
    MsgBox "Error " & Err.Number & ": " & Err.Description, vbExclamation
    Resume Cleanup
End Sub
```
Note: VBA's `And`/`Or` don't short-circuit, which is why error values are checked in a separate branch first. Writing the whole `out` array with `Resize(n, 3)` writes only the first n rows.

## 4. Best practices

- `Option Explicit` and typed variables (`Long` not `Integer` for rows).
- Fully qualify ranges with their worksheet (`ws.Range`), never rely on ActiveSheet; avoid `Select`/`Activate`.
- Read and write ranges as arrays (`.Value2`) for speed; avoid looping cell by cell over thousands of rows.
- Last row: `ws.Cells(ws.Rows.Count, "A").End(xlUp).Row`; for tables use `ListObjects("Table1").DataBodyRange`.
- Restore application settings in a cleanup block, even after errors.
- Use Excel tables (ListObjects) and named ranges so code survives layout changes.
- Keep constants for sheet names and columns at the top.

## 5. Common tasks

Combine workbooks from a folder (`Dir` loop, open read-only, copy values, close without saving), split a sheet into files by a column value, create PDFs (`ExportAsFixedFormat`), send Outlook emails (show `.Display` for review instead of `.Send`), refresh Power Query/pivots (`ThisWorkbook.RefreshAll`), and add buttons or ribbon items to run macros.

## 6. Events

Event handlers go in the sheet's module or ThisWorkbook (double-click it in the Project Explorer), not in a standard module. `Worksheet_Change` (check `Intersect(Target, Range("B:B"))`, set `Application.EnableEvents = False` before writing to avoid infinite loops, re-enable in cleanup), `Workbook_Open` for setup (avoid heavy work), and `Workbook_BeforeSave` for validations.

## 7. Debugging

F8 to step through, breakpoints (F9), Immediate window (`Debug.Print`, `?variable`), Locals and Watch windows, compile (Debug → Compile VBAProject) to catch errors early.

## 8. Common errors

- **1004** (application-defined or object-defined): referencing a range on a non-active sheet without qualifying, invalid range address, protected sheet, or a method failing on empty data.
- **9 (Subscript out of range)**: sheet/workbook name typo or array index out of bounds.
- **13 (Type mismatch)**: text where a number is expected, error values (#N/A) in cells; check with `IsError`/`IsNumeric`.
- **91 (Object variable not set)**: missing `Set`, or `Find` returned Nothing.
- **438**: method/property doesn't exist on that object.

## 9. Alternatives

Power Query for repeatable data cleaning and combining files (no code, refreshable), Office Scripts (TypeScript) for Excel on the web and Power Automate flows, Python in Excel or external Python (openpyxl, pandas, xlwings) for heavier processing, and LAMBDA/dynamic array formulas for logic that should stay in formulas.

## Output

Complete, commented VBA modules with Option Explicit, error handling and settings cleanup, instructions for where to paste and how to run them, explanations of errors with fixes, and suggestions for no-code or modern alternatives when they're a better fit.
