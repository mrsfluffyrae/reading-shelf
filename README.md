# 🌸 Reading Shelf

A cozy card for your GitHub profile showing what you're reading and listening to.

![Sample card](assets/card.svg)

## How to use

1. Click **Use this template → Create a new repository**. Make it **public** so your profile can display the card.
2. Edit `data/shelf.json` (your book, song and reminder) and `data/config.json` (your name, timezone and colours). Commit your changes.
3. Open the **Actions** tab. Enable workflows if GitHub asks, choose **Refresh Cozy Profile Card**, then **Run workflow**.
4. Add this to your profile `README.md`, replacing `USERNAME` and `REPO`:

```markdown
![My reading shelf](https://raw.githubusercontent.com/USERNAME/REPO/main/assets/card.svg)
```

The card then refreshes daily, and whenever you change `data/`.

## Settings (`data/config.json`)

| Setting | What it changes |
| --- | --- |
| `header` | Title at the top of the card |
| `timezone` | Date on the stamp, e.g. `Africa/Nairobi` |
| `labels` | Section headings and the stamp word |
| `theme` | Colours as hex codes; `background` takes three |

## Run it on your computer

```bash
python3 generate_card.py
```

## Troubleshooting

- **Workflow fails while generating:** open the run log. It names the file or setting to fix, often a missing comma or quote.
- **Workflow cannot push:** check **Settings → Actions → General → Workflow permissions**.
- **Card looks old:** wait a few minutes and refresh, as GitHub caches images.
- **Text ends in …:** it was too long for the card, so shorten it.

## License

[MIT](LICENSE)
