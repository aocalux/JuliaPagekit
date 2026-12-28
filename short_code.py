import base64 as base64
from os.path import exists
from pathlib import Path
import json

short_codes = {}


def make_short_code(page_id, page):
    code =  base64.urlsafe_b64encode(page_id.encode("utf-8")).decode("utf-8").rstrip("=")
    short_codes[code] = page.replace(".jhtml", ".html").replace("index.html", "/").replace("//", "/")

    return code


def make_short_code_js():
    print("[JuliaPagekit] Shortcodes:", short_codes)

    with open("docs/static/c2VociBzZWhyIGdlaGVpbWVyIFRleHQ_03.JuliaPagekit-included.js", "w") as codes_js:
        codes_js.write(("const shortCodes = " + json.dumps(short_codes, indent=4, ensure_ascii=False) + ";\n" +
                       """
                        const urlParams = new URLSearchParams(window.location.search);
                        const short = urlParams.get('s');
                        
                        if (short && Object.hasOwn(shortCodes, short)) {
                            window.location.replace(shortCodes[short]);
                        }
                       """).replace("\n", "")
                       )


