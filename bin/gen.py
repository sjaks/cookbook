#!/usr/bin/env python3

from __future__ import annotations

import html
import re
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent.parent
RECIPE_SOURCE_DIR = ROOT_DIR / "recipe" / "src"
RECIPE_OUTPUT_DIR = ROOT_DIR / "recipe"
README_PATH = ROOT_DIR / "README.md"
INDEX_PATH = ROOT_DIR / "index.html"
BASE_URL = "https://sjaks.iki.fi/cookbook"
COOKBOOK_PATH = "/cookbook/"


def load_recipe(recipe_path: Path) -> tuple[str, str]:
	content = recipe_path.read_text(encoding="utf-8")
	lines = content.splitlines()

	if not lines:
		raise ValueError(f"Recipe file is empty: {recipe_path}")

	first_line = lines[0].strip()
	if not first_line.startswith("#"):
		raise ValueError(
			f"First line must be a markdown heading in file: {recipe_path}"
		)

	title = first_line.lstrip("#").strip()
	return title, "\n".join(lines[1:])


def load_recipes() -> list[tuple[Path, str, str]]:
	recipes: list[tuple[Path, str, str]] = []

	for recipe_path in RECIPE_SOURCE_DIR.glob("*.md"):
		title, body = load_recipe(recipe_path)
		recipes.append((recipe_path, title, body))

	return sorted(recipes, key=lambda item: item[1].casefold())


def render_markdown(markdown: str) -> str:
	output: list[str] = []
	paragraph_lines: list[str] = []
	list_tag: str | None = None

	def close_paragraph() -> None:
		if not paragraph_lines:
			return

		paragraph = ""
		previous_line_break = False
		for line in paragraph_lines:
			if paragraph and not previous_line_break:
				paragraph += " "
			paragraph += html.escape(line.strip())
			previous_line_break = line.endswith("  ")
			if previous_line_break:
				paragraph += "<br>"

		output.append(f"<p>{paragraph}</p>")
		paragraph_lines.clear()

	def close_list() -> None:
		nonlocal list_tag
		if list_tag:
			output.append(f"</{list_tag}>")
			list_tag = None

	for line in markdown.splitlines():
		stripped_line = line.strip()

		if not stripped_line:
			close_paragraph()
			close_list()
			continue

		heading = re.match(r"^(#{1,6})\s+(.+?)\s*#*$", stripped_line)
		if heading:
			close_paragraph()
			close_list()
			level = len(heading.group(1))
			output.append(
				f"<h{level}>{html.escape(heading.group(2))}</h{level}>"
			)
			continue

		unordered_item = re.match(r"^[-*+]\s+(.+)$", stripped_line)
		ordered_item = re.match(r"^\d+[.)]\s+(.+)$", stripped_line)
		item = unordered_item or ordered_item
		if item:
			close_paragraph()
			expected_list_tag = "ul" if unordered_item else "ol"
			if list_tag != expected_list_tag:
				close_list()
				output.append(f"<{expected_list_tag}>")
				list_tag = expected_list_tag
			output.append(f"<li>{html.escape(item.group(1))}</li>")
			continue

		close_list()
		paragraph_lines.append(line)

	close_paragraph()
	close_list()
	return "\n".join(output)


def page_shell(page_title: str, content: str) -> str:
	return f"""<!DOCTYPE html>
<html lang="en">
    <head>
        <meta charset="UTF-8">
        <link rel="stylesheet" href="/assets/styles/main.css">
        <link rel="stylesheet" href="/cookbook/styles.css">
        <link rel="icon" href="/assets/icons/favicon.ico" type="image/png">
        <meta name="theme-color" content="#fffdf1">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{html.escape(page_title)} | Sami Jakonen</title>
    </head>
    <body>
        <div class="wrapper">
            <div class="heading">
                <div class="logo-wrapper">
                    <img alt="Logo" src="/assets/icons/cabba.jpeg">
                </div>
                <h1>Sami Jakonen</h1>
                <h2>Recipes</h2>
            </div>
            <nav class="menu" aria-label="Main menu">
                <div class="item">
                    <a id="home" href="/">Home</a>
                </div>
                <div class="item active">
                    <a id="cookbook" href="{COOKBOOK_PATH}" aria-current="page">Recipes</a>
                </div>
            </nav>
            <div class="content">
                <main id="main-content">
{content}
                </main>
            </div>
            <footer>
                <a href="https://512kb.club/">
                    <img height="26" src="/assets/banners/green-team.gif" alt="Green team">
                </a>
                <a href="https://iki.fi/">
                    <img height="28" src="/assets/banners/iki.gif" alt="IKI ry">
                </a>
                <a href="https://validator.w3.org/check/referer">
                    <img height="27" src="/assets/banners/valid-html401-blue.png" alt="Valid">
                </a>
            </footer>
        </div>
    </body>
</html>
"""


def build_index_page(recipes: list[tuple[Path, str, str]]) -> str:
	items = "\n".join(
		f'                    <li><a href="/cookbook/recipe/{recipe_path.stem}">'
		f"{html.escape(title)}</a></li>"
		for recipe_path, title, _ in recipes
	)
	content = f"""                    <h1>Recipes</h1>
                    <ul>
{items}
                    </ul>"""
	return page_shell("Recipes", content)


def build_recipe_page(title: str, markdown: str) -> str:
	content = (
		'                    <article class="recipe">\n'
		f"                        <h1>{html.escape(title)}</h1>\n"
		f"{render_markdown(markdown)}\n"
		"                    </article>"
	)
	return page_shell(title, content)


def build_readme(recipes: list[tuple[Path, str, str]]) -> str:
	recipe_links = "\n".join(
		f"- [{title}]({BASE_URL}/recipe/{recipe_path.stem})"
		for recipe_path, title, _ in recipes
	)
	return (
		"Run `python3 bin/gen.py` to regenerate the HTML pages and this list.\n\n"
		f"{recipe_links}\n"
	)


def main() -> None:
	recipes = load_recipes()
	README_PATH.write_text(build_readme(recipes), encoding="utf-8")
	INDEX_PATH.write_text(build_index_page(recipes), encoding="utf-8")

	for recipe_path, title, body in recipes:
		output_path = RECIPE_OUTPUT_DIR / recipe_path.stem / "index.html"
		output_path.parent.mkdir(parents=True, exist_ok=True)
		output_path.write_text(build_recipe_page(title, body), encoding="utf-8")


if __name__ == "__main__":
	main()
