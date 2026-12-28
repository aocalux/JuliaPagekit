import read_write as rw
from main import compat, pagekit_credit

import short_code
from short_code import make_short_code


def make_page(page: str, global_template):
    content = ["", "", "", "", "", "", "en", ""]
    template_seption = []
    template_seption_template = []
    with (open("content/" + page, "r") as file):
        for line in file:
            if line.startswith("_JuliaPagekit-Title: "):
                content[0] = line.replace("_JuliaPagekit-Title: ", "").replace("\n", "")
            elif line.startswith("_JuliaPagekit-Description: "):
                content[1] = line.replace("_JuliaPagekit-Description: ", "").replace("\n", "")
            elif line.startswith("_JuliaPagekit-Head: "):
                content[2] = line.replace("_JuliaPagekit-Head: ", "")
            elif line.startswith("_JuliaPagekit-Page-Template: "):
                curent_template_seption = "custom/" + line.replace("_JuliaPagekit-Page-Template: ", "").replace("\n", "")
                template_seption.append(curent_template_seption)
                if template_seption:
                    print("[JuliaPagekit] template in template for content/" + page + " with template " + curent_template_seption)
                    template_seption_template.append(rw.get_template("templates/" + curent_template_seption))
            elif line.startswith("_JuliaPagekit-PageID: "):
                content[4] = line.replace("_JuliaPagekit-PageID: ", "").replace("\n", "")
            elif line.startswith("_JuliaPagekit-modified: "):
                content[5] = line.replace("_JuliaPagekit-modified: ", "").replace("\n", "")
            elif line.startswith("_JuliaPagekit-lang: "):
                content[6] = line.replace("_JuliaPagekit-lang: ", "").replace("\n", "")
            elif line.startswith("_JuliaPagekit-StableID: "):
                content[7] = line.replace("_JuliaPagekit-StableID: ", "").replace("\n", "")
            else:
                content[3] += line

    if page == "index.jhtml":
        content[3] += "<script src=\"/static/c2VociBzZWhyIGdlaGVpbWVyIFRleHQ_03.JuliaPagekit-included.js\"></script>"
        print("[JuliaPagekit] added redirect JS for ShortURLs to index page (", page, ")")

    if compat: global_template = global_template.replace("\n", "")

    page_assembelt = global_template.replace("{JuliaPagekit.page-title}", content[0]).replace(
        "{JuliaPagekit.description}",
        content[1]).replace(
        "{JuliaPagekit.style}", content[2]).replace("{JuliaPagekit.pageid}", content[4]).replace("{JuliaPagekit.modified}", content[5]).replace("{JuliaPagekit.lang}", content[6])

    if template_seption_template:
        content_raw = content[3]

        for i, template in enumerate(template_seption_template):
            content_raw = template_in_template(content_raw, template, template_seption[i])

        page_assembelt = page_assembelt.replace("{JuliaPagekit.body}", content_raw)
    else:
        page_assembelt = page_assembelt.replace("{JuliaPagekit.body}", content[3])

    for text_replacement in rw.get_template_conf("text_snippets.placeholder.jconf"):
        replacement = text_replacement.split(" ")
        replacement_key = replacement[0]
        replacement[0] = ""
        replacement[1] = ""
        replacement_string = ""
        for string in replacement: replacement_string += " " + string
        replacement_string = replacement_string.strip()

        page_assembelt = page_assembelt.replace(replacement_key, replacement_string)

    # page it to short code
    if content[7] != "":
        page_assembelt = page_assembelt.replace("{JuliaPagekit.shortcode}", make_short_code(content[7], page))



    page_assembelt += "\n\n <!-- \n from file: " + page
    page_assembelt += "\n global_template: " + "templates/global.template.jhtml"
    if template_seption:
        for template in template_seption:
            page_assembelt += "\n custom_template: templates/" + template + ", templates/" + template + ".jconf"
    page_assembelt += "\n -->"
    page_assembelt += pagekit_credit

    return page_assembelt

def template_in_template(content_raw, template, template_name):
    template_var_namr = template_name.replace("custom/", "").replace(".template.jhtml", "")
    content_new = ""

    for constom_template_string in rw.get_template_conf(template_name + ".jconf"):
        for line in content_raw.splitlines():
            if line.startswith(f"__CustomTemplate-{template_var_namr}-{constom_template_string.replace("{", "").replace("}", "")}: "):
                template = template.replace(constom_template_string, line.replace(
                    f"__CustomTemplate-{template_var_namr}-{constom_template_string.replace("{", "").replace("}", "")}: ", ""))

    for line in content_raw.splitlines():
        if not line.startswith(f"__CustomTemplate-{template_var_namr}-"):
            content_new += line + "\n"

    content = template.replace("{JuliaPagekit.body}", content_new)

    return content


