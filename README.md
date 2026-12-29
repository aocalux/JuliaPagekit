# JuliaPagekit

A lightweight, Python-based static site generator that turns `.jhtml` files into HTML pages using custom templates.

> [!WARNING]
> **JuliaPagekit is in very early development.**
>
> This project is in alpha experimental and incomplete. Features may be missing, documentation may be outdated, and things may change or break without notice. Cation is advised.

## Features

- **Page files:** Write pages in `.jhtml` files using HTML and custom page metadata.
- **Templates:** Use custom HTML templates with inheritance, variables and nested templates (one level of nesting).
- **Configuration:** Configure the generator using `.jconf` files.
- **Directory structure:** Automatically scan content directories and preserve their structure in the generated website.
- **Static assets:** Copy files such as images, fonts, CSS and JavaScript into the output directory.
- **HTML output:** Generate static HTML files, with basic HTML minification.
- **Generated files:** Automatically create `robots.txt` and `security.txt`.
- **Email and text protection:** hide emails or select text blocks until javascript is executed in the browser (Important: text and email are not encrypted just base64 encoded in the source code and not displayed, this is only ment to complicate automated scraping)

## Planned Features

- Automatic navigation and breadcrumb generation.
- Optional blog functionality.
- Real automatic generation of `security.txt`.

## Non-Goals

JuliaPagekit is intentionally kept small and focused. The following are outside its scope:

- **Additional content formats:** No Markdown, MDX, reStructuredText or other input formats. Pages are written in `.jhtml`.
- **Content management:** No CMS, visual editor, user management or publishing workflow.
- **Dynamic functionality:** No server-side execution, database integration, authentication or API backend.
- **Extensibility framework:** No plugin system, lifecycle hooks or custom processing pipelines.
- **Hosting and deployment:** JuliaPagekit only generates static files. Hosting and deployment are handled separately (for example with GitHub Pages).

## About the Name

The name **JuliaPagekit** combines my name, *Julia*, with *Pagekit*, reflecting the project's purpose.

JuliaPagekit is being developed primarily with the primary goal of building my own personal website as part of an upcoming rebuild. What started as a tool for a personal project is intended to become a standalone static site generator that others can use as well.

The name reflects both the personal motivation behind the project and its goal of allowing easy creation of fully custom websites.

## How to use

Keep all JuliaPagekit Python files in the **project root**, alongside `content/`, `templates/` and `docs/`. Run every command below from that directory.

### Set up, build and preview

Use Python 3.12 or later for the generator. For local development, install Node.js with npm and run `npm install --global http-server` once if `http-server` is missing.

