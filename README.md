# 产品设计 SOP Skills

面向产品设计 SOP 系列读者的技能库。从需求澄清、场景与竞品研究，到工业设计概念、草图和 Rhino 外观模型。每个 Skill 可以单独安装，也可以将上一阶段的成果交给下一阶段。

| 阶段 | Skill | 主要交付 |
| --- | --- | --- |
| 产品定义 | [需求澄清与产品定义](skills/define-product-requirements/SKILL.md) | Product Brief、范围和验证计划 |
| 用户研究 | [场景型用户研究](skills/map-user-scenarios/SKILL.md) | 行为型用户、场景六格和任务流 |
| 资料准备 | [设计素材收集](skills/collect-design-assets/SKILL.md) | 素材、来源索引和授权记录 |
| 竞品研究 | [竞品分析](skills/competitive-product-analysis/SKILL.md) | 比较框架、机会假设和验证计划 |
| 概念设计 | [工业设计概念](skills/develop-industrial-design-concepts/SKILL.md) | 概念方向和评审依据 |
| 草图设计 | [工业设计草图](skills/generate-industrial-design-sketches/SKILL.md) | 草图简报、候选和评审矩阵 |
| 建模与渲染 | [Rhino 产品外观建模](skills/model-products-in-rhino/SKILL.md) | 校准六视图、可编辑 .3dm、按需做材质预览和 KeyShot 渲染 |
| 产品渲染 | [Blender 产品渲染](skills/render-products-in-blender) · [下载 ZIP](https://raw.githubusercontent.com/972173242qqcom-sudo/product-design-sop-skills/main/downloads/render-products-in-blender.zip) | 分件材质、棚拍布光、可编辑 .blend 和 PNG |
| 产品渲染 | [KeyShot 产品渲染](skills/render-products-in-keyshot) · [下载 ZIP](https://raw.githubusercontent.com/972173242qqcom-sudo/product-design-sop-skills/main/downloads/render-products-in-keyshot.zip) | 材质与环境布光、可编辑 BIP、按需出图和录屏 |
| UI 资源交付 | [Figma 产品 UI 切图](skills/figma-product-ui-export) · [下载 ZIP](https://raw.githubusercontent.com/972173242qqcom-sudo/product-design-sop-skills/main/downloads/figma-product-ui-export.zip) | 参考原有产品占比与留白、Figma 画板、3× 透明 PNG |

## 安装和使用

下载仓库 ZIP 或克隆仓库，复制所需的整个 `skills/<skill-name>` 文件夹，保留其中的参考资料和模板。复制后开启新会话。

- **Codex** 可放到项目的 `.agents/skills/`，或复制该 Skill 的 GitHub 目录地址，使用 `$skill-installer` 安装。
- **Claude Code** 可放到项目的 `.claude/skills/`，或用户的 `~/.claude/skills/`。
- **其他 Agent** 按平台的自定义 Skill 导入文档操作。需要运行建模或渲染时，Agent 必须能调用安装对应软件的电脑。仅有图像工具时可做概念六视图和材质预览。

要试建模，先打开[使用指南与四段可复制的提示词](skills/model-products-in-rhino/references/user-guide.md)。已有六视图可从 Rhino 建模开始，只有一张透视图可以先补视图。使用 KeyShot 前请确认软件版本及可用的脚本或桌面操作方式。

第三方参考图和数据按其原始授权使用。
