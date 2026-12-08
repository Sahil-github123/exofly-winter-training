# How to submit your work

Everything you hand in goes in your own folder under `submissions/`. Seniors review it every Monday.

## Your folder

```
submissions/
  <your-name>/
    README.md        your weekly log (already created for Sughosh, Saharsh and Samith; others copy submissions/TEMPLATE.md)
    notes/           your notes in your own words
    code/            scripts you wrote
```

Do not commit large files. Put screen recordings, datasets and trained weights (`.pt`) on Google Drive, and paste the link in your README. The `.gitignore` already blocks the usual large files.

## Weekly routine

1. Work on a branch named after you: `git checkout -b <your-name>`.
2. Commit small and often, with messages that say what changed.
3. Every Monday, open a pull request to `main` titled `<your-name>: week N`. Say what you finished and what blocked you.
4. Only the repo owner can approve, so wait for that approval before your pull request is merged. Seniors may still leave review comments.

## Asking for help

Open a GitHub issue in this repo and include:

- what you were trying to do, and which step of the guide it is;
- the exact command you ran;
- the full error text, pasted as text and not a screenshot;
- what you already tried.

If you are stuck for 45 minutes, ask. Someone else has probably hit the same error, and the issue helps the next person too.
