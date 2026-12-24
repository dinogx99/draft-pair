# Draft Pair

Find the folder where each PDF belongs by matching it to a Word draft.

## Quick start

Use Python 3.11+ in a fresh virtual environment. Run these commands from the project directory.

~~~sh
python main.py ./exports
~~~

Place a PDF such as **Spring-Guide.pdf** in exports and a draft such as **spring_guide.docx** in exports/books. The preview points to exports/books/Spring-Guide.pdf.

Run **python main.py ./exports --copy** to copy the matches. Originals stay in place. Existing destinations and ambiguous matches are skipped.

Only immediate subfolders are searched. Matching ignores case, spaces, dashes, underscores and periods. Use lowercase file extensions on case-sensitive systems. File contents are never used for matching. Review the preview for unrelated names that collapse to the same spelling.
