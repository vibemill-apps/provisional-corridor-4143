---
title: Vibe Mill App
emoji: 🌀
colorFrom: gray
colorTo: gray
sdk: gradio
sdk_version: 5.15.0
app_file: app.py
pinned: false
python_version: "3.11"
---

# provisional-corridor-4143

*Split expenses so fast your roommates think you're psychic.* 🧠💸

---

## The journey so far

This started as a 4-hour v0 at 2am because I was tired of texting five people for $12.43. Now it's a live app on Hugging Face Spaces, processing receipts, splitting bills, and (soon) settling debts with one tap.

I'm building this in public. Every iteration gets shipped. Every bug gets posted. Every win gets screenshotted at 3am.

---

## Why I built this

I live with three roommates. We tried Splitwise. We tried Venmo groups. We tried the Notes app method (embarrassing). And every month, someone is out $60 because the spreadsheet got lost.

Turns out, 80% of college students share housing or take group trips. And most of them are using wrinkled receipts or group chats with 47 unread messages to track who paid for the Uber to Trader Joe's.

I wanted one thing: snap a receipt, tag the people, get the math done. No spreadsheets. No awkward "hey did you ever pay me back for the milk?" conversations.

So I built it.

---

## What's working

- **100 signups in the first 24 hours** — from a single tweet with a screenshot of the Gradio UI
- **Receipt parsing is live** — upload a photo, the LLM extracts items, prices, and people
- **Auto-split logic handles uneven shares** — someone didn't eat the pizza? They don't pay for it
- **Weekly active users doubling** — mostly my floor, but still
- **Early users are DMing me feature requests** — always a good sign someone actually cares

---

## What's next

- **Venmo one-tap settlement** — the holy grail. I want you to open the app, see you owe $14, tap, and it's done
- **Group trip mode** — hotel deposits, flight splits, "who bought the Airbnb" tracking
- **Receipt OCR improvements** — some receipts still come back as gibberish. Iterating fast
- **Mobile-first UI pass** — Gradio works on phones but I want it to *feel* native
- **Public leaderboard of "most settled debts"** — gamify paying your friends back

---

## Following along

I'm documenting every win and every failure on X [@yourhandle]. Also posting builds on IndieHackers.

If you want early access or have a feature request, DM me. I read everything.

---

## Tech stack

- Python + Gradio (deployed on Hugging Face Spaces)
- OpenAI API for receipt parsing (bring your own key)
- SQLite for now (will migrate when traction demands it)

---

## Running locally

```bash
pip install -r requirements.txt
```

Set your `OPENAI_API_KEY` in the environment, then:

```bash
python app.py
```

The UI loads. Without a key, you'll get a placeholder error. Drop yours in and it just works.

---

*More soon. Shipping the Venmo integration this weekend.* 🚀