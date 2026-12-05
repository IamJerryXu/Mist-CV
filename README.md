# Mist CV

[英文 PDF](main.pdf) · [中文 PDF](main-zh.pdf) · [下载模板](https://github.com/IamJerryXu/Mist-CV/archive/refs/heads/main.zip)

<img src="assets/portrait.png" height="42" alt="奶龙"> 我是奶龙，这是主人给我准备的中英文简历。🤪

我来自奶龙大学。这里的内容都是示例，大家可以把文字、头像和学校 Logo 换成自己的。

I'm Nailong. My owner put together my CV in English and Chinese. All I had to do was look employable. Replace the sample details with your own.

## 预览 / Preview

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

点击图片可以查看 PDF。

## 为什么是雪山？ / Why snowy mountains?

背景选了雪山，因为主人的名字里有个“雪” ❄️。大家也可以换成自己喜欢的背景，和简历的浅蓝色调搭一点就好。背景别太深，下面渐渐淡到白色，正文会清楚些。

有好看的背景或其他排版想法，欢迎在 [Issues](https://github.com/IamJerryXu/Mist-CV/issues) 里聊聊，也可以直接提 PR，大家一起改。

The snowy mountains are there because my owner's name includes “雪” (snow). You can use a different background; pale blues and a fade to white work well with the layout. Feel free to share ideas in Issues or send a PR.

---

## 使用 / Quick start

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

## 文件 / Files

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

## License and assets / 许可与素材

The template source and documentation are available under the [MIT License](LICENSE). This license does **not** grant rights to the Nailong character, Milk Dragon University logo, or their depictions in the example PDFs and previews. Those third-party materials remain subject to their respective rights. Their redistribution rights have not been verified; source attribution is not a license. Replace them with assets you have permission to use for your own distribution. No affiliation or endorsement is implied.

模板代码与说明采用 MIT 许可。奶龙角色、奶龙大学 Logo，以及 PDF 和预览图中对应的形象不属于 MIT 授权范围；注明来源不等同于获得授权。自行分发时请使用具有相应授权的素材。本项目不代表相关权利方。

The mountain background was generated for this template. See [asset sources](ASSET-SOURCES.md) for provenance.

