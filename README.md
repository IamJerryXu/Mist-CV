# Mist CV

A bilingual academic CV template with misty mountains, serif typography, and a playful mascot. Available in English and Chinese; all text remains editable.

蓝灰远山、薄雾与奶龙元素的中英双语学术简历模板。所有履历均为占位内容，可直接替换。

## Preview / 预览

| English | 中文 |
| --- | --- |
| [![English CV](previews/en.png)](main.pdf) | [![中文简历](previews/zh.png)](main-zh.pdf) |

**PDF:** [English](main.pdf) · [中文](main-zh.pdf)

## Quick start / 快速使用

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

## Files / 文件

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