| Task | How to do it |
| --- | --- |
| Initialize a new project | Place the generator’s Python files in a new project folder. Run `python3 main.py` and enter the project name. This creates the folders, starter files and hidden `.is_JuliaPagekit_project` marker, then exits. |
| Open an existing project | Keep the marker in the project root. The repository already includes one, so you can skip initialization. |
| Build | Run `python3 main.py` to generate the site in `docs/`. |
| Start the development server | Run `http-server docs -a 127.0.0.1 -p 8080 -c-1` and open [http://127.0.0.1:8080/](http://127.0.0.1:8080/). The server serves only the generated site with caching disabled. |
| Preview changes | Leave the server running. In a second terminal at the project root, run `python3 main.py` after edits, then refresh the browser. |
| Stop the server | Press Ctrl+C in the server terminal. |
| Publish | Serve the contents of `docs/` at the site root so the generated scripts load from `/static/`. |

**Every build deletes and recreates `docs/`.** Keep all source files outside that directory. Use `main.py` directly because the `JuliaPagekit.py` launcher has a circular import in this version.

### Create pages

- **Homepage** — Write the HTML body in `content/index.jhtml`.
- **Regular page** — Create a `.jhtml` file anywhere under `content/`. The output keeps the same relative path with an `.html` extension.
- **Directory URL** — Create a folder under `content/` and put an `index.jhtml` file inside it.
- **Shared layout** — Edit `templates/global.template.jhtml`. Place `{JuliaPagekit.body}` where the page content should appear.

### Set page metadata

Write each directive on its own line in the page’s `.jhtml` file. Start in column one and keep the space after the colon. Replace the angle-bracketed values with your own content. Put the corresponding placeholders in the global template.

| Setting | Page directive | Global template placeholder |
| --- | --- | --- |
| Title | `_JuliaPagekit-Title: <title>` | `{JuliaPagekit.page-title}` |
| Description | `_JuliaPagekit-Description: <description>` | `{JuliaPagekit.description}` |
| Additional head elements | `_JuliaPagekit-Head: <HTML>` | `{JuliaPagekit.style}` |
| Page identifier | `_JuliaPagekit-PageID: <id>` | `{JuliaPagekit.pageid}` |
| Last modified date | `_JuliaPagekit-modified: <date>` | `{JuliaPagekit.modified}` |
| Language | `_JuliaPagekit-lang: <language code>` | `{JuliaPagekit.lang}` |

Language defaults to `en`. Set the modification date manually. For multiple head elements, put all tags on one line. Repeating a setting keeps only the last value.

### Use custom templates

Replace `NAME` and `FIELD` consistently in the filenames and directives below.

| Task | How to do it |
| --- | --- |
| Create a layout | Write the HTML in `templates/custom/NAME.template.jhtml`. Put `{JuliaPagekit.body}` on its own unindented line. |
| Declare fields | Create `templates/custom/NAME.template.jhtml.jconf`. List one `{FIELD}` per line. Keep the file empty if there are no fields. |
| Display a field | Insert `{FIELD}` in the custom template where the value should appear. |
| Apply a layout | Add `_JuliaPagekit-Page-Template: NAME.template.jhtml` to the page. |
| Set a field | Add `__CustomTemplate-NAME-FIELD: <value>` at the start of a line in the page. The prefix uses two underscores. |
| Nest layouts | Repeat the page template directive once per layout, starting with the innermost. The global template wraps the result. |

Indenting the body placeholder in a custom template can prevent the next layout from recognizing its first field.

### Reuse and display content

| Task | How to do it |
| --- | --- |
| Define shared text or HTML | Add `{KEY} = VALUE` to `templates/text_snippets.placeholder.jconf`. Use one entry per line, single spaces around `=` and no blank lines. |
| Insert a snippet | Write `{KEY}` in a page or template. Entries are processed in file order. |
| Obfuscate an email address | Insert `{JuliaPagekit.email=<address>}` directly in the HTML body. Use an ASCII address. PageKit generates the clickable link. |
| Obfuscate text | Insert `{JuliaPagekit.ptext=<text>}` in the HTML body. Unicode is supported. |

Both obfuscation features require JavaScript to display the content. Base64 encoding is reversible. Keep confidential data out of the site.

### Create stable short links

1. Add `_JuliaPagekit-StableID: <unique id>` to the destination page. Keep this ID unchanged when moving the page.
2. Use `/?s={JuliaPagekit.shortcode}` as the link target on that page. The placeholder alone returns only the code.
3. Keep `content/index.jhtml` and its body slot. PageKit adds the JavaScript redirect there automatically.
4. Rebuild and copy the rendered short URL. Rebuild again after moving the destination.

Each StableID must be unique. Pages without a StableID leave the shortcode placeholder unresolved.

### Include files and configure crawler rules

| Task | How to do it |
| --- | --- |
| Add stylesheets, scripts or images | Put files in `content/static/` and reference them from `/static/`. |
| Add downloads | Put files in `content/_fileadmin/` and link to them under `/_fileadmin/`. |
| Copy files to the site root | Place them in `content/_prerendered/`. Subdirectories are preserved. Keep `.jhtml` source files out of all three copy directories. |
| Configure crawler rules | Edit `templates/robots.jtxt`. Place `{JuliaPagekit.auto-disallow}` under the user-agent group that should receive automatic rules. |
| Add automatic crawl restrictions | Prefix a page filename or folder name with `_` and rebuild. Check the resulting `docs/robots.txt`. The pages remain publicly accessible. |
| Set security contact information | Edit `templates/security.jtxt`. The build copies it unchanged to `docs/security.txt`. |

## Contributing

Contributions, suggestions, and bug reports are welcome. If you would like to contribute, please contact me by email first.
