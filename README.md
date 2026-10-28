# zaur.cn

Zaur 的个人主页。纯静态单页，Vue 3 + 原生 CSS，无构建步骤。

基于 [quietseek/home](https://github.com/quietseek/home)（MIT）改造：去掉了「工作经历」板块，Vue 改为本地引入，其余文案全部替换。

## 本地预览

```bash
npm run dev      # 起在 http://localhost:3000
```

直接用 `python3 -m http.server 3000` 也行，本质就是个静态目录。

## 改内容

**所有内容都在 `index.html` 里**，分成两部分：

1. `<head>` 里的 title / description / og 标签 —— SEO 和分享卡片
2. 底部 `<script>` 里的配置对象 —— 页面上的全部文字

| 配置对象 | 管什么 |
| --- | --- |
| `site` | 站点名、slogan |
| `navLinks` | 顶部导航 |
| `profile` | 头像、名字、一句话职位、简介 |
| `socialLinks` | 社交链接（图标名见 [Remix Icon](https://remixicon.com/)） |
| `about` | 关于我的文案 + 卡片 |
| `skills` | 技术栈分组和熟练度 |
| `projects` | 项目卡片 |
| `stats` | 中间那排统计数字 |
| `resourceLinks` | 底部的资源卡片 |

改完刷新就能看到，不需要构建。

头像是 `static/img/avatar.png`（512×512，白底已抠成透明）。要换的话，把源图丢到 `_assets/avatar-src.jpg`，跑 `python3 _assets/make_avatar.py` 会自动裁掉白边并生成透明 PNG。

微信号那一项设了 `copy: 'Zaurac'`，点击图标会复制到剪贴板并弹提示，不会跳转。

## 部署到 Cloudflare Pages

1. 把这个仓库推到你自己的 GitHub
2. Cloudflare 控制台 → **Workers & Pages** → **Create** → **Pages** → **Connect to Git**
3. 选中仓库，构建配置这样填：

   | 字段 | 值 |
   | --- | --- |
   | Framework preset | None |
   | Build command | （留空） |
   | Build output directory | `/` |

4. **Save and Deploy** —— 完成后会拿到一个 `xxx.pages.dev` 的临时地址
5. 进项目 → **Custom domains** → 填 `zaur.cn`

   域名已经在 Cloudflare 上，DNS 记录和 SSL 证书会自动配好，不用手动加记录。

之后每次 `git push` 大约 30 秒自动上线。

想连 www 一起用，再加一条 `www.zaur.cn`，然后在 Cloudflare 的 **Rules → Redirect Rules** 里把 www 301 到根域名。

## 说明

- 顶部的一句话和中间的古诗词来自 `v1.hitokoto.cn` 和 `jinrishici`，访客数来自 `busuanzi`，都是第三方接口，加载慢也不影响页面显示（有兜底文案）。不需要的话把 `index.html` 里对应的 `fetch` 和 `<section>` 删掉即可。
- 图标字体 Remix Icon 走 jsDelivr CDN。想彻底去掉外部依赖，把 CSS 和字体下载到 `static/` 下再改 `<head>` 的引用。
- 没有备案，走的是 Cloudflare 的境外节点，国内访问速度会有波动。

## License

[MIT](LICENSE) — 基于 [quietseek/home](https://github.com/quietseek/home) 改造。
