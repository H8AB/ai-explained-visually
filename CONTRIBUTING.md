# 怎样修订一课

来信纠错时，请写清课程编号、语言、原句或画面、建议改法和依据。能提供原始网页、公告日期或复现过程更好。请隐去订单号和个人资料。

## 编写和更新

1. 从[课程进度](curriculum/status.json)找到单元。编号永久沿用。比如 J1 是 J 方向的第二课，在全套中的顺序另见[六期目录](curriculum/seasons.json)。
2. 先写读者会碰到的问题，再画出改变结果的那一步。标题让人知道学的是什么，提问用日常说法。正文解释原理，给出能复算的例子，再说明结论用到哪里为止。英文版按同一个事实独立表达。
3. 修改[双语正文](content/lessons.json)。`captions` 和 `takeaway` 也要能让看不到图的读者读懂。保留示例与真实企业资料的区别。
4. 按 [产业资料表](radar/sources.json) 的 `review_due` 检查原文。页面标出的日期是发表日或更新日。核对产品版本、地域、开放范围、样本和结论，区分预览、正式可用和实际部署。用 `units` 找到受影响的全部课，同步两种语言、核对日和下次复核日。原文撤回或结论失效时及时标明，保留修订理由。页脚记录本版的更新日。每条来源单独保留核对日。
5. 改动主图时，把旧图及旧提示词存进 `visual-assets/archive/`，记录修订原因。保存新原图和实际提示词，更新 [图像清单](visual-assets/manifest.json) 的版本、尺寸、字节数和两项 SHA-256。逐图检查数字、文字和阅读方向。涉及算例时同步核对 `examples/worked_examples.py` 与 `docs/assets/reader.js`。
6. 重新生成网页、检查、补充[记录](reviews/README.md)。对外发布之前确认署名、许可范围和独立审阅情况。

## 本地检查

普通阅读直接打开 [docs/index.html](docs/index.html)。编辑页面用 Python 3.9 或更高版本，无需联网安装包。

```sh
python3 scripts/build.py
python3 scripts/check.py
```

第一条命令根据数据重新生成两份目录和 144 个课程页面。样式和交互代码在 `docs/assets/`。第二条命令检查网页能否复现、引用是否对应、文件是否齐全，并重新计算示例。浏览器日期提醒只检查本地日期，不会联系外站，当前也没有后台定时任务。

如需重做缩略图或运行浏览器测试，在仓库目录使用已安装的 Chrome、Node.js 和 playwright-core。当前测试使用 playwright-core 1.66.0。测试临时文件保存在 `work/`，浏览器脚本会短暂启动仅监听本机的测试服务。

```sh
node scripts/thumbs.cjs
node scripts/qa.cjs
```

## 发布范围

`docs/` 可以独立作为静态网站目录。完整目录另含源文、图稿记录、校验程序和规划。[GitHub 仓库](https://github.com/H8AB/ai-explained-visually)以 main 分支的 docs 目录发布在线课程。页面不会自动改写资料。原规划建议原创内容使用 CC BY 4.0，代码使用 MIT，最终授权待确认。第三方资料仅链接原文。
