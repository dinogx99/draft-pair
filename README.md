# <img src="assets/readme/icon.svg" width="36" alt="Draft Pair icon"> Draft Pair

Find the right folder for each exported PDF by looking for the matching Word draft one level below it.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/readme/hero.svg">
  <img src="assets/readme/hero.gif" width="100%" alt="Spring-Guide.pdf matches a differently punctuated Word filename in books.">
</picture>

## Follow one match

~~~text
exports/
├── Spring-Guide.pdf
└── books/
    └── spring_guide.docx
~~~

Both names reduce to `springguide`. The proposed destination is `exports/books/Spring-Guide.pdf`.

## Check the plan

Run with Python 3.11+ from this directory. Previewing leaves the folders untouched.

~~~sh
python main.py ./exports
~~~

Review the names, then opt into copying.

~~~sh
python main.py ./exports --copy
~~~

| Situation | Result |
| --- | --- |
| One matching folder | Copy the PDF and retain the original |
| Zero or multiple matching folders | Skip the file |
| Destination already exists | Keep the existing file |

Only immediate subfolders are searched. Case, spaces, dashes, underscores and periods are ignored. Use lowercase extensions on case-sensitive systems. The tool compares names only, so check unrelated titles that could reduce to the same spelling.

[Static banner](assets/readme/hero.svg)
