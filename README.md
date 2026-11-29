# Idle Card Shop: Pokémon collections

Card collections for [Idle Card Shop](https://github.com/NicolasCunha/idle-card-shop-game), served as release assets. The game reads the latest release's `catalog.json` and downloads the collections the player picks.

## Layout

- `collections.json`: collections in release order.
- `<id>.json`: one collection (format: the game's GDD section 4).
- `images/<id>/`: its card scans (JPG, 5:7).
- `foil_rects.json`: foil artwork window per card.
- `tools/make_collection_pack.py`: builds `<id>.zip` (`collections/<id>.json`, `images/<id>/...`, `collections/<id>.foil.json`).
- `tools/build_release.py`: builds every pack and `catalog.json`.

## Release

Actions > Collection release > Run workflow, with a version (`1`, `2`, ...). It publishes `v<version>` with one zip per collection and `catalog.json`. Every push builds the packs without publishing.

Card data and images come only from Nicolas.
