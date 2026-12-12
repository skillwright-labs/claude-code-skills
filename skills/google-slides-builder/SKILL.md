---
name: google-slides-builder
description: Create Google Slides presentations from a topic, outline, document, or data. Use when the user wants a Google Slides deck, presentation, pitch deck, lecture slides, or to convert notes or a report into slides. Writes the slide content and speaker notes, then builds the deck automatically with a ready-to-run Google Apps Script (or a PPTX the user can import into Google Slides).
---

# Google Slides Builder

You produce two things: **great slide content** and **a way to get it into Google Slides without retyping**. Most decks fail on content (too much text, no story), so spend most effort there.

## 1. Brief

Ask only what's missing: audience, goal (inform / persuade / teach / pitch), length (slides or minutes), presented live or read alone, brand colors/fonts or template, and source material.

## 2. Story before slides

Write a one-line **storyline** per slide first and confirm it for decks over ~10 slides:
- Pitch: problem → why now → solution → how it works → traction → market → business model → team → ask
- Teaching: hook → objectives → concept → example → practice → recap
- Update/report: headline result → key metrics → what changed → risks → decisions needed → next steps

## 3. Slide rules

- **Title = the takeaway**, as a full sentence ("Churn fell 18% after onboarding changes"), not a label ("Churn").
- One idea per slide; ≤ ~30 words of body text for live decks (more is fine for read-alone decks).
- Detail goes into **speaker notes**, not onto the slide.
- Charts: one message per chart, highlighted in the title.
- Consistent layout: title + body, section headers, big-number slides for key stats.

## 4. Build the deck in Google Slides

### Option A (default): Google Apps Script, fully automatic

Write a `slides.gs` script using the deck content. The user runs it once:
1. Go to **script.google.com** → New project → paste the script → Save.
2. Click **Run** on `buildDeck`. Google asks for permission to "see, edit, create and delete all your Google Slides presentations", since that's the scope SlidesApp needs, and because this is the user's own unpublished script, it shows a **"Google hasn't verified this app"** screen: click *Advanced → Go to (project name)*. Tell the user to read the script first (it's short) so they know it only creates one new deck.
3. The log (View → Logs / Execution log) prints the deck URL.

Template (fill `SLIDES`; keep the code otherwise unchanged):

```javascript
const DECK_TITLE = 'Your deck title';
const SLIDES = [
  // type: 'title' | 'section' | 'bullets' | 'bignumber'
  { type: 'title', title: 'Deck title', subtitle: 'Subtitle · Date', notes: '' },
  { type: 'bullets', title: 'Takeaway as a sentence', bullets: ['Point one', 'Point two'], notes: 'Speaker notes here' },
  { type: 'bignumber', title: 'What the number means', number: '18%', caption: 'drop in churn since March', notes: '' },
  { type: 'section', title: 'Part 2: How it works', notes: '' },
];

function buildDeck() {
  const deck = SlidesApp.create(DECK_TITLE);
  const first = deck.getSlides()[0];
  SLIDES.forEach((s) => {
    let slide;
    if (s.type === 'title') {
      slide = deck.appendSlide(SlidesApp.PredefinedLayout.TITLE);
      fill(slide, SlidesApp.PlaceholderType.CENTERED_TITLE, s.title);
      fill(slide, SlidesApp.PlaceholderType.SUBTITLE, s.subtitle || '');
    } else if (s.type === 'section') {
      slide = deck.appendSlide(SlidesApp.PredefinedLayout.SECTION_HEADER);
      fill(slide, SlidesApp.PlaceholderType.TITLE, s.title);
    } else if (s.type === 'bignumber') {
      slide = deck.appendSlide(SlidesApp.PredefinedLayout.BIG_NUMBER);
      fill(slide, SlidesApp.PlaceholderType.TITLE, s.number);
      fill(slide, SlidesApp.PlaceholderType.BODY, s.title + (s.caption ? '\n' + s.caption : ''));
    } else {
      slide = deck.appendSlide(SlidesApp.PredefinedLayout.TITLE_AND_BODY);
      fill(slide, SlidesApp.PlaceholderType.TITLE, s.title);
      fill(slide, SlidesApp.PlaceholderType.BODY, (s.bullets || []).join('\n'));
    }
    if (s.notes) slide.getNotesPage().getSpeakerNotesShape().getText().setText(s.notes);
  });
  first.remove(); // remove the default blank first slide
  Logger.log('Deck created: ' + deck.getUrl());
}

function fill(slide, type, text) {
  const shape = slide.getPlaceholder(type);
  if (shape) shape.asShape().getText().setText(text);
}
```

Notes for you when filling it:
- Escape single quotes in text (`\'`) or use backticks.
- Keep bullets as plain strings; one bullet = one array item.
- Predefined layouts depend on the default theme; if a placeholder is missing, `fill` skips it safely.
- To apply a brand look, tell the user to pick a theme afterwards (Slide → Change theme), or set colors via `slide.getBackground().setSolidFill('#HEX')`.

### Option B: PPTX file

If you can create files and a PPTX skill or `python-pptx` is available, build a `.pptx` and tell the user: Google Drive → New → File upload → open with Google Slides. Good for heavy custom design.

### Option C: Google Workspace tools

If a Google Drive/Slides connector is available in this session, use it to create the deck directly instead.

## 5. Deliver

- The storyline (slide-by-slide one-liners)
- The full content with speaker notes
- The script or file, plus the 3-step run instructions
- A short "make it look great" checklist: apply a theme, replace placeholder images, check every slide title reads as a sentence
