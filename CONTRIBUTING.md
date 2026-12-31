# How to help

## The rules
1. **A check is one real place and one game building.** Say "checked for L278, not a match". Never call a place "cleared".
2. **Don't invent anything.** If you don't know a date, address or percentage, leave it out.
3. **Say how well you looked.** A small aerial tile is "Glanced at, no match", never "Not a match".
4. **Give the reason in your own words,** and don't rewrite other people's.
5. **No photos in this project.** Link to them instead. Game screenshots, Street View and other people's pictures need permission.
6. **Don't copy matches from gtadb.org.** Its contributors haven't given permission yet.
7. **Protect people's privacy.** Never name residents or owners. Look at private homes from a public road only.
8. **No match is confirmed by Rockstar.** Don't write as if it is.

## Sending a check
Fill in "Add a check" on the site and press **Send this check**. GitHub opens with the form filled in. An automatic reply says if anything is missing.

## Reviewing (people with write access)
1. Open **Issues** and read the automatic reply. It points out possible duplicates and anything odd.
2. Open the map link and look at the place.
3. Add one label:
   - `approved`: publish it, marked **unreviewed**. The form makes sense, but you haven't confirmed the result.
   - `confirmed`: publish it as confirmed by you. Only use this if you checked the place yourself.
4. To turn it down, say why and close it.

The site updates a few minutes after you add a label.

## Fixing or removing a check
Checks sent through the form are in `additions/`, one file for each. The original checks are in `source/checks.csv`. Edit the file on GitHub and choose **Propose changes**. The automatic check has to pass.

## Undoing a mistake
Every change is kept in the project's history. Open the change and choose **Revert**.

## Building it yourself
Run `python build/build.py`, then open `_site/index.html`. It needs Python 3.8 or later and nothing else.
