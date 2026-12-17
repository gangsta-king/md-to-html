#!/usr/bin/env python3
n = open(input(), "r", encoding="utf-8")

markdown = n.read()

n.close()



# 2. ЭКРАНИРОВАНИЕ HTML-СИМВОЛОВ


def escape_html(text):

    text = text.replace("&", "&amp;")
    text = text.replace("<", "&lt;")
    text = text.replace(">", "&gt;")
    text = text.replace('"', "&quot;")

    return text



# 3. INLINE PARSER


def parse_inline(text):

    result = ""
    i = 0

    while i < len(text):

        # Inline code
        if text[i] == "`":

            end = text.find("`", i + 1)

            if end != -1:
                code = text[i + 1:end]
                result += "<code>" + escape_html(code) + "</code>"
                i = end + 1
                continue

        # Links
        if text[i] == "[":

            middle = text.find("](", i + 1)

            if middle != -1:
                end = text.find(")", middle + 2)

                if end != -1:
                    anchor = text[i + 1:middle]
                    url = text[middle + 2:end]

                    if url:
                        result += '<a href="' + escape_html(url) + '">'
                        result += parse_inline(anchor)
                        result += "</a>"

                        i = end + 1
                        continue

        # Bold
        if text[i:i + 2] == "**":

            end = text.find("**", i + 2)

            if end != -1 and end > i + 2:
                content = text[i + 2:end]

                result += "<strong>"
                result += parse_inline(content)
                result += "</strong>"

                i = end + 2
                continue

        # Italic
        if text[i] == "*" and text[i:i + 2] != "**":

            end = text.find("*", i + 1)

            if end != -1 and end > i + 1:
                content = text[i + 1:end]

                result += "<em>"
                result += parse_inline(content)
                result += "</em>"

                i = end + 1
                continue

        # Ordinary text
        result += escape_html(text[i])
        i += 1

    return result



# 4. BLOCK PARSER


def markdown_to_html(markdown):

    lines = markdown.split("\n")

    result = []

    i = 0

    while i < len(lines):

        line = lines[i].strip()

        # Empty lines
        if line == "":
            i += 1
            continue

        # Headings
        if line.startswith("#"):

            count = 0

            while count < len(line) and line[count] == "#":
                count += 1

            if count <= 6 and count < len(line) and line[count] == " ":

                content = line[count + 1:]

                result.append(
                    "<h" + str(count) + ">" +
                    parse_inline(content) +
                    "</h" + str(count) + ">"
                )
                
                i += 1
                continue

        # Horizontal rule
        if line in ("---", "***", "___"):

            result.append("<hr>")
            i += 1
            continue

        # Code block
        if line.startswith("```"):

            result.append("<pre><code>")
            i += 1

            while i < len(lines) and not lines[i].strip().startswith("```"):

                result.append(escape_html(lines[i]))
                i += 1

            result.append("</code></pre>")

            if i < len(lines):
                i += 1

            continue

        # Unordered list
        if line.startswith("- ") or line.startswith("* "):

            result.append("<ul>")

            while i < len(lines):

                item = lines[i].strip()

                if item.startswith("- ") or item.startswith("* "):

                    content = item[2:]

                    result.append(
                        "<li>" + parse_inline(content) + "</li>"
                    )

                    i += 1

                else:
                    break

            result.append("</ul>")
            continue

        # Ordered list
        if len(line) >= 3 and line[0].isdigit() and line[1:3] == ". ":

            result.append("<ol>")

            while i < len(lines):

                item = lines[i].strip()

                if len(item) >= 3 and item[0].isdigit() and item[1:3] == ". ":

                    result.append(
                        "<li>" + parse_inline(item[3:]) + "</li>"
                    )

                    i += 1

                else:
                    break

            result.append("</ol>")
            continue

        # Blockquote
        if line.startswith("> "):

            quote = []

            while i < len(lines) and lines[i].strip().startswith("> "):

                quote.append(lines[i].strip()[2:])
                i += 1

            result.append(
                "<blockquote><p>" +
                parse_inline(" ".join(quote)) +
                "</p></blockquote>"
            )

            continue


        paragraph = []

        while i < len(lines):

            current = lines[i].strip()

            if current == "":
                break

            if current.startswith("#") or current.startswith("```"):
                break

            if current in ("---", "***", "___"):
                break

            if current.startswith("> "):
                break

            if current.startswith("- ") or current.startswith("* "):
                break

            paragraph.append(current)
            i += 1

        if paragraph:

            result.append(
                "<p>" + parse_inline(" ".join(paragraph)) + "</p>"
            )

    return "\n".join(result)



# 5. CONVERSION


html_result = markdown_to_html(markdown)



# 6. OUTPUT TO CONSOLE


print("========== HTML RESULT ==========")

print('\n<!DOCTYPE html>',"<html lang='en'>\n","<head>","<meta charset='UTF-8'>","<title>Converted Document</title>",'</head>','<body>\n',sep='\n')
print(html_result)
print('\n</body>')


# 7. SAVE HTML FILE


output = open("output_1.html", "w", encoding="utf-8")

output.write(
    "<!DOCTYPE html>\n"
    "<html lang='en'>\n"
    "<head>\n"
    "<meta charset='UTF-8'>\n"
    "<title>Converted Document</title>\n"
    "</head>\n"
    "<body>\n"
    + html_result +
    "\n</body>\n"
    "</html>"
)

output.close()

print("\nHTML file successfully created!")