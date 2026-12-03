---
name: deploy-site
description: 把全书构建成静态网站（build-site.sh → public/），本地预览检查渲染，并部署到 Cloudflare Workers（cosmicpython-zh）。用户说“部署”“发布/更新网站”“上线”“构建看看效果”，或改了表格、块、标题等结构想确认渲染时使用。
---

# 构建、预览与部署网站

线上地址 https://cosmicpython-zh.fushall.workers.dev（`Readme.md` 顶部有链接）。用 Workers 静态资源托管，不用 Pages：CF 官方文档写明新项目用 Workers，静态请求两边都免费。

## 构建

1. `export PATH=/opt/homebrew/opt/ruby/bin:$PATH`（系统 Ruby 2.6 太旧）。
2. 首次或 `Gemfile` 变了：`bundle config set --local path vendor/bundle && bundle install`。
3. `./build-site.sh`，输出 `public/index.html` 和 `public/images/`。
4. 应无 asciidoctor 报错。有报错先分清来源：`git show upstream/master:<文件> > <scratchpad>/x.asciidoc` 单独构建，原书也报就是原书的问题（处理见 `AGENTS.md`），否则是翻译改坏了结构。

## 本地预览

- 在 `public/` 后台起 `python3 -m http.server 8765 --bind 127.0.0.1`，看完关掉。
- 截图用无头 Chrome（Playwright MCP 的浏览器常被别的会话占用）：
  `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --user-data-dir=<scratchpad>/chrome --window-size=1400,1000 --virtual-time-budget=8000 --screenshot=<scratchpad>/shot.png http://127.0.0.1:8765/`
- 带 `#锚点` 的截图是空白的。要看某一章，就把那章单独构建成 `public/_tmp.html`（参数同 `build-site.sh`）再截图，看完删掉。

## 部署（用户要求时）

1. `npx -y wrangler@4 whoami`，确认是 fushall 的账号（凭据在用户目录，不进仓库）。不是就停下问用户。
2. 在仓库根目录 `npx -y wrangler@4 deploy`（读 `wrangler.jsonc`）。
3. `curl` 检查首页和一张图片都返回 200。

注意：
- 不要用 `wrangler pages ...`：新版会自动转成 Workers 部署并直接上线，还会改写 `wrangler.jsonc` 和 `.gitignore`。
- `wrangler.jsonc` 里不写 `account_id`。
- 命令被中断或报错后，先用 CF MCP 或 wrangler 查线上实际状态，不要假设它没执行。
