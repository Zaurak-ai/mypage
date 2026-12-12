# zaur.cn

[English](README.en.md) | 简体中文

Zaurak 的个人主页。纯静态单页，Vue 3 + 原生 CSS，无构建步骤。

基于 [quietseek/home](https://github.com/quietseek/home)（MIT）改造：Vue 与 Remix Icon 均改为本地引入（无 CDN 依赖），恢复「教育经历」板块，联系方式改为点击弹出可复制文本框，其余文案全部替换。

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
| `navLinks` | 顶部导航（英文，文案与对应区块的小标题逐字一致：`About Me` / `Education` / `Skills` / `Research` / `Connect`） |
| `profile` | 头像、名字、一句话职位、简介 |
| `socialLinks` | 社交链接（图标名见 [Remix Icon](https://remixicon.com/)；**新增图标后要重跑子集脚本**） |
| `about` | 关于我的文案 + 卡片 |
| `experience` | 教育时间线（`major` / `gpa` 会渲染成徽标，绩点只在此处展示） |
| `skills` | 技能分组，按「构建 → 检测 → 平台 → 计算」排序，含序号、定位说明与技能标签（`items` 为字符串数组，不做量化评级） |
| `projects` | 项目卡片 |
| `stats` | 统计数字（与 Education 不重复；访客数为按日期计算的伪计数，见下方说明）。区块位于 `How Discovery Happens` 与 `Resources` 之间 |
| `resourceLinks` | 底部的资源卡片 |
| `quotes` | 「How Discovery Happens」区块的 5 条英文引言（英文原句 + 作者），位于 Resources 之前，每 8 秒轮换 |

改完刷新就能看到，不需要构建。

**新增或删除图标时**（在 `index.html` 里增删 `ri-xxx`）必须重跑一次子集脚本，否则新图标不会显示、或留下多余字形：

```bash
python3 _assets/subset_icons.py     # 需要 fonttools + brotli
```

它会扫描 `index.html` 用到的图标类，从 `_assets/remixicon-src/` 的完整素材裁出对应字形，重新生成 `static/css/remixicon.css` 与 `static/fonts/remixicon.woff2|woff`（合计约 8KB）。完整版 453KB 只作为本地素材保存，页面不会加载它。

其它需要手动维护的文件：

| 文件 / 位置 | 用途 | 何时更新 |
| --- | --- | --- |
| `static/img/og-image.png` | 1200×630 分享卡片图 | 换头像或改 slogan 时重新生成 |
| `static/img/favicon.png` | 64×64 标签图标 | 换头像时 |
| `sitemap.xml` / `robots.txt` | 搜索收录 | 新增页面时 |
| `static/img/bimi-logo.svg` | BIMI logo（SVG Tiny PS，256×256，由头像矢量化生成） | 换头像时重新生成；**必须保持公开可读**，BIMI 记录 `default._bimi` 指向它 |
| `47385860c99e919998eb9048d164da5a.txt` | 微信站长验证（域名所有权） | **不要删、不要加进 `_redirects` 拦截列表**：微信可能定期复查，文件消失会失去认证、链接重新出现风险提示 |
| `404.html` | 自定义 404 页 | **不要删**：Pages 检测到根目录没有 `404.html` 会把项目当 SPA，所有不存在的路径都回首页 200（软 404 / 重复内容） |
| 页脚 `Updated 2026.11` | 最后更新时间 | 每次改内容后 |
| `index.html` 中的 JSON-LD | Person 结构化身份数据 | 机构或研究方向变动时 |
| `static/css/index.css` 的 `font-family` | 系统字体栈 | 想改用嵌入式字体时（注意许可与体积） |
| `index.html` 里 `index.css?v=` 的查询参数 | CSS 缓存刷新 | **每次改完 `index.css` 都要递增**，否则访客浏览器可能继续用旧样式 |
| `index.html` 里的 `VISITOR_EPOCH_DAY` | 伪访客计数起始日 | 想把计数归零或换起点时修改（改完当天即为 0） |
| `_headers` | Cloudflare Pages 安全响应头（CSP / X-Frame-Options / Permissions-Policy / COOP / CORP + `*.pages.dev` noindex） | 只在 Pages 部署后生效，本地预览无效；**改 CSP 前必须先做 meta CSP 预检** |
| `_redirects` | 把 `/_assets/*` 与平台配置 301 回首页 | 新增不想公开的根目录文件时 |
| Cloudflare 控制台 → 安全性 → 设置 → **电子邮件地址混淆** | 必须保持**关闭** | 开启会把 `.no-js-fallback` 里的 `mailto:` 改成 `[email protected]` 占位符，还原依赖注入的 `email-decode.min.js`，禁用 JS 的用户将看不到联系方式；主页面邮箱本就在内联脚本里明文，关闭不降低安全性 |

头像是 `static/img/avatar.png`（512×512，白底已抠成透明）。要换的话，把源图丢到 `_assets/avatar-src.jpg`，跑 `python3 _assets/make_avatar.py` 会自动裁掉白边并生成透明 PNG。

`socialLinks` 中带 `popup` 的项（主邮箱、备用邮箱、微信）点击后**不会**直接跳转，而是弹出一个小文本框显示地址或号码：点「复制」写入剪贴板，邮箱额外提供「写邮件」入口（mailto）。点外部、按 Esc、滚动或缩放窗口都会自动关闭。不带 `popup` 的外链项（GitHub）保持直接跳转。

邮箱与微信号只需改 `socialLinks` 里对应的 `popup.value` 和 `popup.mailto`。

## 隐私约定（公开主页，务必遵守）

本仓库会部署为公开可访问的站点。显示名统一使用化名 `Zaurak`，当前不展示真实姓名。更新内容时，以下字段**不要**写入 `index.html`：

- 真实姓名、性别、年龄、政治面貌、籍贯/常住地、身份证号、手机号、家庭地址、私人邮箱
- 语言考试分数、具体课程分数与学分（绩点按 `experience` 中的 `gpa` 字段展示，不写具体课程成绩）
- 导师与课题组成员姓名、实验室门牌、公众号发文等可反查身份的信息（**例外**：用户明确授权在 `experience` 中保留「班长兼副团支书」这一学生职务，勿自行删除）
- 未发表课题的具体机制、实验路线、构建体/细胞系名称、专利号、产量数值、模型指标
- 志愿服务时长等与个人身份无关的冗余细节

允许写入：学校与学院、学位与起止时间、公开荣誉与奖学金、已发表论文的期刊/年份/作者位次（不写完整标题）、研究方向的**一句话概括**、技能类别。

`projects` 里每张研究卡片保持一句话，不含实验细节；`skills` 以标签平铺技能名，不含等级或百分比等量化评级。

## 部署到 Cloudflare Pages

仓库为 `Zaurak-ai/mypage`（公开）。确保本地改动已推送后：

1. Cloudflare 控制台 → **Workers & Pages** → **Create application** → **Pages** → **Connect to Git**
2. 选 GitHub 并授权。这一步装的是 **Cloudflare Pages 的 GitHub App**（与 WorkBuddy 无关）；授权范围选 *Only select repositories* → 勾 `Zaurak-ai/mypage`，然后 **Install & Authorize** → **Begin setup**。公开和私有仓库均受支持。
3. 选中仓库，构建配置这样填：

   | 字段 | 值 | 说明 |
   | --- | --- | --- |
   | 项目名称 | 随意（`mypage` 即可） | 只决定临时域名 `<项目名>-xxx.pages.dev`，不影响最终 `zaur.cn` |
   | Production branch / 生产分支 | `main` | |
   | Framework preset / 框架预设 | **无 / None** | 选 Vue 会去跑 `npm run build`，本项目没有该脚本 |
   | Build command / 构建命令 | **留空** | 无构建步骤。官方 Git integration 文档明确允许留空；若部署日志报构建失败，再回来填 `exit 0`（官方另一处写法，等价） |
   | Build output directory / 构建输出目录 | **留空** | 界面左侧已显示 `/` 固定前缀，输入框留空即代表仓库根目录；**不要手填 `/`**，否则会变成 `//`。旧版界面若是普通输入框，填 `/` 或留空都表示根目录 |
   | 根目录（高级）/ 环境变量（高级） | 保持折叠、不填 | |

   仓库里虽有 `package.json`，但没有 build 脚本也没有 lockfile，不会触发依赖安装；留空构建命令时 Cloudflare 会直接上传根目录内容。

   > ⚠️ 输出目录指向仓库根目录意味着**整个仓库根目录会被当作网站根目录上传**，`README.md`、`LICENSE`、`NOTICE`、`package.json`、`_assets/` 都会成为公开 URL（如 `zaur.cn/README.md`）。目前仓库内无敏感信息，但以后不要把私密文件放进仓库根目录。

4. **Save and Deploy** —— 约 1 分钟后会拿到 `<项目名>.pages.dev` 临时地址。**先打开这个地址确认页面正常**，再绑域名。
5. 进项目 → **Custom domains** → **Set up a domain** → 填 `zaur.cn` → Continue。

   `zaur.cn` 已是同一 Cloudflare 账号下的 zone（NS 已指向 Cloudflare），Cloudflare 会自动创建 CNAME 记录（裸域走 CNAME flattening）并签发证书，**不用手动加记录**。

   > ⚠️ 不要反过来先去 DNS 里手动加 CNAME 指向 `*.pages.dev` —— 官方明确说明：未先在 Pages 里关联域名就手动加记录，会导致 **522 错误**。另外，若 `zaur.cn` 已有旧的 A/CNAME 记录，先到 DNS Records 里删掉再绑。

   证书签发可能要几分钟；SSL/TLS 加密模式建议 **Full (strict)**，用 Flexible 可能出现重定向循环。

之后每次 `git push` 约 30 秒自动上线。想连 www 一起用，再加一条 `www.zaur.cn`，然后在 Cloudflare 的 **Rules → Redirect Rules** 里把 www 301 到根域名。

## 说明

- **Vue 版本**：`static/js/vue.global.prod.js` 为 Vue **3.5.45**（global 生产版，2026-11-05 发布），随仓库手动提交。`package.json` 不含 `vue` 依赖，也没有 lockfile，因此**不会自动升级**；升级时从 `https://unpkg.com/vue@<版本>/dist/vue.global.prod.js` 下载并替换该文件，同时同步更新 `THIRD-PARTY-LICENSES.md` 中的版本号。
- **零外部请求**：一言、今日诗词、不蒜子等第三方接口均已移除。引言为 `quotes` 中 5 条本地英文语录（内容由站点所有者指定：Albert Szent-Györgyi、Albert Einstein ×2、Niels Bohr、Richard Feynman），区块标题为 `How Discovery Happens`，每 8 秒轮换，页面只显示英文原句与作者，不含译句和出处行。**访客数是伪计数**：以 `VISITOR_EPOCH_DAY`（2026-11-05，第 0 天）为基准，按北京时间每跨一个日历日 +1，所有访客看到同一个值。纯 `Date.now()` 计算，不用 localStorage、不发请求、不采集真实访问；`onMounted` 里每分钟重算，页面开着跨零点也会自动更新。想换起始日，改 `index.html` 里的 `Date.UTC(2026, 10, 5)` 即可（月份从 0 起算）。
- **图标字体子集化**：只保留 `index.html` 实际用到的 25 个字形，CSS 从 120KB 降到 1.7KB、字体从 333KB 降到约 6KB，完全本地加载、不请求 jsDelivr。完整素材存于 `_assets/remixicon-src/`，生成方式见上文。
- **字体策略**：正文使用系统字体栈（Mac 苹方 / Windows 微软雅黑 / Linux 思源黑体），零下载、无许可风险；品牌名、序号等少量位置保留等宽字体。没有嵌入任何中文字体文件 —— HarmonyOS Sans 等虽免费商用，但其许可禁止修改、完整文件达 4MB，会抵消性能优化，故不采用。
- **渐进增强与降级**：`#app` 带 `v-cloak`，Vue 挂载前由 `<head>` 内联的 `[v-cloak]{display:none}` 隐藏未编译模板，杜绝打开时闪现 `{{ }}` 原始值；这段时间显示极简的 `.boot-screen`（品牌名），挂载成功后由脚本移除。Vue 文件用 `<link rel="preload">` 提前下载以缩短等待。入场动画只在 `<head>` 判定 `IntersectionObserver` 可用且未要求减少动效时启用（`.motion-ready`）。禁用 JavaScript、Vue 文件加载失败或初始化抛异常时，会隐藏 `#app`、移除加载占位并显示 `.no-js-fallback` 中的静态简介与联系方式。
- **无障碍**：装饰性图标标记 `aria-hidden`，社交图标有 `aria-label`，英文引言标 `lang="en"`，复制按钮 `aria-live="polite"`，外链带 `rel="noopener noreferrer"`；`.skip-link` 让键盘用户直接跳到 `#main-content`，联系弹窗有 Escape 关闭、关闭后焦点回到触发元素、Tab 在 `role="dialog"` 内循环（焦点陷阱）；支持 `prefers-reduced-motion`（跳过粒子、打字机与引言轮换）。窄屏导航改为紧凑换行，不再隐藏。
- **分享、搜索与打印**：`og:image` 为专用 1200×630 图、`favicon` 为 64×64；OG 与 `twitter:title/description/image` 分享标签齐全（X 本可回退 OG，显式声明更稳妥），`index.html` 内含 Person 结构化数据，`sitemap.xml` / `robots.txt` 供搜索引擎收录。锚点跳转加了 `scroll-margin-top`，不会被固定导航遮住。`@media print` 会切成白底黑字、隐藏粒子与导航、把标题固定为 `Zaurak`、补上联系方式与外链地址。
- **收录策略**：只希望 Google / Bing 检索，国内搜索引擎不收录。线上 `robots.txt` 是**两段拼接**——Cloudflare 在开头注入「# BEGIN/END Cloudflare Managed Content」托管段（`Content-Signal: search=yes,ai-train=no` 及 `Baiduspider` / `PetalBot` / `Bytespider` / `GPTBot` 等 AI 爬虫的 `Disallow: /`），仓库里的 `robots.txt` 内容被原样追加在后面，负责补齐托管段漏掉的 `Sogou` / `360Spider` / `YisouSpider` / `Sosospider` / `ToutiaoSpider` 等国内爬虫。`Googlebot` / `Bingbot` / 社交分享预览爬虫不单独列组，走末尾的 `User-agent: * / Allow: /`。**不要把通配组改成 `Disallow: /`**（会连 Google、Bing 和分享卡片预览一起挡掉），也不要删掉本地文件（国内爬虫会重新被放行）。注意 robots.txt 只阻止抓取，若某个页面已被收录，需要改用按 UA 下发的 `X-Robots-Tag: noindex` 才能移除——它与 `Disallow` 二选一，不能同时用于同一爬虫。根目录的 `404.html` 同时承担 SEO 作用：Pages 在没有该文件时会把项目判为 SPA，任何不存在的路径都返回首页 200，制造软 404 与重复内容；加上它之后返回正确的 404，页面自带 `noindex, nofollow`。站点导航全是 `#锚点`，没有前端路径路由，因此不受影响。
- **安全响应头与访问控制**：根目录的 `_headers` 由 Cloudflare Pages 解析（文件本身不会被公开），下发 CSP、`X-Frame-Options: DENY`、`Permissions-Policy`、COOP / CORP，并给 `*.pages.dev` 加 `X-Robots-Tag: noindex`。CSP 必须保留 `'unsafe-inline'`（页面有 2 个内联 `<script>` 与 2 个内联 `<style>`）和 `'unsafe-eval'`（Vue 的 global build 含运行时模板编译器，会调用 `new Function`）；**去掉任一都会整页白屏**，改策略前请用等价的 `<meta http-equiv="Content-Security-Policy">` 在本地预检。因此 CSP 的收益集中在 `default-src` / `connect-src` / `frame-ancestors` / `object-src` / `base-uri` / `form-action`，XSS 防护则依赖站点本身无用户输入。`_redirects` 把纯开发素材与平台配置 301 回首页；`LICENSE` / `NOTICE` / `THIRD-PARTY-LICENSES.md` / `README.md` / `sitemap.xml` / `robots.txt` 保持公开（合规与搜索收录需要）。**这两个文件只在 Cloudflare Pages 生效**，本地 `python3 -m http.server` 不会解析。
- **性能**：移动端粒子数减半并关闭 `shadowBlur`，桌面观感完全不变；`prefers-reduced-motion` 下所有动画依旧关闭。
- 没有备案，走的是 Cloudflare 的境外节点，国内访问速度会有波动。

## License

本项目采用 [Apache License 2.0](LICENSE)，版权与归属声明见 [NOTICE](NOTICE)。

页面骨架源自 [quietseek/home](https://github.com/quietseek/home)（MIT）。MIT 允许再许可，但要求保留原始版权声明与许可文本，因此全文保留在 [THIRD-PARTY-LICENSES.md](THIRD-PARTY-LICENSES.md)。Remix Icon v3.5.0 同样采用 Apache-2.0，与本项目主协议一致。
