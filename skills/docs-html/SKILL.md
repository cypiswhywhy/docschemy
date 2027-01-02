---
name: docs-html
argument-hint: "[topic, plus any pointers: audience, length, what to stress or skip]"
description: Make a visual HTML page about one topic of a project, to project in a meeting or send as a link - a briefing for stakeholders, a training for users, or an explainer that walks developers through how something works. One self-contained scrolling file in docs/html/, built from a template and traceable to the docs and code it came from. Text after the command sets the topic and focus, as in "/docs-html content lifecycle". Use for "present this to stakeholders", "training material", "explain this to users", "visual explainer", "walk a new developer through this", "make an HTML version", or to refresh such a page after its docs changed. For ordinary docs pages use docs-init, docs-update or docs-edit.
---

# docs-html

Turns docs into one HTML page for a specific audience. The docs and the code stay the source of every fact; this page selects, simplifies and shows.

**Read [../docs-init/convention.md](../docs-init/convention.md) first**, for *Truth*, *Names* and *The coverage map*. A `## Docs preferences` bullet about HTML pages (brand colours, logo, language) overrides the template.

## 1. Take the brief from the request

Whatever follows `/docs-html` is the **brief**. Read every pointer in it, and follow each one:

| Pointer | Example | What it sets |
| --- | --- | --- |
| Topic | `content lifecycle` | The boundary of the page |
| Audience, purpose | `for the board`, `training` | The kind of page, and its words |
| Length, language | `10 minutes`, `in Polish` | About one screen a minute; the text and the `lang` attribute |
| Emphasis, exclusions | `focus on failures`, `skip the archive import` | Which screens grow, which are left out |
| Files, pages, links | `start from orders.py` | Where to look first |

**The topic is a boundary.** `/docs-html content lifecycle` gives a page about how content moves through *this* project from arrival to end, and nothing else: no project overview, no installation, no neighbouring features. A neighbour the topic touches gets one label in a picture or half a sentence.

**Find what the topic means here.** The user's words are often not the project's words, and a literal search can hit something unrelated. Look in the coverage map, then in the code for the thing itself: for a lifecycle, the entity, its status fields, and the functions that create, change, publish and delete it. A topic often crosses several docs pages; take only its slice of each.

**Fill the gaps yourself.** For what the brief leaves open, choose, and say what you chose:

- The kind follows what the reader does afterwards: decide → **briefing**; carry out a task → **training**; understand or change how it works → **explainer**. A bare topic is a training if users carry it out themselves, otherwise an explainer.
- The audience of a bare topic is someone new to that part of the project.
- The one sentence they should remember is yours to write.

Then state the scope in two lines and carry on: *Covers: an article from draft to archive. Leaves out: search, the editor's screens.*

Stop and ask only when the topic has two meanings here that would make different pages, or when nothing in the project matches it; then offer the closest subjects. With no brief at all, list the subjects from the coverage map and ask which one, and for whom.

## 2. Collect the facts

Read the topic's slice of the docs, and check every statement you take from it against the code: a page people present gets believed. If the docs are wrong, use what the code does and tell the user. If a fact is missing from the docs, add it there first (`/docs-edit`), so the HTML never holds the only copy. An explainer goes deeper than the docs should: there, the code is the source, so trace the path through it yourself and list the files you show. Numbers about results, savings or users come from the docs or the user, never from you.

## 3. Outline it: one screen, one message

Write the headlines first. Read alone, top to bottom, they tell the whole story. Each is a sentence that says something: "Imports finish in one night", not "Performance".

The page title is the exception. It names the topic in the plainest words, so anyone can tell what the page is about before reading it: "How a profile is made", not "The AI picks the quotes. It never writes them." The sentence to remember goes on the screen that explains it.

| Briefing, 5 to 8 screens | Training, 6 to 12 screens | Explainer, 6 to 12 screens |
| --- | --- | --- |
| The topic as the title, and the one sentence to remember under it | The task as the title, and what you will be able to do | The topic as the title, and what the thing is: "How an order is processed" |
| The problem, as the audience feels it | The whole thing in one picture | The parts and what passes between them, in one picture |
| How it works, in one picture | One screen per step: the action, and what you should see | One real example followed through, a screen per stage: the code, and what it did to the data |
| What changes: before and after | Try it: a task, with the answer folded away | The part people get wrong, and why it is that way (link the ADR) |
| Limits, risks, what isn't done yet | When it goes wrong: what you see, what to do | What breaks if you change it |
| The decision or help you need | A recap worth printing | Where to start: the file to open, the test to run |

