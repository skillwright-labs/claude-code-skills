---
name: keynote-presentations
description: Create Apple Keynote presentations on Mac, iPad or iCloud, covering story outline, master slides and themes, layout, Magic Move and build animations, presenter notes, rehearsal, export to PowerPoint/PDF/video, and automating Keynote with AppleScript or JavaScript for Automation (JXA). Use when someone is building or polishing a Keynote deck, needs Keynote-specific how-to steps, or wants to generate or batch-edit Keynote slides by script.
---

# Keynote Presentations

## 1. Story before slides

Audience, goal (what they should think or do after), time slot. Outline as one sentence per slide ("headline" that states the point), then group into a beginning (why it matters), middle (3 key points with evidence), end (the ask). Rule of thumb: ~1–2 minutes per content slide.

## 2. Theme and master slides

- Start from a clean built-in theme (Basic White/Black or a simple gradient one) or the organization's template.
- Edit **master slides** (View → Edit Master Slides) for fonts, colours, placeholders and logos, so every slide stays consistent. Don't hand-format individual slides.
- 1–2 fonts, a restrained palette, high contrast. Large type: titles ~40–60 pt, body ≥ 24 pt for rooms.

## 3. Slide design

- One idea per slide; few words (headline + visual). Put details in presenter notes, not on the slide.
- Full-bleed images, simple charts with the key number highlighted, and generous whitespace.
- Use Keynote's alignment guides, Arrange → Align/Distribute, and the Format sidebar's exact positions for consistency.
- Charts: build in Keynote (editable, animatable) or paste from Numbers/Excel; label directly instead of legends where possible.

## 4. Animation (sparingly)

- **Magic Move** transition: duplicate a slide, move/resize objects on the second; Keynote animates between them. Great for zooming into a diagram or evolving a chart. Objects must exist on both slides.
- **Builds** (Animate sidebar → Build In/Out/Action) to reveal points one at a time when you talk through them; set order in Build Order.
- Keep durations short; avoid novelty effects in professional settings.

## 5. Present

- Presenter notes (View → Show Presenter Notes), Play → Rehearse Slideshow with the timer.
- Presenter display shows current/next slide, notes and timer; use an iPhone/iPad as a remote via the Keynote app.
- Keynote doesn't embed fonts in .key files: if a font is missing on another Mac, Keynote substitutes one and warns. PDF export embeds fonts. When sharing the .key file, use system fonts or send a PDF. Check that videos play from within the deck.

## 6. Export and share

File → Export To → PowerPoint (check fonts, Magic Move becomes a simpler transition, some builds change), PDF (with or without notes/builds), Movie, Animated GIF, or Images. Collaborate via iCloud sharing; Keynote for iCloud works in a browser on non-Apple devices.

## 7. Automation (Mac)

Automation needs a Mac (no Mac? produce a .pptx, e.g. with python-pptx, and open it in Keynote or Keynote for iCloud). Keynote has an AppleScript dictionary (Script Editor → File → Open Dictionary → Keynote). Example in JXA (run with `osascript -l JavaScript script.js`):

```javascript
const Keynote = Application("Keynote");
Keynote.activate();
const doc = Keynote.Document({ documentTheme: Keynote.themes["Basic White"] });
Keynote.documents.push(doc);
const slides = [["Q3 Results", "Revenue up 18%"], ["Next Steps", "Hire 2 engineers"]];
slides.forEach(([title, body]) => {
  const s = Keynote.Slide({ baseSlide: doc.masterSlides["Title & Bullets"] });
  doc.slides.push(s);
  s.defaultTitleItem.objectText = title;
  s.defaultBodyItem.objectText = body;
});
```
Master slide names vary by theme and language. List them first (`doc.masterSlides.name()`) and adjust. The first default slide may need deleting. Test on a copy before batch-editing important decks. The first `osascript` run triggers a macOS Automation permission prompt. Export by script with `doc.export({ to: Path("/Users/me/Desktop/out.pdf"), as: "PDF" })`.

## Output

Deliver the outline with headlines and presenter notes, then slide-by-slide design (master to use, visual, any build), and step-by-step Keynote instructions or a script where useful.
