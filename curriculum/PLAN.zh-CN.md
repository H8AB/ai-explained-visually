# 图解 AI 世界 · 整体内容方案

**AI, Explained Visually**　·　2026-12-12　·　原始规划存档。前三期已经制作完成，最新进度见[项目首页](../README.md)。

AI 告诉你，书店今晚九点关门，还附上了一条链接。你八点赶到，门却锁了。它到底漏看了什么？

以一家虚构的街角书店为起点，追踪一位读者从问营业时间、挑书、参加活动到收到包裹的经历。每到关键一步，再去看真实企业面对的同类问题。让读者看懂一个 AI 产品怎样工作、什么条件下会出错、谁从中获益，以及自己能把哪一步交给它。

面向好奇的普通读者、学生、职场使用者和产品决策者。从日常经验讲起，无需编程、大学数学、账号或付费模型。12 个方向，每个方向 6 层，共 72 个基础单元。基础课每单元先做 1 篇，按需要再补案例与专题，分开计数。每篇计划中英文各一张主图和配套文字。

[离线课程前三期](../docs/index.html) · [课程数据](original-blueprint.json) · [中文样图](../docs/posters/zh/G0.png) · [English poster](../docs/posters/en/G0.png) · [提示词和校对记录](../reviews/README.md)

## 一、当下 AI 产业的五个观察角度

先找真实工作中发生的变化，再决定哪些原理值得讲。资料核对至 2026-12-12，以下编号可直接打开原始资料。具体时间、范围和局限见文末。

