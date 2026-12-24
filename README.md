# Knurl for kitty

Mid-century modernism for the working desk. A theme for [kitty](https://sw.kovidgoyal.net/kitty/), in light and dark.

[![kitty in Knurl Poster, light and dark](https://knurl-theme.github.io/kitty/readme.webp)](https://knurl-theme.github.io/#kitty)

[See all four themes](https://knurl-theme.github.io/#kitty)

## Install

Download the themes into kitty's theme folder:

```sh
mkdir -p ~/.config/kitty/themes && curl -fsSL https://github.com/knurl-theme/kitty/releases/latest/download/knurl.tar.gz | tar -xz -C ~/.config/kitty/themes
```

Then run `kitten themes`, search for Knurl and choose one. To have kitty follow your system, save one as your light theme and one as your dark theme on the last screen, then restart kitty.

## Themes

Poster, Brass, Enamel and Patina. Each theme's main color is used for the selection, links and magenta. Tabs and borders are gray, and the other terminal colors are the same in all four, so programs look the same whichever you choose.

## Develop

Edit the files in `src` and run `python3 build.py`. The colors come from the [Knurl palette](https://github.com/knurl-theme/palette), so change them there. GitHub rebuilds the theme from the palette and publishes the release.

## License

[MIT](LICENSE)
