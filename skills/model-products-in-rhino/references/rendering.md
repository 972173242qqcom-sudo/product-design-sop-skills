# AI 材质预览与 KeyShot 渲染

## 生成式材质预览

用 Rhino 截图作为产品和机位基准，用用户提供的参考渲染图定义视觉方向。按部件明确颜色、粗糙感、金属质感、透光和发光要求。优先以相同机位比较版本。检查生成图是否改变轮廓、缝线、部件数量或接口位置。交付选定预览和逐件材质说明。

## KeyShot AI Shots

如果已安装的版本提供 AI Shots，可用当前场景视图运行 Restyle 来比较质感和布光。检查生成图中的产品外观与选定模型是否一致。把选定的图像作为场景制作参考。 [官方手册](https://manuals.keyshot.com/kss2026/en-us/manual/AI-Shots.htm)

## KeyShot 可编辑场景

确认本机 KeyShot 版本、可用的导入方式、脚本权限和操作方式。用户提供现有场景时另存后再改。导入 Rhino 模型后检查独立分件，建立部件与材质的对应关系，设置相机、环境及输出尺寸。先试渲验证透射、反射、发光、阴影和构图，再保存场景和正式图。确认场景重开后所需材质和外部贴图正常，明确记录已完成到哪一步。

KeyShot Scripting Console 可用于导入、保存、材质、相机、环境及渲染。若 Rhino 插件与版本兼容，可用 LiveLinking 同步几何变化，并检查场景层级与赋材质关系。 [脚本手册](https://manuals.keyshot.com/kss2026/en-us/manual/scripting-console.html) · [LiveLinking 手册](https://manual.keyshot.com/manual/models-tab/keyshot-plugins/livelinking/) · [Rhino Windows 命令行](https://developer.rhino3d.com/en/guides/cpp/running-rhino-from-command-line/)

## 需要完整 KeyShot 实操时

已有 BIP 或模型、需要可编辑材质与光影、录屏或正式出图时，继续读取 [KeyShot 产品材质与光影](../../render-products-in-keyshot/SKILL.md)。该流程细化了分件赋材质、环境库与 HDRI 精调、相机保存、录屏验证和交付状态，包含 M760 实例。生成式材质预览仍按本说明选择，不与真实 KeyShot 出图混淆。