**Give it a shape the reader can see.** Sort the screens into two or three groups, such as *Overview*, *How it works*, *Using it*. They become the contents list on the left. If the topic is a process, number its steps and use the same names and numbers in the contents, in the overview picture and above each step's screen: one step, one screen, in the order they happen.

**Explain where things come from.** For everything a screen shows (a list, a number, a choice), the page says who or what made it, from what input and by which rule. "One question becomes nine searches" leaves the reader asking how; show the request that produces them. After the outline, ask "how?" and "why?" of every headline, and answer on the screen or in its `<details>`.

The rows are a menu: the brief decides which ones the page needs. Let the topic choose the main picture: a lifecycle shows its states and what moves content between them, a process its steps, a structure its parts.

Then hold each headline against the brief. One that would fit a page on another topic goes, and every pointer in the brief shows up somewhere. Post the headlines and build on without waiting.

## 4. Build it

Copy [template.html](template.html) to `docs/html/<topic>-<briefing|training|explainer>.html`. If a page on that topic and of that kind exists, update it instead. Its comments explain each kind of screen; repeat, reorder and delete screens freely.

- **Picture first.** Every screen has a visual, a step list or a comparison. Draw with inline SVG or plain HTML; Mermaid needs a script, so redraw its diagrams. Draw only relationships the docs or the code show.
- **At most 40 words visible per screen**, step lists and code aside. Depth goes in a `<details>` block, which serves the person reading alone.
- **Plain words.** Write for someone who is new to the project and reads English as a second language. Say literally who does what: "The code takes the best result of every search first", not "The searches take turns, so none fills the list alone". No metaphors, no wordplay, no headline that needs its picture to make sense. One thing keeps one name on the whole page. This holds in any language.
- **The audience's words.** A briefing has no class names, file paths or flags. A training has only what people will type. An explainer uses the code's own names.
- **One self-contained file**: styles, scripts and images inside it, images as `data:` URIs, nothing loaded from the network. It has to work from an email attachment, offline.
- **Real code** in an explainer: copied from the repo with its path, at most 12 lines a screen, the lines that matter marked. Show cuts with `…`.
- **Real screenshots** of the product, or none. A drawn mock-up is labelled as one.
- **Safe to forward**: no credentials, internal hosts, personal data or customer names. An explainer shows source code, so tell the user that before they share it outside the team.
- **Its own look.** Set the colour variables from the product's interface or brand. Text keeps a contrast of at least 4.5:1.
- **Calm and small.** Keep the template's type sizes, column width and spacing: body text stays at 17 to 20 px on any monitor. Styles you add for a visual use `em` or `rem`, never `vw`, and text no larger than the body. If a screen feels empty, put the words beside the visual (`split`); don't enlarge it.
- **Colour means something.** Large areas use the soft tints and thin lines. Full-strength colour is for small marks: a dot, a number, one line of code. Give each colour one meaning for the whole page, such as yellow for the model and blue for the code.
- Fill the `docs-sources` meta tag with the root-relative paths of the docs pages and code files you used, separated by spaces. It is how a later change finds this page.

## 5. Look at it

Open it in a browser, or take screenshots with headless Chrome, at 1920×1080, 1280×720 and 390 wide. 1280×720 is also what a projector shows with the browser zoomed to 150%. On every screen: nothing looks oversized, cut off or overlapping, the left edges line up, no single word or box is stranded on its own line, and the message is clear in five seconds. Check that the arrow keys move between screens, and that the contents list marks the right one. Then read only the headlines and the contents, as someone new: rewrite each one you couldn't explain to a colleague. Fix and look again.

## 6. Register it

1. Give it a row in `docs/README.md` (skeleton rules create `docs/html/README.md` with the first page), and link it from the main page of each subject it is mostly about.
2. Run `python3 ../docs-init/check.py <project root>` from this skill's directory and fix every `ERROR`.
3. Tell the user the full path to open, what the page covers and leaves out, what you chose where the brief was silent, and any claim they should confirm before showing it. GitHub shows HTML files as source, so sharing means sending the file or publishing the docs site; do either only when asked.

## Refreshing an existing page

When the checker says a source changed after the page, compare the two, fix the statements that are no longer true, and keep the design and the order.

When asked to improve the look, move the page to the current template's styles and script, keep its words, and redo step 5.
