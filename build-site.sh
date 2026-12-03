#!/usr/bin/env bash
# 把全书构建成静态网站：public/index.html（单页）+ 图片。参数同 Makefile 的 html，高亮换成 rouge。
set -euo pipefail
cd "$(dirname "$0")"

rm -rf public
mkdir -p public/images

bundle exec asciidoctor \
	-a stylesheet=theme/asciidoctor-clean.custom.css \
	-a source-highlighter=rouge \
	-a '!example-caption' \
	-a sectanchors \
	-o public/index.html \
	book.asciidoc

cp images/*.png public/images/
