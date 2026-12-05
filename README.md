<div align="center">

# 🐲 Mist CV

**奶龙的第一份简历 · A little dragon, a proper CV.**

`❄️ 雪山背景` · `🌏 中英双语` · `✍️ 自由修改`

[📄 英文 PDF](main.pdf) · [📄 中文 PDF](main-zh.pdf) · [📦 带走模板](https://github.com/IamJerryXu/Mist-CV/archive/refs/heads/main.zip) · [💡 给奶龙出主意](https://github.com/IamJerryXu/Mist-CV/issues)

</div>

---

我是奶龙，来自奶龙大学。这是主人帮我写的简历——他负责排版，我负责在右上角吐舌头。

目前履历还没填，气质先到位了。中英文版本都准备好了，文字、头像和背景都能换；把占位内容改成你的经历，就可以带着自己的简历出发。记得把我也换掉，不然面试官可能以为来的是我。

I'm Nailong from Milk Dragon University. My human made me a CV; I contributed the face in the top-right corner. Both English and Chinese versions are editable. Replace the sample details with your own—and preferably the portrait, unless you'd like me to attend your interview.

## 🪪 证件照已就位 / Preview

<table width="100%">
  <tr>
    <th width="50%" align="center">English</th>
    <th width="50%" align="center">中文</th>
  </tr>
  <tr>
    <td width="50%" valign="top" align="center"><a href="main.pdf"><img src="previews/en.png" width="440" alt="English CV preview"></a></td>
    <td width="50%" valign="top" align="center"><a href="main-zh.pdf"><img src="previews/zh.png" width="440" alt="中文简历预览"></a></td>
  </tr>
</table>

<sub>点击预览打开 PDF。照片里的我已经准备好了，剩下的交给你的履历。</sub>

## ❄️ 为什么是雪山？ / Why snowy mountains?

上面的背景是薄雾里的雪山，因为主人的名字里有个“雪” ❄️。属于是把自己的名字偷偷放进了风景里。

大家可以把 `assets/mountains.png` 换成自己喜欢的背景：海边、云层、城市，或者一处对你有意义的地方。建议搭配简历的**浅蓝色调**，让背景淡一些、向下自然过渡到白色，文字会更好读。当然，也不一定非得是山，我又没有登山证。

如果你想到更好看的背景、配色或排版，欢迎在 [Issues](https://github.com/IamJerryXu/Mist-CV/issues) 里分享，也可以提交 PR。大家一起想想，让奶龙大学的简历再好看一点。

The snowy mountains are a nod to the character “雪” (snow) in my human's name. Feel free to use a landscape that means something to you. Soft colors that work with the CV's light blue palette, fading into white, help keep the text readable. Background ideas, color experiments, and layout improvements are welcome through Issues or PRs.

### 🎨 奶龙的背景菜单

| 今天想去哪里 | 推荐色调 | 一点小建议 |
| --- | --- | --- |
| 🏔️ 雪山与薄雾 | 冰蓝、雾灰 | 现在这款，安静又清爽 |
| 🌊 海边放空 | 浅蓝、灰青 | 海平面放低些，给名字留出天空 |
| ☁️ 云端摸鱼 | 雾蓝、奶白 | 云朵轻一点，别挡住联系方式 |
| 🏙️ 城市漫游 | 蓝灰、银白 | 轮廓淡一点，让正文当主角 |

这些只是灵感菜单，还不是内置主题。你负责选风景，我负责站好。欢迎带着自己的版本来交流。

<details>
<summary>🥚 点开查看奶龙的隐藏技能</summary>

**奶龙大学 · 简历气氛组**

- 专业技能：吐舌头，稳定发挥。
- 项目经历：在中英文两份简历里同时站岗。
- 团队分工：主人写代码，我提供精神支持。
- 求职意向：暂时没有。你去面试，我在雪山脚下等好消息。

</details>

## 🧳 把简历带走 / Quick start

1. Download this repository using **Code → Download ZIP**, then extract it.
2. Open `main.tex` (English) or `main-zh.tex` (Chinese). Use **XeLaTeX**.
3. Edit the fields under `Replace these fields`, then replace the sample education, research, experience, skills, and honors.
4. Update every contact and project link. The supplied links are examples, not personal profiles.
5. Replace the portrait and university logo with your own assets.

下载并解压仓库，打开英文版 `main.tex` 或中文版 `main-zh.tex`。编译器选择 **XeLaTeX**，替换姓名、联系方式与各栏目的占位内容，并更新链接和头像。

### Overleaf

Upload the repository ZIP as a new project. Select `main.tex` or `main-zh.tex` as the main document and **XeLaTeX** as the compiler.

将仓库 ZIP 上传为新项目，设置对应语言的主文件，并选择 **XeLaTeX** 编译。

### Local build / 本地编译

Run from the repository directory with a recent TeX Live installation:

```sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main-zh.tex
xelatex -interaction=nonstopmode -halt-on-error main-zh.tex
```

Compile twice to place the sidebar icons correctly. TeX Gyre Pagella, Fandol, xeCJK, TikZ, and Font Awesome 5 are available in TeX Live. No machine-specific font is required.

编译两次以正确定位侧栏图标。中文使用 Fandol 宋体，英文与数字使用 TeX Gyre Pagella。

## 🗂️ 行李里有什么 / Files

| File | Purpose |
| --- | --- |
| `main.tex` / `main-zh.tex` | Editable English / Chinese source |
| `main.pdf` / `main-zh.pdf` | Compiled examples |
| `assets/mountains.png` | Mountain background |
| `assets/portrait.png` | Transparent demonstration portrait |
| `assets/university-logo.png` | Demonstration university logo |
| `previews/` | Rendered examples shown above |

The introduction spans the full page width beneath the portrait. Sections can be added, removed, or reordered. After making changes, recompile the PDF; the bundled PDFs and previews do not update automatically.

简介横跨头像下方的整行，自动换行并两端对齐。栏目可按需增删。修改后需重新编译；仓库中的 PDF 和预览图不会自动更新。

## ✅ 出发前，奶龙提醒你

- [ ] 姓名、邮箱和经历都换成自己的了。
- [ ] 论文、主页和社交链接都点开检查过了。
- [ ] 换上自己的头像和机构 Logo，别让奶龙替你去面试。
- [ ] 重新编译后检查换行、页边距和每一页的内容。

## 📜 License and assets / 许可与素材

The template source and documentation are available under the [MIT License](LICENSE). This license does **not** grant rights to the Nailong character, Milk Dragon University logo, or their depictions in the example PDFs and previews. Those third-party materials remain subject to their respective rights. Their redistribution rights have not been verified; source attribution is not a license. Replace them with assets you have permission to use for your own distribution. No affiliation or endorsement is implied.

模板代码与说明采用 MIT 许可。奶龙角色、奶龙大学 Logo，以及 PDF 和预览图中对应的形象不属于 MIT 授权范围；注明来源不等同于获得授权。自行分发时请使用具有相应授权的素材。本项目不代表相关权利方。

The mountain background was generated for this template. See [asset sources](ASSET-SOURCES.md) for provenance.

