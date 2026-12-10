# Weakness report and saving

## The report analyses itself

The first version of the original game produced a text report the student had to paste to someone else for analysis. That does not work for a class: a student playing alone needs the game to tell them what to do. The report page should contain, top to bottom:

1. **Mastery per chapter**: one bar each, from the latest test of that chapter (post-test if played, else pre-test). Placeholder dashes for unplayed chapters.
2. **Study plan**: the weakest concepts in order (top ~8). Each shows the concept, its chapter, **"Read: pages"**, the key fact (the explanation of the worst-missed question), and why it is listed (missed in post-test, guessed, needed a hint, …).
3. **Practise my mistakes**: a button into a mode that replays every wrong, guessed or hinted question, untimed, marking each "fixed" or "still tricky".
4. **Workshop tips**: the step or variant with the most errors in each workshop (e.g. "you get the pivot step wrong most — re-read L4 p.22"), or "not played yet" with a link.
5. **Cheat-sheet draft**: the top ~10 weak concepts as `• concept (pages): key fact`, with a copy button. If the exam allows a handwritten sheet, say so: the student copies by hand.
6. **Full text report** in a collapsed section, with a copy button and a suggested prompt for pasting it into any AI chat, for students who want a deeper talk.
7. An empty state when nothing is answered yet.

Scoring (per concept, summed over its questions; tune freely). `Q` is the question bank array and `S.ans` maps question id to the stored answer:

```js
function studyPlan(){
  const C = new Map();
  // concepts the student later got fully right, unaided, outside the pre-test
  const solid = new Set(Q.filter(q => q.set !== 'pre' && S.ans[q.id]?.s === 1 && !S.ans[q.id].h && !S.ans[q.id].g).map(q => q.c));
  for (const q of Q) {
    const a = S.ans[q.id]; if (!a) continue;
    let w = 0; const why = [];
    const miss = a.s < 1 && !(a.g && a.s === 0.5);
    if (q.set !== 'pre' && miss) { w += q.type === 'free' ? 2 : 3; why.push('missed in the post-test'); }
    if (q.set === 'pre' && miss) { w += solid.has(q.c) ? 0.5 : 2; why.push(solid.has(q.c) ? 'missed in pre-test, fixed later' : 'missed in the pre-test'); }
    if (a.g) { w += 1; why.push('guessed'); }
    if (a.h) { w += 0.5 * a.h; why.push('needed a hint'); }   // h = deepest hint layer used, 0–4
    if (a.fix) { w *= 0.5; why.push('later right in review'); }
    if (!w) continue;
    const o = C.get(q.c) || {c:q.c, ch:q.ch, w:0, why:new Set(), pages:new Set(), key:'', kw:0};
    o.w += w; why.forEach(x => o.why.add(x)); o.pages.add(q.p);
    if (w > o.kw) { o.kw = w; o.key = q.e; }
    C.set(q.c, o);
  }
  return [...C.values()].sort((a, b) => b.w - a.w);
}
```

Store per answer: `{s: score 0|0.5|1, g: guessed, h: deepest hint layer used (0 = none, 4 = worked solution), fix: set true when a later review or mistakes round answers it right, at: timestamp}`.

## Saving

Students lose progress more often than you expect (cleared browser, private window, another device). Make saving visible and boring:

- **Save after every answer** to `localStorage`, wrapped in try/catch (it can be missing or full). Render fine without it. Stamp `S.t = Date.now()` on each save.
- **Show where progress lives** in the top bar: a small pill, e.g. green "Cloud" when saved to an account, grey "Local" when only in this browser, and a yellow "Back up!" with a gentle nudge animation when it needs a backup. On phones show the icon only.
- **Remind** every ~10 answers since the last backup when there is no account save: a card on the home screen and on end-of-round screens with one button, **"Download backup file"**, and a link to the save page.
- **Save page**: plain statement of where progress is kept and what loses it; last backup time; download backup file; a save code (the JSON) to copy; import from file or pasted code; reset with a two-click confirm.
- **Downloads may be blocked** in sandboxed pages. Use the host's download capability if it has one (with a timeout of a few seconds: such calls can hang for a minute), else try `navigator.clipboard.writeText` and say "save code copied", else send the student to the save page to copy by hand. Mark the backup time only when one of these succeeded.
- **Migrate old saves**: when you add fields, fill defaults in one `fix()` function run after every load and import, so saved progress from an older version keeps working. Never change the storage key.
- **Adding questions after release** (students are often mid-way through): never rename or delete a question id or workshop key. Mark new questions (e.g. `nw:1`) and compute stars, unlocks and badges both over all questions and over the old ones only, keeping the better result, so a student never loses a star because the bank grew. Test by loading a half-finished save from before the change and comparing stars, unlocks, badges, currency and items.

### Per-user cloud save, when the host offers it

Some hosts give a page per-user storage (for example a claude.ai artifact can declare `db` and `user` capabilities; the student's private document lives under `data/users/<id>/`). Pattern:

Host-specific: the API names below are claude.ai's (check the host's current docs); skip this block on a host without such storage. `S` is the game's state object and `replaceState(o)` is the game's own function that swaps it in, runs `fix()` and re-renders.

```js
const progress = o => Object.keys(o.ans || {}).length;  // every game has answers; don't rely on XP
let ref = null, ready = false, timer = 0, busy = Promise.resolve();
async function connect(){
  try {
    if (!window.claude?.use) return;                       // not on such a host
    const db = await claude.use('db'); if (!db) return;    // signed out or not granted
    const user = await claude.use('user'); const id = user && await user.id(); if (!id) return;
    ref = db.collection('data/users/' + id).doc('save');
    const snap = await Promise.race([ref.get(), new Promise((_, r) => setTimeout(() => r(new Error('timeout')), 10000))]);
    if (snap.exists) {
      const o = JSON.parse(snap.data().s);
      // keep whichever has more progress; on a tie, the newer one
      const cloudWins = progress(o) > progress(S) || (progress(o) === progress(S) && (o.t||0) > (S.t||0));
      ready = true;
      if (cloudWins) replaceState(o); else push();         // local is ahead: upload it now
    } else if (!snap.metadata?.fromCache) { ready = true; push(); }   // truly empty: upload local
  } catch (e) { ready = false; }                           // timeout or offline: stay local, write nothing
}
function push(){ if (!ready) return; clearTimeout(timer); timer = setTimeout(() => {
  busy = busy.then(() => ref.set({s: JSON.stringify(S), t: S.t, n: progress(S)})).catch(() => {});  // one write at a time
}, 1500); }
```

Rules that matter: never write before the first read has answered (a timeout or a cached empty read does not mean nothing is stored); debounce writes; one write in flight at a time; after import or reset, push immediately so the cloud copy does not win back on next load. Tell the student their save is private to them.
