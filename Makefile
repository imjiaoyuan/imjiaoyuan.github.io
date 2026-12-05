.PHONY: serve preview build pangu new help

serve:
	@python src/cli.py -s

preview:
	@python src/cli.py -s -D

build:
	@python src/cli.py -d

pangu:
	@python src/cli.py -f

new:
	@python src/cli.py -n $(NAME)

help:
	@echo "make serve    build + live-reload dev server"
	@echo "make preview  same, but includes drafts"
	@echo "make build    build static site into public/"
	@echo "make new NAME=2026-04-18-my-post    create a new draft post"
	@echo "make pangu    format all content in-place"