**AI 导购要查商品，也要查库存**　Target 在技术复盘里介绍了礼物导购和商品关系检索。工厂也在做类似的事，上海汽轮机厂用工艺知识图谱把零件和工序联系起来。 [R02](https://cloud.google.com/blog/topics/retail/how-target-rebuilt-retail-discovery-with-spanner-graph) · [R15](https://www.cac.gov.cn/2026-12/08/c_1798489292340534.htm)

一句话听懂了，系统去哪里核对现实条件？　对应 A0、G1、G3

**同一款 AI 服务，升级后费用可能变**　阿里云记录了一次模型退役。原来的名称还能调用，背后的模型和计费已经改变。AWS 则在受限预览中尝试将不同请求分给不同模型。 [R16](https://www.alibabacloud.com/help/en/model-studio/token-plan-product-updates) · [R11](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/)

哪些问题可以换用便宜的模型？换了以后，谁来查效果和账单？　对应 E5、K3、K4

**手机和工厂里的 AI 都要先拿到有用的信号**　实时翻译和看图对话接收的内容可能不同。工厂相机能发现哪些缺陷，也取决于镜头看到了什么。 [R06](https://deepmind.google/models/model-cards/gemini-4-audio/) · [R14](https://www.news.cn/politics/20261208/f9c2fa34135e405fb800cbe170be94d9/c.html)

摄像头没拍到的地方，系统凭什么判断合格？　对应 F0、F5、J0

**AI 可以接手步骤，办成一件事仍要验收**　从手机就能请编码助手尝试修复测试失败。另一份对 58 家美国客户企业的访谈提到，写代码加快后，审查等环节可能成了新的等待点。 [R08](https://github.blog/changelog/2026-07-23-github-mobile-fix-failing-actions-checks-with-copilot-cloud-agent/) · [R12](https://www.anthropic.com/research/working-with-ai) · [R18](https://metr.org/blog/2026-02-24-uplift-update/)

团队省了多少时间，要算到写完代码，还是算到正式交付？　对应 H3、J5、L2

**上游收入、应用数量和企业收益要分开看**　中国的公开统计区分模型服务备案与应用登记。芯片公司的季度收入回答的是供应商卖了多少，书店的账本才显示它自身有没有省钱。 [R13](https://www.cac.gov.cn/2026-11/20/c_1796918603542950.htm) · [R17](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027) · [R12](https://www.anthropic.com/research/working-with-ai)

同一笔支出，在谁的报表里是收入？　对应 L0、K5、L5

### 七个工作专题

用虚构场景讲清现实做法。下表是选题和对照方案，结果留待验证，不重复计算基础单元。

| 题目 | 从什么问题开始 | 画面与比较方法 | 单元与背景 |
| --- | --- | --- | --- |
| AI 会议纪要 | 同事说“下周三，不，周四”，纪要会写哪一天？ | 对照原始录音、转写、纪要和日历邀请。标出谁负责确认时间，哪一步可能把暂定变成承诺。 | F0 F4 H4 [R06](https://deepmind.google/models/model-cards/gemini-4-audio/) · [R12](https://www.anthropic.com/research/working-with-ai) |
| AI 写作与提示词 | 同样让 AI 写产品介绍，怎样减少它编出来的卖点？ | 比较只给一句要求、附上商品规格、再要求缺少证据就留空三种方式。逐句核对保修期和材料。 | E0 E1 G3 [R02](https://cloud.google.com/blog/topics/retail/how-target-rebuilt-retail-discovery-with-spanner-graph) · [R07](https://aclanthology.org/2026.aacl-long.42/) |
| AI 搜索与引用 | AI 给出了四个链接，能证明四个来源都同意吗？ | 追溯原文，辨认转载和不同日期的版本，再看原文究竟支持回答中的哪一句。 | G0 G2 G5 [R07](https://aclanthology.org/2026.aacl-long.42/) |
| AI 编程助手 | 让 AI 修一个错误，为什么还得有人看代码？ | 对照失败记录、自动改动、测试结果和审查时间。测试通过后还要回到用户当初遇到的问题。 | H3 H5 L2 [R08](https://github.blog/changelog/2026-07-23-github-mobile-fix-failing-actions-checks-with-copilot-cloud-agent/) · [R12](https://www.anthropic.com/research/working-with-ai) · [R18](https://metr.org/blog/2026-02-24-uplift-update/) |
| AI 图片与商品展示 | 自动生成的宣传图多画了一件配件，顾客会以为买到什么？ | 将商品实拍、生成插图和包装清单并排。指出哪些地方可以创作，哪些信息必须逐项核对。 | F2 F3 J3 [R02](https://cloud.google.com/blog/topics/retail/how-target-rebuilt-retail-discovery-with-spanner-graph) · [R14](https://www.news.cn/politics/20261208/f9c2fa34135e405fb800cbe170be94d9/c.html) |
| 模型推理与验证 | 让模型多想一会儿，计划就一定更可靠吗？ | 在同一份活动日程上，比较直接生成、分步生成、再用程序核对时间冲突。记录用时、费用和漏掉的冲突。 | A3 E3 J5 K3 [R01](https://aws.amazon.com/blogs/machine-learning/cut-generative-ai-costs-code-for-rules-models-for-judgment/) · [R11](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/) |
| 企业采购与模型替换 | 原来的 AI 服务停止提供，团队如何继续工作？ | 用同一批真实需求改写成匿名样本，对比两种服务的完成率、费用、人工复核量和迁移工作。 | E5 K4 L4 [R16](https://www.alibabacloud.com/help/en/model-studio/token-plan-product-updates) · [R11](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/) |

## 二、首期 12 课

先跟着一位读者找书，再从店员和经营者的角度看整个过程。每组四课，依次讲选书与查证、推荐与预订、发货与成本。

### 01　AI 产品的组成　·　A0

**“有现货就留一本”，谁来决定有没有货？**　AI 可以读懂要求，是否有货要查门店记录。

主图画面　把同一句“有现货就帮我留一本”拆给模型、库存系统和店员。

产业联系　用零售导购的商品资料和订单校验作对照。 [R02](https://cloud.google.com/blog/topics/retail/how-target-rebuilt-retail-discovery-with-spanner-graph) · [R01](https://aws.amazon.com/blogs/machine-learning/cut-generative-ai-costs-code-for-rules-models-for-judgment/)

### 02　语言模型与事实错误　·　E0

**AI 推荐的书，为什么搜不到？**　写得流畅只能说明像一段书评，书名和作者要查目录。

主图画面　让一段虚构推荐语和真实书目核对流程并排出现。

产业联系　看企业问答遇到的资料与回答不一致问题。 [R07](https://aclanthology.org/2026.aacl-long.42/)

### 03　检索增强生成（RAG）　·　G0

**书店今晚几点关门？**　有出处也可能答错，先核对日期、地点和例外。

主图画面　书店今晚几点关门？常规时间是 21:00，今天因盘点提前到 18:00。

产业联系　对照有多个版本的文件，看看查到的那份今天是否有效。 [R07](https://aclanthology.org/2026.aacl-long.42/) · [R02](https://cloud.google.com/blog/topics/retail/how-target-rebuilt-retail-discovery-with-spanner-graph)

### 04　销售记录与真实需求　·　B0

**六本书卖光了，还有多少人没买到？**　缺货后没人成交，不能由此断定没人想买。

主图画面　同样卖出 6 本，一天中午就断货，另一天关门时还有货。

产业联系　从零售平台如何记录商品信息切入，补看缺货数据的处理。 [R02](https://cloud.google.com/blog/topics/retail/how-target-rebuilt-retail-discovery-with-spanner-graph)

### 05　商品推荐与点击记录　·　C0

**只买了一本恐龙书，为什么满屏都是恐龙？**　点击既反映兴趣，也受摆放位置影响。

主图画面　同一本新书移到首页，点击增加能说明读者更喜欢它吗？

产业联系　看广告平台怎样选择候选内容，再回到读者的推荐单。 [R03](https://engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads/)

### 06　图像识别与模型训练　·　D0

**同一本书换张桌子拍，AI 怎么认不出了？**　找一批背景不同的新照片，才知道模型究竟学到了什么。

主图画面　拍同一本书，先放在白桌上，再换到深色书架。

产业联系　对照工厂质检设备，看看拍摄环境改变会影响哪些线索。 [R14](https://www.news.cn/politics/20261208/f9c2fa34135e405fb800cbe170be94d9/c.html)

### 07　多模态 AI 的输入与输出　·　F0

**说“左边那本”时，AI 看得到我指的书吗？**　先弄清相机画面有没有传进去，再判断它是否听懂了。

主图画面　顾客指着两本书说“左边那本”，分别只传声音和同时传画面。

产业联系　对照同一家公司的实时助手和语音翻译产品。 [R06](https://deepmind.google/models/model-cards/gemini-4-audio/)

### 08　AI 智能体与操作结果　·　H0

**助手说“订好了”，为什么我没收到订单号？**　开始处理、写入系统和验收成功要分开看。

主图画面　一边显示“已预订”，另一边查订单号和库存是否真的变化。

产业联系　用编程助手提交修复的过程对照预订流程。 [R08](https://github.blog/changelog/2026-07-23-github-mobile-fix-failing-actions-checks-with-copilot-cloud-agent/) · [R01](https://aws.amazon.com/blogs/machine-learning/cut-generative-ai-costs-code-for-rules-models-for-judgment/)

### 09　机器人的感知与动作　·　I0

**仓库机器人怎样拿稳一本薄书？**　看见位置以后，还要边移动边感受接触。

主图画面　书滑了一点，下一次观察怎样改变抓取动作？

产业联系　看亚马逊仓库怎样把接触感知用于货物取放。 [R09](https://www.aboutamazon.com/news/operations/amazon-vulcan-robot-pick-stow-touch)

### 10　准确率与漏检　·　J0

**检查一百本书，答对九十九次就够了吗？**　要问漏掉了几本坏书，也要问总共有几本坏书。

主图画面　把唯一的坏书圈出来，给出两个分母，分别数所有书和坏书。

产业联系　把工业质检报道里没交代的漏检问题画出来。 [R14](https://www.news.cn/politics/20261208/f9c2fa34135e405fb800cbe170be94d9/c.html)

### 11　本地 AI 与云端 AI　·　K0

**识别书封，照片会离开手机吗？**　仅凭手机上有个按钮，不能判断数据留在哪里。

主图画面　把书封识别分成手机处理和上传处理，标出照片离开设备的那一步。

产业联系　对照手机上的 AI 服务与云端处理的两种方案。 [R13](https://www.cac.gov.cn/2026-11/20/c_1796918603542950.htm) · [R06](https://deepmind.google/models/model-cards/gemini-4-audio/)

### 12　AI 产业分工　·　L0

**顾客免费问，书店花的钱去了哪里？**　问得多、答得快、办得好、赚到钱，要分开算。

主图画面　顾客免费提问，书店按月付费，沿着账单找出谁在提供哪项服务。

产业联系　顺着芯片、云服务、模型和应用看账单，再读企业访谈。 [R17](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027) · [R13](https://www.cac.gov.cn/2026-11/20/c_1796918603542950.htm) · [R12](https://www.anthropic.com/research/working-with-ai)

## 三、六个层次和发布顺序

字母表示方向，数字 0 至 5 表示学习深度。例如 G0 从查营业时间开始，G5 再讨论怎样测试一套问答系统。入门课可以单读。

| 深度 | 读者关心什么 | 具体学到什么 | 以查营业时间为例 |
| --- | --- | --- | --- |
| 0 认识用途 | 它帮谁做了哪一步？ | 分清人、普通程序、AI 各自做了什么，知道什么时候要停下来核对。 | 查到书店平常的关门时间，能直接告诉顾客今晚几点关门吗？ |
| 1 理解概念 | 它凭什么给出这个结果？ | 说清输入的资料、模型要学的目标和结果代表什么。 | 分清模型学过的知识、临时查到的公告和顾客的问题。 |
| 2 看懂原理 | 中间哪一步改变了结果？ | 跟着一条数据走完计算或决策过程，解释其中的因果关系。 | “今晚”和“营业时间”都相关，为什么当天的公告可能没排在前面？ |
| 3 看完整实例 | 从头到尾，AI 怎样办完一件事？ | 对照具体数字、文档或操作记录，看懂成功和失败的两种结果。 | 比较只找到常规时间、又找到公告、两份公告互相冲突三种回答。 |
| 4 做出选择 | 换一种办法，要付出什么？ | 在准确性、时间、费用、隐私和责任之间说明取舍。 | 每天更新一次资料、每次查门店系统、转接店员，分别适合哪些情况？ |
| 5 判断进展 | 新技术在什么条件下真的有用？ | 对照技术报告、实际使用和独立研究，分清已知结果与未知影响。 | 厂商说问答更准确，测试中有没有临时改时间、跨店和过期通知？ |

**第 1 期　生活和工作中的 AI**　一家书店是否值得引入 AI 助手？ 从一次买书经历，看懂模型、数据、软件和人各做什么。

A0 → E0 → G0 → B0 → C0 → D0 → F0 → H0 → I0 → J0 → K0 → L0

**第 2 期　AI 学习与使用的数据**　为什么给同一个问题换份材料，答案就变了？ 用书籍、图片、留言和收据解释样本、权重、输入与结果。

A1 → B1 → C1 → D1 → E1 → F1 → G1 → H1 → I1 → J1 → K1 → L1

**第 3 期　AI 的计算与决策过程**　推荐错了、回答错了、操作错了，分别从哪里查？ 看搜索、训练、注意力、检索和决策怎样一步步发生。

A2 → B2 → C2 → D2 → F2 → E2 → G2 → H2 → I2 → J2 → K2 → L2

**第 4 期　AI 系统的完整实例**　一个读书会从排班、宣传到售后要经过哪些步骤？ 沿着手算、记录和完整案例，走完一次训练、生成、执行与验收。

A3 → B3 → C3 → D3 → E3 → F3 → G3 → H3 → I3 → J3 → K3 → L3

**第 5 期　AI 系统的选择与维护**　连锁店能否照搬一家小店的办法？ 比较更新、授权、人工复核、模型切换与采购方案。

A4 → B4 → C4 → D4 → E4 → F4 → G4 → H4 → I4 → J4 → K4 → L4

**第 6 期　AI 新进展与产业判断**　一项新能力从演示到可用，还缺哪些证据？ 用模型说明、实地报道、独立评测和财报相互核对。

A5 → B5 → C5 → D5 → E5 → F5 → G5 → H5 → I5 → J5 → K5 → L5

## 四、12 个方向与 72 个基础单元

按深度阅读可使用上面的发布顺序。只对某个主题感兴趣时，可看下表的先修单元。M 代表可选的数学图解，R 代表产业或研究背景。画面中的数字和企业以外的教学场景均为假设。

### A　AI 产品与任务分工

**购物助手能帮我挑书，为什么还要另查库存？**　看清一个产品背后，哪些事靠规则、哪些靠模型、哪些得由人决定。

| 编号与主题 | 知识内容 | 主图画什么 | 先修课 | 数学与资料 |
| --- | --- | --- | --- | --- |
| A0 AI 产品的组成 | AI 可以理解“想找一本轻松的科普书”。门店系统记录还有几本，店员处理缺货和替换。 | 把同一句“有现货就帮我留一本”拆给模型、库存系统和店员。 | 无 |  [R01](https://aws.amazon.com/blogs/machine-learning/cut-generative-ai-costs-code-for-rules-models-for-judgment/) · [R02](https://cloud.google.com/blog/topics/retail/how-target-rebuilt-retail-discovery-with-spanner-graph) |
| A1 规则程序与机器学习 | 程序可以按明确规则检查订单号，模型从例子中学会辨认含义。两种方法常一起用。 | “订单号少一位”和“我不想要了”分别交给谁处理？ | A0 |  [R01](https://aws.amazon.com/blogs/machine-learning/cut-generative-ai-costs-code-for-rules-models-for-judgment/) |
| A2 搜索与路线规划 | 用位置表示当前状态，用通行时间衡量代价。比较逐条尝试与优先搜索看起来更近的路线。 | 在两条取书路线中加一处封路，画出为什么要改道。 | A1 |  [R01](https://aws.amazon.com/blogs/machine-learning/cut-generative-ai-costs-code-for-rules-models-for-judgment/) · [R09](https://www.aboutamazon.com/news/operations/amazon-vulcan-robot-pick-stow-touch) |
| A3 排班与条件限制 | 先满足必须有人值班等硬条件，再比较员工偏好的班次。有些条件无法同时满足。 | 两人、三个班次，其中一人临时请假。圈出必须由店长调整的条件。 | A2 |  [R01](https://aws.amazon.com/blogs/machine-learning/cut-generative-ai-costs-code-for-rules-models-for-judgment/) · [R12](https://www.anthropic.com/research/working-with-ai) |
| A4 AI 自动化与人工复核 | 比较固定规则、模型判断和人工接手的错误代价。能否撤回会改变分工。 | 同一句“换一本”，分别放在发货前和发货后，谁可以直接处理？ | A3 | M8 [R01](https://aws.amazon.com/blogs/machine-learning/cut-generative-ai-costs-code-for-rules-models-for-judgment/) · [R08](https://github.blog/changelog/2026-07-23-github-mobile-fix-failing-actions-checks-with-copilot-cloud-agent/) |
| A5 AI 产品的能力边界 | 核对演示里哪些步骤由人准备、调用了哪些服务、失败时谁负责。 | 重画一段自动购物演示，补回授权、库存检查和售后处理。 | A4 |  [R02](https://cloud.google.com/blog/topics/retail/how-target-rebuilt-retail-discovery-with-spanner-graph) · [R13](https://www.cac.gov.cn/2026-11/20/c_1796918603542950.htm) |

### B　数据与统计

**六本书全卖光了，今天就只有六个人想买吗？**　弄清数据是怎么来的，又漏掉了什么。

| 编号与主题 | 知识内容 | 主图画什么 | 先修课 | 数学与资料 |
| --- | --- | --- | --- | --- |
| B0 销售记录与真实需求 | 收银机只记下成交。书卖光以后，想买却没买到的人可能没留下记录。 | 同样卖出 6 本，一天中午就断货，另一天关门时还有货。 | 无 |  [R02](https://cloud.google.com/blog/topics/retail/how-target-rebuilt-retail-discovery-with-spanner-graph) |
| B1 训练数据与标注 | 一条客服留言是一份样本，给它标出的来意是标签。同一句话可能有两种合理解释。 | 两位店员怎样标注“书到了，可我明天才回家”？ | B0 |  [R02](https://cloud.google.com/blog/topics/retail/how-target-rebuilt-retail-discovery-with-spanner-graph) · [R12](https://www.anthropic.com/research/working-with-ai) |
| B2 抽样与选择偏差 | 如果只有愿意评价的人留下记录，总体满意度就可能被高估或低估。 | 100 位顾客中 20 位评价，18 个好评只能说明评价者中有 90% 给了好评。 | B1 | M1 M7 [R18](https://metr.org/blog/2026-02-24-uplift-update/) |
| B3 训练集与测试集 | 用过去的数据学习，留出后来的订单检验。相同订单的副本不能跑到两边。 | 按日期切开订单，移除预测当天还看不到的签收记录。 | B2 |  [R18](https://metr.org/blog/2026-02-24-uplift-update/) · [R10](https://openai.com/safety-alignment/eval-production-behavior-gap/) |
| B4 数据授权与隐私 | 区分收集、使用和保存。只保留解决问题需要的字段，明确谁能看、何时删除。 | 给客服助手看配送状态时，遮掉与咨询无关的电话和地址。 | B3 |  [R02](https://cloud.google.com/blog/topics/retail/how-target-rebuilt-retail-discovery-with-spanner-graph) · [R11](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/) |
| B5 行业统计与调查样本 | 对照统计对象、抽样办法和时间范围，找出未参与调查的人。 | 把模型服务备案、应用登记和企业访谈分成三列，说明每列能回答什么。 | B4 | M2 [R13](https://www.cac.gov.cn/2026-11/20/c_1796918603542950.htm) · [R18](https://metr.org/blog/2026-02-24-uplift-update/) · [R12](https://www.anthropic.com/research/working-with-ai) |

### C　机器学习与推荐系统

**买了一本恐龙书，为什么接下来总看到恐龙？**　看懂预测、分类、分组与排序怎样影响选择。

| 编号与主题 | 知识内容 | 主图画什么 | 先修课 | 数学与资料 |
| --- | --- | --- | --- | --- |
| C0 商品推荐与点击记录 | 点击给系统提供了线索，首页位置也会影响点击。没看见一本书的人无从选择它。 | 同一本新书移到首页，点击增加能说明读者更喜欢它吗？ | 无 |  [R03](https://engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads/) |
| C1 分类、数量预测与聚类 | 判断会不会退货、估计要补几本、把相似书籍分组，分别对应分类、回归和聚类。 | 同一份订单表，三种业务问题得到三种形式的结果。 | C0 B0 | M3 [R02](https://cloud.google.com/blog/topics/retail/how-target-rebuilt-retail-discovery-with-spanner-graph) · [R03](https://engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads/) |
| C2 预测误差与过拟合 | 用直线预测销量，比较预测与实际的差距。记住每一天的波动，遇到新日期反而可能更差。 | 两条曲线穿过上周记录，再揭开本周数据。 | C1 B1 | M5 [R03](https://engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads/) · [R18](https://metr.org/blog/2026-02-24-uplift-update/) |
| C3 图书推荐的排序过程 | 先找出可能合适的书，再根据主题和读者偏好打分，排除缺货书，最后调整顺序。 | 从 6 本候选书到 2 本推荐，逐本交代落选原因。 | C2 |  [R02](https://cloud.google.com/blog/topics/retail/how-target-rebuilt-retail-discovery-with-spanner-graph) · [R03](https://engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads/) |
| C4 推荐系统的反馈循环 | 推荐影响曝光，曝光改变点击，新点击又影响下一轮推荐。为新书留位置会改变短期结果。 | 画两周的书单，对照一直推热门书和给新书一次机会。 | C3 |  [R03](https://engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads/) |
| C5 推荐效果与对照实验 | 比较随机分组后的点击、购买、退货和复购。先约定主要指标与观察时间。 | 一张书单点击更高、退货也更多，平台和读者会如何判断？ | C4 B2 B3 | M7 [R03](https://engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads/) · [R04](https://engineering.fb.com/2026/10/13/ml-applications/generative-ads-model-gem-scaling-frontier-ads-ai/) · [R18](https://metr.org/blog/2026-02-24-uplift-update/) |

### D　神经网络与模型训练

**书封偏了一个角，AI 还认得出来吗？**　跟着一次预测错误，理解神经网络怎样学会识别和概括。

| 编号与主题 | 知识内容 | 主图画什么 | 先修课 | 数学与资料 |
| --- | --- | --- | --- | --- |
| D0 图像识别与模型训练 | 训练时用带答案的图片改进模型，使用时让它判断新照片。模型也可能只学会了认背景。 | 拍同一本书，先放在白桌上，再换到深色书架。 | 无 |  [R14](https://www.news.cn/politics/20261208/f9c2fa34135e405fb800cbe170be94d9/c.html) |
| D1 神经网络的层与权重 | 把图片变成数字，不同连接给数字不同的分量。多层运算能把局部线索组合起来。 | 用书脊的边缘、色块和书名位置示意不同层可能提取的线索。 | D0 B1 | M4 [R04](https://engineering.fb.com/2026/10/13/ml-applications/generative-ads-model-gem-scaling-frontier-ads-ai/) · [R14](https://www.news.cn/politics/20261208/f9c2fa34135e405fb800cbe170be94d9/c.html) |
| D2 损失函数与反向传播 | 把预测偏差换成一个数。用链式法则逐层计算调整方向，再按步长更新权重。 | 追踪一条连接，分别画出向前算结果与反向算梯度。 | D1 C2 | M5 [R04](https://engineering.fb.com/2026/10/13/ml-applications/generative-ads-model-gem-scaling-frontier-ads-ai/) |
| D3 一次模型参数更新 | 单个输入为 2，权重是 1，目标是 4。损失取误差平方的一半，梯度为 −4，步长为 0.1。 | 权重从 1 变到 1.4，预测从 2 变到 2.8，损失从 2 降到 0.72。 | D2 C2 | M5 [R04](https://engineering.fb.com/2026/10/13/ml-applications/generative-ads-model-gem-scaling-frontier-ads-ai/) |
| D4 模型微调与蒸馏 | 微调让原模型适应新任务。蒸馏让另一个模型学习教师模型的输出或中间信息。 | 同一批书封破损的照片，比较人工标注、教师判断和小模型漏掉的类型。 | D3 |  [R04](https://engineering.fb.com/2026/10/13/ml-applications/generative-ads-model-gem-scaling-frontier-ads-ai/) · [R14](https://www.news.cn/politics/20261208/f9c2fa34135e405fb800cbe170be94d9/c.html) |
| D5 AI 模型的大小与运行速度 | 模型里存着训练学到的数值，称为参数。混合专家模型每一步只让部分网络参加计算。 | 电脑能装下这个模型，回答问题就一定快吗？分开画存储、读数据和计算。 | D4 K1 |  [R05](https://www.alibabacloud.com/help/en/model-studio/qwen4-35b-a3b) · [R04](https://engineering.fb.com/2026/10/13/ml-applications/generative-ads-model-gem-scaling-frontier-ads-ai/) |

### E　大语言模型与文本生成

**AI 能写出像模像样的书评，为什么会编出书名？**　理解文字怎样生成，分清语言流畅、遵循指令与事实准确。

| 编号与主题 | 知识内容 | 主图画什么 | 先修课 | 数学与资料 |
| --- | --- | --- | --- | --- |
| E0 语言模型与事实错误 | 模型根据已有文字预测接下来可能出现的片段。书名读起来自然，书目里却可能查不到。 | 让一段虚构推荐语和真实书目核对流程并排出现。 | 无 |  [R07](https://aclanthology.org/2026.aacl-long.42/) · [R16](https://www.alibabacloud.com/help/en/model-studio/token-plan-product-updates) |
| E1 词元与上下文 | 模型先把文字切成称为词元的片段。一次能处理的内容有限，分法也会随模型变化。 | 把一条长咨询切成示意片段，画出被删去的第一句怎样改变“它”的含义。 | E0 |  [R05](https://www.alibabacloud.com/help/en/model-studio/qwen4-35b-a3b) |
| E2 注意力机制与 Transformer | 模型处理一个词时，会从前文挑出相关信息，给它们不同的分量。再解释 Transformer 怎样用查询、键和值完成这一步。 | 读到“精装书比平装书重，它更难携带”时，用两条线标明“它”可能指哪本书。 | E1 D1 | M4 M6 [R05](https://www.alibabacloud.com/help/en/model-studio/qwen4-35b-a3b) · [R04](https://engineering.fb.com/2026/10/13/ml-applications/generative-ads-model-gem-scaling-frontier-ads-ai/) |
| E3 语言模型的逐步生成 | 把候选片段的分数转成概率，每次选一个，再把它放回已有文字中。 | 用假设概率 0.6、0.3、0.1 走完两步，第二步重新计算。 | E2 | M6 [R05](https://www.alibabacloud.com/help/en/model-studio/qwen4-35b-a3b) |
| E4 预训练、指令微调与偏好学习 | 预训练学习语言规律，后续用示范和偏好调整回答习惯。补一份新公告也可直接供回答时查阅。 | 区分“说话更简洁”和“知道今天闭店时间”该改哪一步。 | E3 D2 G1 |  [R04](https://engineering.fb.com/2026/10/13/ml-applications/generative-ads-model-gem-scaling-frontier-ads-ai/) · [R07](https://aclanthology.org/2026.aacl-long.42/) |
| E5 模型升级与效果对比 | 固定问题、资料和评分办法，核对实际模型版本、费用与重复测试的波动。 | 程序代码没改，服务升级前后要重查哪些结果？ | E4 |  [R16](https://www.alibabacloud.com/help/en/model-studio/token-plan-product-updates) · [R05](https://www.alibabacloud.com/help/en/model-studio/qwen4-35b-a3b) |

### F　图像、语音与视频

**拍下书封、说句“找这本”，AI 收到了哪些信息？**　理解识别、跨媒体匹配和生成的差别。

| 编号与主题 | 知识内容 | 主图画什么 | 先修课 | 数学与资料 |
| --- | --- | --- | --- | --- |
| F0 多模态 AI 的输入与输出 | 有的系统只听声音，有的还接收图像。能读图片和能生成图片也是两种能力。 | 顾客指着两本书说“左边那本”，分别只传声音和同时传画面。 | 无 |  [R06](https://deepmind.google/models/model-cards/gemini-4-audio/) |
| F1 图像像素、声音与视频帧 | 图片由像素组成，声音可以按时间采样，视频由连续画面构成。采样会遗漏细节。 | 书名缩小、语音被打断、翻页太快，各丢失了什么？ | F0 |  [R06](https://deepmind.google/models/model-cards/gemini-4-audio/) · [R14](https://www.news.cn/politics/20261208/f9c2fa34135e405fb800cbe170be94d9/c.html) |
| F2 图文匹配与向量表示 | 让配对的图文得到更接近的数字表示。意义相似仍可能指向不同版本。 | 同色书封与同名新版各得一个相似度，最后核对书号。 | F1 D1 | M4 [R02](https://cloud.google.com/blog/topics/retail/how-target-rebuilt-retail-discovery-with-spanner-graph) · [R06](https://deepmind.google/models/model-cards/gemini-4-audio/) |
| F3 扩散模型与图像生成 | 训练时学习处理不同程度的噪声，生成时从噪声逐步还原画面，文字条件影响方向。 | 看读书会海报怎样从噪点变成插画，最后由人补查日期和字形。 | F2 D2 |  [R06](https://deepmind.google/models/model-cards/gemini-4-audio/) |
| F4 实时语音与同声翻译 | 边听边说会缩短等待，也可能在听到否定词之前说错。处理停顿、插话和更正。 | “周五……不，周六”落在时间轴的哪一秒？ | F3 |  [R06](https://deepmind.google/models/model-cards/gemini-4-audio/) |
| F5 视频识别与工业质检 | 看清识别目标、抽取多少画面、缺陷有多罕见，再问漏检是否经过复查。 | 把封面破损检测带到装配工位，分别统计检查了多少件、漏掉多少处缺陷。 | F4 |  [R14](https://www.news.cn/politics/20261208/f9c2fa34135e405fb800cbe170be94d9/c.html) |

### G　知识检索与事实核查

**AI 引用了书店公告，怎么还会报错关门时间？**　学会查出处、看生效日期，判断证据能不能支持回答。

| 编号与主题 | 知识内容 | 主图画什么 | 先修课 | 数学与资料 |
| --- | --- | --- | --- | --- |
| G0 检索增强生成（RAG） | 系统先从外部资料中找出有关片段，再把问题和片段一起交给语言模型。漏掉例外就可能答错。 | 书店今晚几点关门？常规时间是 21:00，今天因盘点提前到 18:00。 | 无 |  [R07](https://aclanthology.org/2026.aacl-long.42/) · [R02](https://cloud.google.com/blog/topics/retail/how-target-rebuilt-retail-discovery-with-spanner-graph) |
| G1 关键词搜索与语义搜索 | 书号适合精确匹配，相近说法可以按意思查找。搜到相似内容后仍要核对书名和版本。 | 同一本书，分别用书号和“小时候读过的月球故事”查找。 | G0 |  [R02](https://cloud.google.com/blog/topics/retail/how-target-rebuilt-retail-discovery-with-spanner-graph) |
| G2 文档切分与检索排序 | 长文被切成小段。先找到候选段落，再按相关性排序。标题或日期与正文分开会丢失条件。 | 把“仅限南店”放在上一页，看下一页的时间被谁误用。 | G1 F2 | M4 [R07](https://aclanthology.org/2026.aacl-long.42/) · [R02](https://cloud.google.com/blog/topics/retail/how-target-rebuilt-retail-discovery-with-spanner-graph) |
| G3 企业知识库问答 | 确认门店和日期，筛选有效文件，核对原句，给出带出处的回答。证据冲突时说明无法确认。 | 同一个问题依次遇到旧公告、有效公告和互相矛盾的两份通知。 | G2 E1 |  [R07](https://aclanthology.org/2026.aacl-long.42/) · [R15](https://www.cac.gov.cn/2026-12/08/c_1798489292340534.htm) |
| G4 知识库更新与访问权限 | 更新原文后，搜索索引和已保存的结果也要更新。不同员工只能查到允许查看的内容。 | 店长修改通知后，网页、手机和店员后台各自什么时候能看到？ | G3 H1 |  [R02](https://cloud.google.com/blog/topics/retail/how-target-rebuilt-retail-discovery-with-spanner-graph) · [R11](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/) |
| G5 检索与回答的分别评测 | 先查系统有没有找到对的文件，再看回答是否受原文支持，最后看能否发现资料不足。 | 给两套系统同样的正确文件，分清“没找到”和“找到了却用错”。 | G4 J1 |  [R07](https://aclanthology.org/2026.aacl-long.42/) · [R10](https://openai.com/safety-alignment/eval-production-behavior-gap/) |

### H　AI 智能体与办公自动化

**助手说“已经帮你留书了”，订单在哪里？**　跟踪 AI 如何使用软件、执行操作，分清草稿、提交和办成。

| 编号与主题 | 知识内容 | 主图画什么 | 先修课 | 数学与资料 |
| --- | --- | --- | --- | --- |
| H0 AI 智能体与操作结果 | 智能体能选择并调用工具。聊天里的承诺、发出的请求、系统确认的记录是三件事。 | 一边显示“已预订”，另一边查订单号和库存是否真的变化。 | 无 |  [R08](https://github.blog/changelog/2026-07-23-github-mobile-fix-failing-actions-checks-with-copilot-cloud-agent/) · [R01](https://aws.amazon.com/blogs/machine-learning/cut-generative-ai-costs-code-for-rules-models-for-judgment/) |
| H1 工具调用与操作权限 | 模型把自然语言整理成软件能读的参数。应用检查格式、用户身份与权限，再决定是否执行。 | 把“替我留两本到明晚”写成书号、数量和截止日期，缺书号先追问。 | H0 A1 |  [R01](https://aws.amazon.com/blogs/machine-learning/cut-generative-ai-costs-code-for-rules-models-for-judgment/) · [R11](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/) |
| H2 任务规划与执行反馈 | 把目标拆成步骤，每次根据真实结果决定下一步，限制尝试次数，遇到冲突就暂停。 | 先查书，再预订。最后一本被买走时，什么条件允许换店？ | H1 A2 G1 |  [R08](https://github.blog/changelog/2026-07-23-github-mobile-fix-failing-actions-checks-with-copilot-cloud-agent/) · [R15](https://www.cac.gov.cn/2026-12/08/c_1798489292340534.htm) |
| H3 AI 编程与代码审查 | 从问题描述到修改文件、运行测试、检查差异，再由维护者决定是否合并。 | 预订页把两本记成一本。一条失败记录怎样变成经过复核的修复？ | H2 A1 |  [R08](https://github.blog/changelog/2026-07-23-github-mobile-fix-failing-actions-checks-with-copilot-cloud-agent/) · [R12](https://www.anthropic.com/research/working-with-ai) |
| H4 自动化流程的确认与撤销 | 请求超时可能已生效。用同一业务编号查询结果、防止重复提交，区分能撤回的修改和已发出的邮件。 | 顾客连按两次，画出两个请求怎样对应同一笔预订。 | H3 |  [R01](https://aws.amazon.com/blogs/machine-learning/cut-generative-ai-costs-code-for-rules-models-for-judgment/) · [R08](https://github.blog/changelog/2026-07-23-github-mobile-fix-failing-actions-checks-with-copilot-cloud-agent/) |
| H5 智能体的实际工作表现 | 区分一次演示、反复成功和遇到异常还能安全停下。统计人工接手、返工与未发现的错误。 | 办公助手和工厂方案助手都“完成任务”，验收的人分别要检查什么？ | H4 J3 |  [R10](https://openai.com/safety-alignment/eval-production-behavior-gap/) · [R15](https://www.cac.gov.cn/2026-12/08/c_1798489292340534.htm) · [R12](https://www.anthropic.com/research/working-with-ai) |

### I　机器人与强化学习

**仓库里的机器人怎样找到书、拿稳书、放对箱子？**　理解从观察到行动再到反馈的过程，区分规划、学习和控制。

| 编号与主题 | 知识内容 | 主图画什么 | 先修课 | 数学与资料 |
| --- | --- | --- | --- | --- |
| I0 机器人的感知与动作 | 相机看位置，传感器感受接触，控制器调整动作。识别出一本书只是第一步。 | 书滑了一点，下一次观察怎样改变抓取动作？ | 无 |  [R09](https://www.aboutamazon.com/news/operations/amazon-vulcan-robot-pick-stow-touch) |
| I1 状态、行动与奖励 | 机器人根据能观察到的情况选择行动。奖励给出学习信号，怎样设定会影响它学到的行为。 | 只奖励速度，和同时考虑书角是否压坏，会鼓励哪些行为？ | I0 |  [R09](https://www.aboutamazon.com/news/operations/amazon-vulcan-robot-pick-stow-touch) |
| I2 强化学习与长期回报 | 比较立即收益和之后的收益。探索新选择可能得到更好路线，也会带来试错成本。 | 模拟小车选近路或绕路，对照等待和拥堵形成的总用时。 | I1 A2 | M8 [R09](https://www.aboutamazon.com/news/operations/amazon-vulcan-robot-pick-stow-touch) |
| I3 机器人的反馈控制 | 给出目标位置，反复测量与目标的偏差，逐步修正。固定控制规则也能实现反馈。 | 传送带把书送偏 3 厘米，先修正 2 厘米，再测剩下的偏差。 | I2 |  [R09](https://www.aboutamazon.com/news/operations/amazon-vulcan-robot-pick-stow-touch) · [R14](https://www.news.cn/politics/20261208/f9c2fa34135e405fb800cbe170be94d9/c.html) |
| I4 仿真训练与真实环境 | 在模拟环境更换光线、摩擦力和包装，再用真实样本检查差距。异常情况由人接手。 | 同一本书换成反光包装，怎么判断位置，又该怎样调整动作？ | I3 |  [R09](https://www.aboutamazon.com/news/operations/amazon-vulcan-robot-pick-stow-touch) · [R14](https://www.news.cn/politics/20261208/f9c2fa34135e405fb800cbe170be94d9/c.html) |
| I5 机器人部署与人工分工 | 按货物种类、连续运行时长、损坏、停机和人工介入评估现场效果。 | 看完一次成功抓取，再看整班次有哪些包裹仍要人来处理。 | I4 |  [R09](https://www.aboutamazon.com/news/operations/amazon-vulcan-robot-pick-stow-touch) · [R14](https://www.news.cn/politics/20261208/f9c2fa34135e405fb800cbe170be94d9/c.html) |

### J　AI 评测、安全与社会影响

**一百件商品里只漏掉一件，为什么问题还很严重？**　学会看错误的类型、受影响的人、发生概率和补救办法。

| 编号与主题 | 知识内容 | 主图画什么 | 先修课 | 数学与资料 |
| --- | --- | --- | --- | --- |
| J0 准确率与漏检 | 假如 100 本书只有 1 本破损，全部判为完好，准确率能达到 99%，但唯一破损的那本漏掉了。 | 把唯一的坏书圈出来，给出两个分母，分别数所有书和坏书。 | 无 | M1 [R14](https://www.news.cn/politics/20261208/f9c2fa34135e405fb800cbe170be94d9/c.html) |
| J1 误报、漏报与判断标准 | 把实际结果和模型判断排成四格。降低报警门槛可能少漏检，也会增加复核工作。 | 调整报警门槛，跟踪同一批样品中哪些书改判了。 | J0 | M3 [R14](https://www.news.cn/politics/20261208/f9c2fa34135e405fb800cbe170be94d9/c.html) |
| J2 概率与模型校准 | 在大量相似预测中，比较模型给出的概率和实际发生比例。排序正确也可能把风险估高。 | 在标为“八成可能破损”的 50 件包裹里，有 30 件真坏了，本组实测六成。 | J1 B2 | M3 [R10](https://openai.com/safety-alignment/eval-production-behavior-gap/) · [R14](https://www.news.cn/politics/20261208/f9c2fa34135e405fb800cbe170be94d9/c.html) |
| J3 AI 问答的验收方法 | 保留一组常见、罕见和无法回答的问题。逐条记下证据是否正确、操作是否越权、该停时有没有停。 | 同一份退换货政策，比较普通订单、过期订单和无凭证订单。 | J2 G3 H1 |  [R07](https://aclanthology.org/2026.aacl-long.42/) · [R10](https://openai.com/safety-alignment/eval-production-behavior-gap/) |
| J4 AI 使用中的隐私与公平 | 区分资料里的文字和用户的操作指令，限制不必要的数据访问。分别看不同人群的误判与申诉机会。 | 比较语音客服对两种口音的转接率，核对样本量、噪声与人工入口。 | J3 |  [R06](https://deepmind.google/models/model-cards/gemini-4-audio/) · [R10](https://openai.com/safety-alignment/eval-production-behavior-gap/) · [R11](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/) |
| J5 AI 排行榜与真实效果 | 核对测试任务、重复次数、工具条件、题目是否见过，以及评分者会不会偏好某种回答。 | 给榜首模型换一批本店咨询，分开列出测评分数和问题解决率。 | J4 B3 | M2 M7 [R10](https://openai.com/safety-alignment/eval-production-behavior-gap/) · [R18](https://metr.org/blog/2026-02-24-uplift-update/) |

### K　算力、部署与使用成本

**手机能离线翻译，为什么有的请求还要发到云端？**　看清模型在哪里运行、为什么慢、钱花在哪里。

| 编号与主题 | 知识内容 | 主图画什么 | 先修课 | 数学与资料 |
| --- | --- | --- | --- | --- |
| K0 本地 AI 与云端 AI | 区分设备上完成的计算和传到服务器完成的计算。断网、隐私、耗电都会影响选择。 | 把书封识别分成手机处理和上传处理，标出照片离开设备的那一步。 | 无 |  [R06](https://deepmind.google/models/model-cards/gemini-4-audio/) · [R13](https://www.cac.gov.cn/2026-11/20/c_1796918603542950.htm) |
| K1 算力、内存与显存 | 芯片负责计算，存储器放模型和临时数据。搬运数据的速度也会影响等待时间。 | 画出一段文字从存储、读取到计算的过程，比较能装下和跑得快。 | K0 |  [R05](https://www.alibabacloud.com/help/en/model-studio/qwen4-35b-a3b) · [R17](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027) |
| K2 模型推理与等待时间 | 将排队、读入问题、生成第一个词元、继续输出拆开。缓存能复用部分计算，也要占空间。 | 同样长的回答，一次附书名，一次附整本目录，比较开始等待和读完用时。 | K1 E1 D1 | M2 [R05](https://www.alibabacloud.com/help/en/model-studio/qwen4-35b-a3b) · [R11](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/) |
| K3 AI 服务的单次成本 | 把模型调用、检索、人工复核和返工相加，再除以实际办成的件数。 | 假设处理 100 次咨询共花 60 元，办成 80 件，平均办成一件花 0.75 元。 | K2 | M8 [R11](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/) · [R16](https://www.alibabacloud.com/help/en/model-studio/token-plan-product-updates) · [R12](https://www.anthropic.com/research/working-with-ai) |
| K4 模型选择与服务切换 | 简单请求与复杂请求可以分给不同模型。先观察新方案会做何选择，再小范围启用，保留退回旧版的办法。 | 商品问答误判为投诉、投诉误判为问答，分别会多花多少钱？ | K3 J3 |  [R11](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/) · [R16](https://www.alibabacloud.com/help/en/model-studio/token-plan-product-updates) |
| K5 AI 芯片与数据中心 | 分清训练和日常运行的投入。看报告时分清芯片销量、设备使用率和一次任务的用电量。 | 从一张季度财报追到云服务账单，指出还缺哪些数据才能估算一次问答的耗电。 | K4 |  [R17](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027) · [R05](https://www.alibabacloud.com/help/en/model-studio/qwen4-35b-a3b) |

### L　AI 产业、工作与商业模式

**书店买了 AI 服务，钱付给谁，店员省下了什么？**　弄清谁在提供服务，员工的工作有哪些变化，公司花的钱有没有收回来。

| 编号与主题 | 知识内容 | 主图画什么 | 先修课 | 数学与资料 |
| --- | --- | --- | --- | --- |
| L0 AI 产业分工 | 从芯片、云服务、模型、应用到使用者，区分技术提供者、采购者和实际付费的人。 | 顾客免费提问，书店按月付费，沿着账单找出谁在提供哪项服务。 | 无 |  [R13](https://www.cac.gov.cn/2026-11/20/c_1796918603542950.htm) · [R17](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027) |
| L1 开放模型与商业服务 | 能下载模型、能看到训练代码、能获取数据、能否商用要分别查证。比较自行运行与购买服务。 | 书店请人维护模型和按次付费，各自还要承担哪些后续工作？ | L0 |  [R05](https://www.alibabacloud.com/help/en/model-studio/qwen4-35b-a3b) · [R16](https://www.alibabacloud.com/help/en/model-studio/token-plan-product-updates) |
| L2 AI 与岗位分工 | 把岗位拆成查资料、起草、审批和沟通。单个步骤省下时间，整件事可能仍在排队。 | 活动文案提前完成两天，审批仍在周五，顾客哪天能看到？ | L1 |  [R12](https://www.anthropic.com/research/working-with-ai) · [R18](https://metr.org/blog/2026-02-24-uplift-update/) |
| L3 AI 项目的投入与回报 | 先算原来的费用，再算使用 AI 的费用。计入接入费、人工复核、返工和质量变化，分清省工时和省现金。 | 相同 80 件办成的咨询，旧办法 72 元，新办法 60 元，若每月只做一批，能承担多少固定费用？ | L2 K3 | M8 [R12](https://www.anthropic.com/research/working-with-ai) · [R11](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/) |
| L4 企业采购与供应商依赖 | 比较数据能否迁出、模型下线如何替换、停机如何继续营业，以及出错后由谁处理。 | 服务升级后回答变长、账单变高，拿旧样本重测并比较备选方案。 | L3 K4 |  [R16](https://www.alibabacloud.com/help/en/model-studio/token-plan-product-updates) · [R11](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/) |
| L5 AI 产业报告与就业判断 | 把产品发布、企业试点、大规模使用和经营回报分开。区分采访、统计与因果证据。 | 对照中国服务登记、美国客户访谈与上游财报，哪些问题仍然没有答案？ | L4 B5 J5 | M1 M7 [R12](https://www.anthropic.com/research/working-with-ai) · [R13](https://www.cac.gov.cn/2026-11/20/c_1796918603542950.htm) · [R17](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027) · [R18](https://metr.org/blog/2026-02-24-uplift-update/) |

## 五、从哪里读起

**日常使用**　只想先看懂身边的 AI。分清生成、查证和实际办理，知道什么时候该核对。

A0 → E0 → G0 → F0 → H0 → J0

**办公与自动化**　经常处理文档、客服或团队协作。看懂资料、权限、执行记录与人工确认怎样衔接。

A0 → E0 → G0 → B0 → D0 → F0 → H0 → J0 → A1 → B1 → D1 → E1 → F1 → G1 → H1 → J1 → A2 → B2 → F2 → G2 → H2 → J2 → G3 → H3 → J3

**模型原理**　想继续学机器学习和大模型。看懂模型怎样从一次错误中学习，以及一段文字是怎样生成的。

E0 → B0 → C0 → D0 → F0 → B1 → C1 → D1 → E1 → F1 → C2 → D2 → F2 → E2 → D3 → E3

**产品与经营**　要买工具或负责项目预算。对照旧流程，算清一次成功交付的成本与返工代价。

A0 → E0 → B0 → D0 → J0 → K0 → L0 → B1 → D1 → E1 → J1 → K1 → L1 → K2 → L2 → K3 → L3

**产业观察**　想读懂模型发布、财报和就业研究。分辨模型规格、使用条件、商业收入和真实工作效果。

A0 → B0 → C0 → D0 → K0 → L0 → B1 → C1 → D1 → K1 → L1 → B2 → C2 → D2 → L2 → D3 → D4 → D5

### 四个反复出现的生活和工作案例

| 案例 | 怎样逐层深入 | 迁移到其他领域 | 相关单元 |
| --- | --- | --- | --- |
| 书店今晚几点关门 | 从会说一句话，走到能指出依据，再到知道什么时候应该说“不确定”。 | 门店通知换成公司的报销制度，检查地区、差旅日期与制度版本。 | E0 → G0 → G2 → G3 → G5 |
| 还要再进多少本书 | 销量受库存限制，推荐又影响销量。比较换书单前后要考虑哪些人看过。 | 超市补货、短视频推荐、活动报名。 | B0 → C0 → B3 → C3 → C5 |
| 读书会怎样按时办成 | 识别图片、准备海报、改报名页、检查确认邮件，分别留下能核对的结果。 | 会议纪要、项目审批、软件发布。 | F0 → H0 → A3 → F3 → H3 → J3 |
| 新系统值不值得买 | 算清仓库取货、质检出错和人工复核各要花多少钱，再跟采购费用比较。 | 仓储物流、工厂质检、客服外包。 | I0 → J0 → L0 → K3 → L3 → L5 |

### 八张按需查阅的数学图解

| 主题 | 用什么例子讲 | 相关单元 |
| --- | --- | --- |
| M1 比例与分母 | 18 个好评除以 20 次评价，还是除以全部 100 位顾客？ | B2 J0 L5 |
| M2 平均数与分布 | 大多数人只等一秒，为什么少数人等了半分钟？ | B5 K2 J5 |
| M3 条件概率 | 机器报警了，这件商品真的坏了的可能性有多大？ | J1 J2 C1 |
| M4 向量、矩阵与点积 | 给两本书各写下一排特征数值，再比较相同位置上的数。 | F2 G2 E2 D1 |
| M5 函数、误差与斜率 | 补货预测总比实际多两本，哪一个数该往下调？ | C2 D2 D3 |
| M6 指数与概率分配 | 模型给了三个候选词不同分数，怎样换算成加起来等于 1 的概率？ | E2 E3 |
| M7 抽样误差与对照实验 | 试用者只有十人，一人改变意见能让结果变多少？ | C5 J5 L5 B2 |
| M8 期望与单位成本 | 大多数请求很便宜，少量返工为什么能拉高平均费用？ | A4 I2 K3 L3 |

## 六、两篇样例

### G0　检索增强生成（RAG）

**书店今晚几点关门？** 假设这是同一家店、同一时区。书店的常规介绍写着每天 21:00 关门。今天店长另发公告，因盘点提前到 18:00 关门。这条通知只在今天生效。

[中文原创样张](../docs/posters/zh/G0.png) · [英文原创样张](../docs/posters/en/G0.png)

1. 只找到常规介绍。系统把它连同问题交给模型，模型可能答“21:00”。它引用的句子确实存在，但没有涵盖今天的例外。
2. 也找到了盘点公告。先确认发布者有权改时间、门店相符、今天生效，再把适用的原句交给模型。可以回答“今晚 18:00 关门，今天盘点，比平常早三小时”。
3. 如果截图没写日期，或两份有效公告互相矛盾，就说“我只能确认平常是 21:00，今晚还要向门店核实”。不能只挑发布日期较新的一条。

检索增强生成让系统在作答前先查资料。判断哪条规定有效，需要额外的筛选和核对。例中的时间和回答是教学假设，没有调用真实问答系统。

工作中，把“门店、今天、盘点公告”换成“分公司、出差日期、报销制度”。系统先查适用范围，再解释能报多少。若金额和日期有明确规则，可以交给程序计算。 [R07](https://aclanthology.org/2026.aacl-long.42/) · [R02](https://cloud.google.com/blog/topics/retail/how-target-rebuilt-retail-discovery-with-spanner-graph) · [R01](https://aws.amazon.com/blogs/machine-learning/cut-generative-ai-costs-code-for-rules-models-for-judgment/)

后续把检索记录和回答分开检查，才能知道该补资料、改搜索顺序，还是改回答方式。

### K3 → L3　AI 客服每月能省多少钱？

假设两种办法每月都收到 100 次咨询，按相同标准办成 80 件，其余情况的处理成本都计入本月。下表为虚构的每月费用，单位是人民币元。

| 处理办法 | 模型与检索 | 人工处理和复核 | 返工 | 合计 | 每办成一件 |
| --- | --- | --- | --- | --- | --- |
| 旧办法 | 0 | 64 | 8 | 72 | 0.90 |
| AI 辅助 | 12 | 36 | 12 | 60 | 0.75 |

- 计入人工和返工后，AI 方案每月少花 12 元。若另收每月 15 元固定服务费，总费用变成 75 元，比原来多 3 元。
- 如果没有额外固定费，却只办成 60 件，60 元除以 60 件，每件就要 1 元。剩下的问题由谁接手也要问清。
- 如果人工按固定工资发放，节省工时不一定减少工资支出。还应跟踪等待、投诉和误答，确认质量相当。

背景资料　[R11](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/) · [R12](https://www.anthropic.com/research/working-with-ai)。上述数字只用于示范计算。

## 七、编辑、更新与开源

### 每一篇怎样写、怎样画

**主标题说清知识主题**　写《商品推荐与点击记录》，下面再问“为什么买过一本恐龙书，首页全是恐龙？”避免让读者先猜代词和比喻。

**先说动作，再给术语**　先写“系统先从资料里找出相关段落，再让模型回答”，再告诉读者这种做法叫“检索增强生成（RAG）”。一个句子里尽量只放一个新概念。

**一张图讲清一件事**　上方画生活中的问题，中间画一次完整过程和条件变化后的另一种结果，底部给出读者能采取的行动。资料、计算、真实操作用不同符号与文字标明。

**把产业做法画进过程**　从真实材料中挑一个会改变结果的操作，如检查公告日期、模型切换或人工放行。主图画出这个操作在哪里发生。公司名、版本、数据期和证据局限跟图可查。

**图解承载主要内容**　中英文各用内置 GPT 图像工具制作独立主图，可放大和下载。语言切换保留课程位置。正文、完整算例、代码、术语和来源默认收起，另有等价文字说明。

**深入时交代完整条件**　解释因果步骤、数值和单位，给一个反例和一个现实取舍。可查数学小图，无需先学公式。不设练习、测验和作业。

**发布前逐项校对**　核查图中文字、箭头、事实、计算和中英文含义。保留提示词、图稿和审校记录，写明 AI 辅助和实际审阅范围。例子用虚构资料，真实统计必须可追溯。

### 资料更新

资料编辑跟踪变化，单元作者更新图文，技术审校者检查结论，维护者合并发布。一人兼任多个角色时如实记录。下面是拟议安排，当前没有运行自动任务。

| 时间 | 检查内容 | 处理方式 |
| --- | --- | --- |
| 每周 | 查看模型卡、开发者更新、企业公告、论文和国内公开资料。记录变更影响了哪一步。 | 先列候选。没有改变读者判断的消息不占用一课。 |
| 每两周 | 复核产品版本、定价、开放范围与接口。区分发布、受限预览和实际部署。 | 需要修改时替换案例和双语注释。图里出现了失效结论，也重做主图。 |
| 每月 | 核对产业案例、论文更正和新研究，追踪前一次报道有没有后续结果。 | 更新受影响的课程编号、核对日期、变化原因和下次复核日。 |
| 每季度 | 复看产业地图、财报和独立研究，重算典型费用，检查读者纠错记录。 | 公布新增、撤回和仍有争议的结论，保留历史版本。 |
| 每半年或随时纠错 | 复核基础原理和先修顺序。已知事实错误、服务下线或关键来源撤回立即处理。 | 到期未核实先标“待复核”，暂停时效性推荐，修订后再恢复。 |

### 发布计划

| 阶段 | 内容 | 通过条件 |
| --- | --- | --- |
| 试样｜3 篇 | 先做 G0 检索、J0 漏检和 L0 产业分工，验证过程图、数字图和产业关系图三种讲法。 | 请普通读者用自己的话说出答案为什么变了，记录实际卡住的词和图。正式发布时按首期目录排列。 |
| 首期｜12 篇 | 把试样补成首期，预计 24 张中英文主图。每篇至少配一条复核过的行业依据。 | 中英文、替代文字、算例、图中文字、手机阅读和来源均检查后再公开 v0.1。 |
| 第二至六期｜60 篇 | 每期按一层推进，每期 12 篇，按先修顺序分批制作。先用试样实耗估算产能。 | 每期补充或替换产业材料，检查链接和过期内容，再决定下一批规模。 |
| 持续扩展｜专题 | 用现有单元串联综合案例。候选有 AI 搜索、编程助手、短视频生成、端侧模型、具身智能、教育与科研。 | 有新机制才考虑新增基础单元，产品换代沿用原编号，保留历史。 |

### GitHub 开源准备

建议仓库名 `ai-explained-visually`。首期通过检查后再创建独立公开仓库。README 提供零基础入口、选读路线、当前进度与最近核对日。计划用 GitHub Pages 提供静态阅读，语言切换保留单元。

| 目录 | 内容 |
| --- | --- |
| curriculum/ | 课程地图、先修知识、期次和发布状态 |
| content/ | 双语正文、等价文字、术语和来源 |
| visual-assets/ | 原始提示词、主图、版本及图像审校记录 |
| radar/ | 按日期记录证据与影响的单元 |
| examples/ | 示例数据、算例和可选代码 |
| reviews/ | 读者反馈和审阅范围 |
| docs/ | 拟用于 Pages 的静态阅读页 |

纠错提交单元号、语言、原句、建议和证据。改动通过 Pull Request 复核。自动检查编号、链接、日期、双语完整性和算例，编辑确认事实后更新变更日志。

建议原创内容采用 CC BY 4.0，代码采用 MIT。公开前确认授权范围、署名及第三方材料条款。高校课件只链接，讲解、构图与案例自行创作。 [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [MIT](https://opensource.org/license/mit)

### 怎样判断课程是否有用

- 试读时记录读者在哪一步看不懂，能否从图里说清结果和例外。注明人数与背景，课程内不设置考题。
- 每条发布的产业事实都有原始链接、日期、范围和复核责任人。按期统计待复核条数、失效链接和已修正错误。
- 记录每篇的制图、校对和维护时间，先用三篇试样估算每季可完成的数量。

## 八、参考课程与原理资料

大学课程用来核对知识范围和先修关系，课程编排、解释、画面和脚本自行设计。

| 课程 | 参考范围 | 本项目的做法 |
| --- | --- | --- |
| [斯坦福 CS221](https://stanford-cs221.github.io/autumn2025/) | 搜索、逻辑、概率与连续决策 | 从取书路线和排班讲起，让读者在聊天机器人之外看到其他 AI 方法。对应 A、I。 |
| [斯坦福 CS336](https://cs336.stanford.edu/) | 分词、训练、系统优化和评估 | 追踪一段书评怎样生成，以及用户的等待时间花在哪里。对应 D、E、K。 |
| [MIT 6.036](https://ocw.mit.edu/courses/6-036-introduction-to-machine-learning-fall-2020/) | 表示、过拟合与泛化 | 先看断货记录和下一周的预测，再解释为什么要留出测试数据。对应 B、C、J。 |
| [MIT 6.S191](https://introtodeeplearning.com/) | 神经网络、视觉、语言和生成模型 | 同一本书分别用声音、照片和文字描述，观察各自遗漏的线索。对应 D、F。 |
| [普林斯顿 COS 324](https://paws.princeton.edu/courses/fall-2026/introduction-machine-learning) | 分类、回归、聚类、降维与强化学习 | 以同一份订单解释几种不同任务，先让人知道要预测什么。对应 B、C、I。 |
| [卡内基梅隆 17-445](https://mlip-cmu.github.io/s2025/) | 模型部署、质量保障、持续维护与责任 | 跟踪一次预订失败，讲检查、恢复、升级和责任分工。对应 G、H、J、K、L。 |

| 资料 | 发布或修订 | 用途 | 单元 |
| --- | --- | --- | --- |
| [Lewis 等 · 检索增强生成](https://arxiv.org/abs/2005.11401) | 2020-05，2021-04 修订 | 解释检索与生成的分工。书店的日期核对属于额外的业务规则。 | G0 G1 G2 E0 |
| [AWS · 零售预测中的缺失数据](https://docs.aws.amazon.com/forecast/latest/dg/howitworks-missing-values.html) | 页面未标发布日期 | 缺货期间无法从成交记录直接观察需求。仅引用数据处理示例。 | B0 B3 C2 |
| [Google Research · 语言模型与行程规划](https://research.google/blog/optimizing-llm-based-trip-planning/) | 2025-06-06 | 把理解偏好与满足时间和预算限制分开，迁移到取书和排班。 | A2 A3 H2 |
| [Google Research · 扩散模型的图像生成](https://www.research.google/blog/towards-demystifying-the-creativity-of-diffusion-models/) | 2026-07-15 | 用从噪声到图像的过程讲生成，不推测样图工具的内部实现。 | F3 |
| [Google DeepMind · 双足机器人足球实验](https://deepmind.google/research/publications/31284/) | 2024-04-10 | 这是从模拟环境转到实物的研究例子。和仓储现场的传感器案例分开说明。 | I1 I2 I4 |

## 九、18 条产业与研究资料

核对日均为 2026-12-12。来源只标月份就保留到月。下列日期区分发表、修订和数据覆盖期。对于产品和接口，制课前需重新核对当时状态。

### R01　规则能做的事，值得调用大模型吗？

[AWS 技术团队](https://aws.amazon.com/blogs/machine-learning/cut-generative-ai-costs-code-for-rules-models-for-judgment/)　·　工程建议　·　2026-11-17　·　客服流程的设计示例

AWS 用客服举例。检查订单号格式可以按规则办，判断顾客的意思则可能需要语言模型。

**怎样画**　把“检查订单号”和“理解投诉”画成两条路径，分别计算调用次数和出错后果。

**结论范围**　架构示例，没有给所有公司的节省比例。

对应 A0、A1、A2、A3、A4、H0、H1、H4　·　计划复核 2027-01-12

### R02　零售搜索为什么需要多种数据？

[Target 团队 / Google Cloud](https://cloud.google.com/blog/topics/retail/how-target-rebuilt-retail-discovery-with-spanner-graph)　·　企业实践　·　2026-08-04　·　2025 年假日季的导购产品及后续架构复盘

美国零售商 Target 介绍了自己的礼物导购应用。它把多种商品资料放在一起，既能按关键词和意思搜索，也能查商品之间的关系。

**怎样画**　顾客说“给八岁孩子的太空书”，语义匹配找主题，年龄与库存还要查具体字段。

**结论范围**　企业与供应商的技术复盘，未证明某个数据库适合所有商家。

对应 A0、A5、B0、B1、B4、C1、C3、F2、G0、G1、G2、G4　·　计划复核 2027-01-12

### R03　刷推荐时，平台要仔细比较多少件商品？

[Meta 工程团队](https://engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads/)　·　线上系统　·　2026-11-11　·　Intelligent Delivery 广告排序系统

Meta 介绍了广告系统如何决定多比较几条广告，还是花更多时间给少量广告打分。做决定时，还要考虑用户要等多久。

**怎样画**　让同一位读者等一秒。平台可以粗看更多本书，也可以仔细比较少数几本，推荐单会有什么不同？

**结论范围**　广告排序有自己的目标，推荐书籍还要关心退货和读者满意度。

对应 C0、C1、C2、C3、C4、C5　·　计划复核 2027-01-12

### R04　给广告打分的小模型，怎样向大模型学习？

[Meta 工程团队](https://engineering.fb.com/2026/10/13/ml-applications/generative-ads-model-gem-scaling-frontier-ads-ai/)　·　训练与部署　·　2026-10-13　·　2026 版广告推荐模型 GEM

Meta 介绍了如何用多个广告业务的数据训练一个大模型，再让实际给广告打分的小模型学习它提取的信息。

**怎样画**　把离线训练与在线打分分屏，标明哪些计算没有发生在顾客等待时。

**结论范围**　属于特定广告系统的厂商披露，迁移到新行业要重新评估。

对应 C5、D1、D2、D3、D4、D5、E2、E4　·　计划复核 2027-01-12

### R05　电脑能装下这个模型，回答问题就一定快吗？

[阿里云百炼](https://www.alibabacloud.com/help/en/model-studio/qwen4-35b-a3b)　·　模型说明　·　2026-12-10　·　Qwen4-35B-A3B，页面更新日，型号标注 2026 年 12 月发布

模型通过训练学到的数值叫参数。阿里云的说明写道，Qwen4-35B-A3B 共有约 350 亿个参数。模型生成文字时会一步步往下写，每一步约有 30 亿个参数参与计算。

**怎样画**　左边画存放整套模型需要多少空间，右边画生成一小段文字时哪些部分参与计算。再看电脑读取数据有多快。

**结论范围**　规格不能直接换算成显存、响应速度或账单，也不能据此推断训练数据开放。

对应 D5、E1、E2、E3、E5、K1、K2、K5、L1　·　计划复核 2026-12-26

### R06　我说“这本书”时，翻译软件能看见我指的是哪本吗？

[Google DeepMind](https://deepmind.google/models/model-cards/gemini-4-audio/)　·　模型卡　·　2026-12　·　Gemini 4 Audio，12 月版输入规格

按谷歌的模型说明，Live 能接收声音、图像、视频和文字。Live Translate 列出的输入只有声音。

**怎样画**　把读者说的“这一本”和镜头里的两册书并排，检查系统到底收到了哪几种信息。

**结论范围**　模型说明介绍了能接收哪些信息，实际应用传入的信号和嘈杂环境下的效果需另查。

对应 F0、F1、F2、F3、F4、J4、K0　·　计划复核 2026-12-26

### R07　搜到同一条规定，为什么仍会答错？

[Yao 等 / AACL-IJCNLP](https://aclanthology.org/2026.aacl-long.42/)　·　研究基准　·　2026-11　·　LawInForce-eCFR，805 对修订材料，3,220 个受控问题

论文将文件来源、指定日期有效性和对答案的支持分开检查。哪怕给出正确材料，生成仍可能出错。

**怎样画**　将“今日盘点”放进书店检索结果，补画日期、适用门店与证据不足时的回答。

**结论范围**　研究对象是有版本的美国法规文本，不能将该得分搬到书店或企业客服。

对应 E0、E4、G0、G2、G3、G5、J3　·　计划复核 2027-01-12

### R08　AI 改了代码，谁来确认改对了？

[GitHub 产品团队](https://github.blog/changelog/2026-07-23-github-mobile-fix-failing-actions-checks-with-copilot-cloud-agent/)　·　功能发布　·　2026-07-23　·　GitHub Mobile 当时的版本

GitHub 宣布，自动检查失败后，开发者可以在手机上请 Copilot 查找原因并尝试修复代码。

**怎样画**　把失败记录、修改、测试、审查和合并分成五个状态，迁移到预订网站。

**结论范围**　发布公告只说明当时提供该入口，不能证明修改正确或已合并。

对应 A4、H0、H2、H3、H4　·　计划复核 2026-12-26

### R09　仓库机器人怎样拿稳商品又不压坏它？

[Amazon 运营团队](https://www.aboutamazon.com/news/operations/amazon-vulcan-robot-pick-stow-touch)　·　现场部署　·　2026-06-04　·　Vulcan，2025 年介绍，2026 年 6 月更新

亚马逊介绍了仓储取放中的接触与力度感知，以及机器人和员工分工的情况。

**怎样画**　让同一个包裹从相机、接触反馈走到放置和人工接手。

**结论范围**　只说明特定仓储任务。不能据此推断通用家务能力或厂商采用的训练算法。

对应 A2、I0、I1、I2、I3、I4、I5　·　计划复核 2027-01-12

### R10　测试里表现好，实际工作中也一样吗？

[OpenAI 研究团队](https://openai.com/safety-alignment/eval-production-behavior-gap/)　·　厂商研究　·　2026-11-03　·　6 个模型，特定警示处理评测与筛选后的 Codex 使用情形

研究者挑出两组相似的任务，比较 AI 遇到警示后能否正确停下。在这项研究中，六个模型在测试中的成功率都低于实际使用中的成功率。

**怎样画**　把两种环境的任务说明、约束和成功定义摆在一起，先查可比性再读分数。

**结论范围**　情形经筛选和匹配，指标只看特定行为，差异方向不能外推到所有任务。

对应 B3、G5、H5、J2、J3、J4、J5　·　计划复核 2027-01-12

### R11　查营业时间和处理投诉，要用同一个模型吗？

[AWS 产品团队](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/)　·　受限预览　·　2026-12-01　·　Amazon Bedrock Gateway 与智能路由预览公告

AWS 介绍了一项试用功能。企业可以先看系统会把问题分给哪个模型、预计要花多少钱，再决定是否真的切换。

**怎样画**　给常规问询与复杂投诉各算一张账，增加误分流和转人工的代价。

**结论范围**　当时是受限预览。供应商早期节省估计不能用作采购承诺。

对应 B4、G4、H1、J4、K2、K3、K4、L3、L4　·　计划复核 2026-12-26

### R12　代码写得更快，为什么新功能还没上线？

[Anthropic 研究团队](https://www.anthropic.com/research/working-with-ai)　·　客户访谈　·　2026-11-23　·　58 家美国客户企业，66 次访谈。日期为发表日

受访者提到产出增加，也谈到编码加速后审查、销售或决策等环节需要跟上。

**怎样画**　画一周内起草、复核、返工与交付的队列，看哪一步开始排队。

**结论范围**　来自单一厂商的客户访谈，不能据此估计全行业净增效或岗位数量变化。

对应 A3、B1、B5、H3、H5、K3、L2、L3、L5　·　计划复核 2027-01-12

### R13　十个应用都用了 AI，背后就有十个模型吗？

[国家网信办](https://www.cac.gov.cn/2026-11/20/c_1796918603542950.htm)　·　行政统计　·　2026-11-20　·　中国，2026 年 9—10 月新增数

公告列出新增 133 款生成式人工智能服务完成备案，另有 224 款应用或功能完成登记。

**怎样画**　画一家模型服务商连接多款下游应用，分开写统计对象。

**结论范围**　两类记录不能相加当作模型数，也不表示活跃用户、营收或市场份额。

对应 A5、B5、K0、L0、L5　·　计划复核 2027-01-12

### R14　工厂用 AI 检查零件，还需要人复查吗？

[人民日报 / 新华网](https://www.news.cn/politics/20261208/f9c2fa34135e405fb800cbe170be94d9/c.html)　·　现场报道　·　2026-12-08　·　重庆赛力斯工厂，报道时点

报道描述了工厂用图像与大模型参与质检，以及用摄像设备扫描底盘检查装配的具体工位。

**怎样画**　从书封破损识别转到装配检查，画出缺陷样本、漏检与人工复核的位置。

**结论范围**　报道展示了应用环节，没有给出可独立验证的全厂漏检率。

对应 D0、D1、D4、F1、F5、I3、I4、I5、J0、J1、J2　·　计划复核 2027-01-12

### R15　工厂怎样让 AI 看懂零件和工序的关系？

[人民日报 / 中国网信网](https://www.cac.gov.cn/2026-12/08/c_1798489292340534.htm)　·　行业报道　·　2026-12-08　·　上海汽轮机厂工艺设计案例

报道提到上海汽轮机厂将工艺知识图谱与大语言模型结合，用在叶片工艺方案生成中。

**怎样画**　把“零件、工序、工装”的关系与书店的“图书、版本、适读年龄”并列，解释关系约束。

**结论范围**　报道没有公开充分的对照数据，不能由此推算回报率或推断审批已自动化。

对应 G3、H2、H5　·　计划复核 2027-01-12

### R16　服务名称没改，背后的 AI 会变吗？

[阿里云百炼](https://www.alibabacloud.com/help/en/model-studio/token-plan-product-updates)　·　服务变更　·　2026-11-25　·　Token Plan，变更自北京时间 11 月 25 日 10 时起

阿里云停用 qwen4-max-preview 后，使用旧名称的请求仍能得到回答。实际提供回答的模型换成了 qwen4-max，费用也按新规则计算。

**怎样画**　对照升级前后的服务名称、实际模型、同一批问题的回答和账单。

**结论范围**　只适用于公告涉及的服务和时间，其他渠道需查各自说明。

对应 E0、E5、K3、K4、L1、L4　·　计划复核 2026-12-26

### R17　芯片公司的数据中心收入说明了什么？

[NVIDIA 投资者关系](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)　·　公司财报　·　2026-11-17　·　2027 财年第三财季，截至 2026-10-25 的季度

公司披露当季数据中心收入为 1,076 亿美元。

**怎样画**　把芯片商的销售、云厂商的采购、书店的服务费分开画，防止重复统计。

**结论范围**　单一供应商的业务收入不等于 AI 应用收入、利润或全行业市场规模。

对应 K1、K5、L0、L5　·　计划复核 2027-01-12

### R18　谁愿意参加“不能用 AI”的实验？

[METR](https://metr.org/blog/2026-02-24-uplift-update/)　·　研究方法更新　·　2026-02-24　·　2025 年 8 月启动的开发者生产率后续实验

研究团队指出参与意愿变化和多智能体并行计时等问题削弱了后续估计的可信度。

**怎样画**　让“没报名的开发者”也出现在样本选择图里，与企业访谈并读。

**结论范围**　只说明该次实验的局限，不给出当前程序员普遍变快或变慢的结论。

对应 B2、B3、B5、C2、C5、J5、L2、L5　·　计划复核 2027-01-12

---

本规划使用 AI 辅助整理和制图，未经过独立专家审阅或读者试读。
