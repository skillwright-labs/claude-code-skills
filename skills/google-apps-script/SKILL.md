---
name: google-apps-script
description: Automate Google Workspace with Apps Script, covering Sheets, Docs, Gmail, Drive, Calendar and Forms scripts, custom functions and menus, triggers (simple, installable, time-driven), calling external APIs with UrlFetchApp, web apps, quotas and execution limits, batching for speed, clasp for local development, and debugging authorization errors. Use when someone wants to automate Google Sheets or Gmail, write a custom spreadsheet function, send emails from a sheet, or fix an Apps Script error.
---

# Google Apps Script

## 1. Context

Which app the script is bound to (Extensions → Apps Script from a Sheet/Doc/Form) or standalone, personal vs. Workspace account (quotas and admin policies differ), what should trigger it, and data layout (sheet names, header row, columns). Back up the sheet before the first run of anything that writes or sends.

## 2. Patterns that are fast and safe

```javascript
const DRY_RUN = true; // set to false after checking the log

function sendReminders() {
  const sheet = SpreadsheetApp.getActive().getSheetByName('Invoices');
  const [header, ...data] = sheet.getDataRange().getValues();     // one read
  const required = ['Due', 'Reminder sent', 'Status', 'Email', 'Invoice #', 'Name'];
  const missing = required.filter(h => !header.includes(h));
  if (missing.length) throw new Error('Missing columns: ' + missing.join(', '));
  const col = name => header.indexOf(name);
  const sentCol = col('Reminder sent');
  const today = new Date(); today.setHours(0, 0, 0, 0);           // due today is not overdue
  const sentValues = data.map(row => [row[sentCol]]);
  try {
    data.forEach((row, i) => {
      const due = row[col('Due')];
      if (!(due instanceof Date) || due >= today || row[sentCol] || row[col('Status')] === 'Paid') return;
      if (MailApp.getRemainingDailyQuota() < 1) throw new Error('Daily email quota reached');
      const subject = `Invoice ${row[col('Invoice #')]} is overdue`;
      if (DRY_RUN) { console.log('Would email', row[col('Email')], subject); return; }
      MailApp.sendEmail(row[col('Email')], subject,
        `Hi ${row[col('Name')]},\n\nA friendly reminder that invoice ${row[col('Invoice #')]} was due on ${due.toDateString()}.`);
      sentValues[i][0] = new Date();
    });
  } finally {
    // write back only the timestamp column, even if a send failed partway (formulas elsewhere stay intact)
    sheet.getRange(2, sentCol + 1, sentValues.length, 1).setValues(sentValues);
  }
}
```
- **Batch**: read with `getValues()` once, process in JavaScript, write back with one `setValues()`, and only to the columns you changed (writing the whole range replaces formulas with values). Calling `getValue`/`setValue` per cell in a loop is the main cause of slow scripts and timeouts.
- Look up columns by header name so inserting a column doesn't break the script.
- Mark rows as processed (timestamp column) so reruns don't duplicate emails.
- Test on a copy with your own email address first; keep `DRY_RUN` true until the log looks right.

## 3. Custom functions, menus, triggers

- **Custom function**: `function TAX(amount) { return amount * 0.08; }` then `=TAX(A2)` in a cell. Custom functions can't access services that need authorization (no sending email) and must be fast; accept ranges as 2D arrays.
- **Menu**: `onOpen()` with `SpreadsheetApp.getUi().createMenu('Tools').addItem('Send reminders', 'sendReminders').addToUi();`.
- **Simple triggers** (`onOpen`, `onEdit(e)`) run without authorization prompts but can't call services requiring authorization. **Installable triggers** (Triggers panel or `ScriptApp.newTrigger`) run as the user who created them and can send email; time-driven triggers for schedules (exact minute not guaranteed), e.g. `ScriptApp.newTrigger('sendReminders').timeBased().onWeekDay(ScriptApp.WeekDay.MONDAY).atHour(9).create()` (run once).

## 4. External APIs and web apps

`UrlFetchApp.fetch(url, { method: 'post', contentType: 'application/json', payload: JSON.stringify(body), headers: { Authorization: 'Bearer ' + token }, muteHttpExceptions: true })`; check `getResponseCode()`. Store secrets in `PropertiesService.getScriptProperties()`, not in code. Web apps: `doGet(e)`/`doPost(e)`, deployed via Deploy → New deployment; choose "Execute as" and access carefully.

## 5. Limits

Scripts have execution time limits (about 6 minutes per execution; 30 seconds for custom functions and simple triggers) and daily quotas (emails: roughly 100 recipients/day on consumer accounts and 1,500 on Workspace; URL fetches; trigger runtime) that differ for consumer and Workspace accounts; check the current quotas page. For long jobs, process in chunks and save progress in properties or a sheet, with a time-driven trigger to continue. Use `LockService` when triggers might overlap.

## 6. Debugging

Executions panel for logs and errors, `console.log`, the debugger with breakpoints. "Authorization required"/"You do not have permission": run once from the editor to grant scopes, or check that a simple trigger isn't calling an authorized service. Workspace admins can block scripts or external sharing. "Exceeded maximum execution time": batch and chunk.

## 7. Local development

`clasp` (`npm i -g @google/clasp`, `clasp login`, `clasp clone <scriptId>`, `clasp push`) to use git and a local editor; the Apps Script API must be enabled in the user's settings.

## Output

The complete script with setup steps (where to paste, which function to run first, which trigger to add), the permissions it will request and why, and how to test it safely.
