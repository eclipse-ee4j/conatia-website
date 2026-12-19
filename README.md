# Eclipse Conatia website

The website of [Eclipse Conatia](https://projects.eclipse.org/projects/ee4j.conatia), an implementation of
[Jakarta Agentic Artificial Intelligence](https://jakarta.ee/specifications/agentic-ai/).
The source code of Conatia is in [eclipse-ee4j/conatia](https://github.com/eclipse-ee4j/conatia).

The site is published at <https://eclipse.dev/conatia/>. The Eclipse Foundation copies the `main` branch of this
repository to the web server, so a change to `main` is live within a few minutes.

## Structure

The site is plain static HTML, with no build step. Its layout follows the
[Eclipse Krazo website](https://eclipse-ee4j.github.io/krazo/) and the
[Eclipse Foundation Jekyll theme](https://github.com/eclipsefdn/jekyll-theme-eclipsefdn), and uses the Eclipse
Foundation's Quicksilver stylesheet.

| Path | Page |
|---|---|
| `index.html` | Overview |
| `downloads/index.html` | Downloads: how to build Conatia and install it in GlassFish |
| `documentation/index.html` | User guide |
| `certifications/index.html` | Compatibility: Jakarta Agentic AI TCK results |
| `assets/css/style.css` | Styles of the project navigation bar, cards, tiles and community section |
| `assets/images/conatia-logo.png` | The Eclipse Conatia logo |

Every page carries the same header, project navigation bar, community section and footer. When you change one of
them, change it in all four pages. Links between pages are relative, so the site also works when opened locally:

```sh
python3 -m http.server 8000
# open http://localhost:8000/
```

## License

[Eclipse Public License v. 2.0](LICENSE)
