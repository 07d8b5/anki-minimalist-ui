# Minimalist Main Screen

An Anki add-on that simplifies the main deck browser screen.

## Features

- Removes the built-in "studied today" stats line below the deck list.
- Removes the top toolbar `Stats` button near `Decks`, `Add`, and `Browse`.
- Disables Anki's `t` and `Shift+t` stats shortcuts.
- Removes the `Get Shared` and `Import File` buttons from the main screen bottom row.
- Leaves `Create Deck` as the only bottom-row button.
- Removes the `Deck / New / Learn / Due` header row.
- Replaces the separate `New`, `Learn`, and `Due` columns with one right-aligned total count.
- Preserves Anki's native deck row styling, current-deck highlight, gear/options button, drag behavior, and collapse/expand controls.

Normal study flow is unchanged.

## Build

Run:

```sh
make build
```

The package is written to `dist/minimalist.ankiaddon`.

## Install locally

Copy this folder into Anki's `addons21` directory, then restart Anki.

Typical locations:

- Linux: `~/.local/share/Anki2/addons21/minimalist`
- macOS: `~/Library/Application Support/Anki2/addons21/minimalist`
- Windows: `%APPDATA%\Anki2\addons21\minimalist`
