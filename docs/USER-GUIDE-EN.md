# UniSkin User Guide — Long Term

Vietnamese version: [USER-GUIDE.md](USER-GUIDE.md)

UniSkin is a guide that helps an AI assistant (called an agent) design
beautiful mobile screens following shared standards. You do not need to
know how to code. You only tell the agent what you want, and the agent
follows UniSkin rules.

Terms used in this guide:

- **Agent**: the AI assistant you are chatting with (Muse, Claude Code,
  Codex, and others).
- **Style**: a design style (for example: clean, playful, premium).
- **Palette**: the color set that goes with a style.
- **Lock**: your confirmed choice. When you confirm one style and one
  palette, UniSkin records it so every later screen uses the same set,
  instead of each screen looking different.
- **Token**: the confirmed table of colors, font sizes, and spacing.
  The agent may only take colors and sizes from here, never invent
  its own.
- **Screen**: one screen in your app, for example the login screen or
  the home screen.

## 1. Your first 5 minutes

Step 1: Open the Setup Wizard (UniSkin quick-pick page).
Step 2: Tap one style you like best (there are 8 styles).
Step 3: Tap one palette (a color set, there are 10).
Step 4: Tap the Copy button to copy the setup command.
Step 5: Paste that command into the chat with your agent and send it.
Step 6: Tell the agent the first screen you want, for example:
"UniSkin login".
Step 7: Look at the screen the agent made. If you like it, keep going.
If not, say clearly what you dislike so the agent can fix it.

That is all for the start. From now on, every screen follows the style
and palette you confirmed.

## 2. Daily use

### Making a new screen

Type a command in this form, replacing the screen name with the one
you need:

- `UniSkin login` — login screen.
- `UniSkin register` — sign-up screen.
- `UniSkin dashboard` — home / overview screen.
- `UniSkin chat` — chat screen.
- `UniSkin settings` — settings screen.
- `UniSkin checkout` — payment screen.
- `UniSkin search` — search screen.
- `UniSkin paywall` — paid plan screen.

You can also say it in plain words, for example: "UniSkin, make a
cart screen for a small shop". The agent understands and builds it in
your confirmed style.

### Changing the style for the whole app

Type: `UniSkin change style <new style name>`.

Example: `UniSkin change style warm`. The agent will ask you to
confirm, because changing the style changes the whole app, not one
screen. After you confirm, every screen changes with it.

### Changing the font

Type: `UniSkin change font`. The agent will show you a few font pairs
to preview, then you pick one. Changing the font also changes the
whole app, just like changing the style.

### Picking your own colors

Type: `UniSkin custom` with the 6 colors you want to change: text,
background, border, button, primary, secondary. Any color you leave
out keeps the current palette. Example:
`UniSkin custom primary=dark blue button=dark blue`.

To go back to the original palette, type: `UniSkin custom reset`.

### Turning the colored background on or off

By default the background is white. To use the palette background,
tell the agent: "turn the colored background on". To go back to white,
say: "turn the colored background off".

## 3. When something goes wrong

There are 3 check and fix commands. You do not need to understand
what they do inside, only when to use them and what the result looks
like.

### UniSkin check — check everything

- When to use: after the first install, and any time a screen looks
  wrong.
- Type: `UniSkin check`.
- Good result: all 73 checks pass (73 passed, 0 failed).
- Bad result: some items fail. Read the failed lines, fix as
  instructed, then run it again. Do not make new screens until the
  check passes.

### UniSkin doctor — find what drifted in a screen

- When to use: one screen has colors, font sizes, or spacing that look
  different from the other screens.
- Type: `UniSkin doctor <path to that screen file>`.
- Result: a list of places that drifted away from the confirmed token
  (for example: this color is not in the color table, this font size
  is not in the size scale).

### UniSkin fix — automatically fix the safe errors

- When to use: after doctor found errors.
- Type: `UniSkin fix <path to that screen file>`.
- Result: it fixes simple errors by itself (a wrong color goes back to
  the right token color, an odd size rounds to the nearest standard
  size). Errors that need your decision are left alone, and the agent
  asks you instead of guessing.

## 4. Updating the skill without losing your lock

Your lock lives in your project root folder (the file
`uniskin.config.json` inside your project folder), not inside the
skill folder. So updating the skill does not erase your lock.

Step 1: Download the new version of the skill (clone the repo again
or download the new files).
Step 2: Copy the new skill folder over the old one.
Step 3: Do not touch `uniskin.config.json` in your project folder.
Step 4: Run `UniSkin check` to make sure everything still passes.
Step 5: If the check fails after the update, read the failed lines
and fix as instructed, or ask the agent.

Note: if you edited the skill folder by hand (added a style, changed
a rule), write down what you changed before updating, because the
update will overwrite your manual edits.

