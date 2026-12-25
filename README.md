# Instead

A friendly iPhone app that helps you cut back on alcohol. Every week you stay under your limit, we donate clean water.

This is a work in progress. Sign-in, payments and donations are only a demo right now.

## What's here

| Folder | What it is |
| --- | --- |
| `app/` | The working app. Open `app/index.html` in a browser to try it. |
| `website/` | The website, with earlier versions kept in `earlier-versions/`. |
| `design/` | The screen designs, the orb, and the scripts that build and test the app. |
| `iphone/` | The iPhone project. Started, and not yet tested on a phone. |

## Changing the app

- What the app does: edit `app/app.js`.
- How a screen looks: edit `design/gen2.py` or `design/app/build.py`, then run `python3 design/app/build.py`. It rewrites `screens.js`, `motion.css` and `orb.js`, so don't edit those by hand.
- Tests: `python3 design/app/t2.py` walks through the whole app. Needs Python with Playwright and Pillow.

## The iPhone project

Needs a Mac with Xcode, and Node 22 or newer.

```
cd iphone
npm install
npx cap sync ios
npx cap open ios
```

Still to do: the icon and launch screen, connecting the phone features in `app/native.js`, and a first run on a real iPhone.

The website saves its data through Claude. Hosted anywhere else, it keeps progress in the visitor's own browser instead.