## 5. Asking the agent for a new screen — command phrasebook

Each screen has 2 ways to ask. The short form is for when you just
want the standard screen. The natural form is for when you want to
add your own details.

| Screen you need | Short form | Natural form |
|---|---|---|
| Edit profile | `UniSkin edit-profile` | "Make me an edit profile screen with a profile photo, name, phone number, and email" |
| Settings | `UniSkin settings` | "Make a settings screen with Account, Notifications, Appearance, and Support groups" |
| Change password | `UniSkin change-password` | "Make a change password screen with old password, new password, and confirm new password" |
| Notifications | `UniSkin notifications` | "Make a notifications screen with a list of messages, unread ones in bold, swipe to delete" |
| Cart | `UniSkin cart` | "Make a cart screen with item photos, quantity steppers, total price, and a checkout button" |
| Product detail | `UniSkin detail` | "Make a product detail screen with a large photo, price, short description, and an add to cart button" |
| Order history | `UniSkin orders` | "Make an order history screen with order code, purchase date, status, and a buy again button" |
| Wallet / Account | `UniSkin wallet` | "Make a wallet screen with balance, a top-up button, and transaction history" |
| Support / Help | `UniSkin support` | "Make a support screen with a search box, frequently asked questions, and a chat with support button" |

Tip: the more clearly you list what is on the screen, the closer the
agent gets to what you want. The wording does not need to be fancy,
only complete.

## 6. What if the screen is not in the skill yet

Not every screen is ready-made in the skill, and you do not need to
wait for UniSkin to add it. Just ask in this form:

1. Say the name of the screen you want, for example: "a booking
   screen".
2. List 3–5 things that must be on it, for example: pick a date,
   pick a time, pick a staff member, add a note, confirm button.
3. Add one sentence about the feeling you want, for example: "light
   and easy to tap".

The agent maps your request following the Global rules: mobile-first
layout, one focal point, touch targets big enough, colors from the
confirmed token. You do not need to know the rules, only to say
clearly what is on the screen.

## 7. Editing a screen you already have

Edit by speaking, no code needed. Say one thing at a time so the
agent edits precisely:

1. Move a button: "Move the Save button to the bottom of the screen
   and make it full width".
2. Shrink a title: "The title is too big, make it half the size".
3. Add one field: "Add a Phone number field below the Name field".
4. Remove one field: "Remove the Date of birth field, it is not
   needed".
5. Change one color: "Change the Order button to the app primary
   color".
6. Add an empty state when there is no data yet: "When the cart is
   empty, show an illustration with the text 'Your cart is empty'
   and a 'Shop now' button".

After each edit, look at the screen again before editing the next
thing. Editing many things at once makes it easy for the agent to
misunderstand.

## 8. Frequently asked questions

**1. I do not know how to code. Can I use it?**

Yes. You only tap choices in the wizard and paste the command to the
agent. The agent does the rest. You just look and say whether you
like it.

**2. What if I change my mind halfway?**

You can change at any time. Change the style with
`UniSkin change style`, change the font with `UniSkin change font`,
change colors with `UniSkin custom`. The agent asks for confirmation
before changing the whole app.

**3. How do I fix something that came out wrong?**

Tell the agent clearly what is wrong, for example: "this button is
too big" or "this color is too dark". The agent fixes it for you. If a
screen drifted away from the confirmed token, use `UniSkin doctor`
then `UniSkin fix`.

**4. Do I have to pay?**

UniSkin is open source and free to use. You only pay for the AI
platform you are using (if that platform charges). UniSkin charges
nothing extra.

**5. Does it work on iPhone and Android at the same time?**

Yes. UniSkin designs one set shared by both. The agent generates
tokens for each platform from the same confirmed table.

**6. What if I want a screen different from the ready-made ones?**

Say what you need in plain words, for example: "make a booking
screen for a nail salon". The agent applies UniSkin rules to your
request; you do not have to use only the ready-made screens.

**7. Why does the agent ask me to confirm when I change the style?**

Because changing the style changes the whole app. The confirmation
stops you from accidentally changing every screen with one casual
sentence.

**8. Is it serious when the check reports a failure?**

No. A failure means one rule is not met, for example text that is
hard to read on its background. Fix it following the failed line and
run the check again until it passes. Do not make new screens while
the check is failing.

**9. Can I use UniSkin for a website?**

Yes, but the current focus is mobile and tablet. The command
`UniSkin web` switches to website mode, sharing the same tokens as
mobile.

**10. How do I give feedback or report a bug?**

Open an issue on the UniSkin GitHub repo and describe briefly: what
you were doing, what you expected, and what actually happened. Add
a screenshot if you have one.
