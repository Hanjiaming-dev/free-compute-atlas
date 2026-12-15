# 免费算力地图 · Free Compute Atlas

面向中国大陆学生的**正规免费算力**清单：每个平台的额度、绑卡要求、国内访问、AI 可调用性与过期时间，并标注核查方式——实测、官方、待复核，还是避坑。

**在线筛选版**（可按“无需信用卡 / 国内直连 / AI 可调用 / 学生专属 / 有 GPU”过滤）：
https://hanjiaming-dev.github.io/free-compute-atlas/

> 数据更新于 2026-12-15。额度以各平台官网实时页面为准。

## 清单

<!-- TABLE:START -->
| 平台 | 免费额度 | 门槛 | 标签 | 核查 |
|---|---|---|---|---|
| [Kaggle Notebooks](https://www.kaggle.com) | 2× Tesla T4（各 16GB 显存），GPU 约 30 小时/周，TPU 约 20 小时/周，单次最长约 12 小时 | 手机号验证，不用绑卡 | 无需信用卡、AI 可调用、有 GPU | 实测 2026-12-11 |
| [阿里魔搭 ModelScope](https://modelscope.cn) | A10 24GB 显存 36 小时（一次性）+ 8 核 32GB CPU 长期免费；AMD 活动另有 192GB 显存 100 小时 | 绑定阿里云账号并实名，不用绑卡 | 无需信用卡、国内直连、有 GPU | 实测 2026-12-13 |
| [腾讯云 Cloud Studio](https://cloudstudio.net) | 新版按机时计费：首次绑定腾讯云账号送 20 机时，每日签到领 2 机时（7 天内有效）；T4 16GB 显存扣 1.2 机时/小时，A10 24GB 扣 3.3 机时/小时（新版口径待官方页复核） | 微信登录并绑定实名腾讯云账号，不用绑卡 | 无需信用卡、国内直连、有 GPU | 待复核 2026-12-15 |
| [百度 AI Studio（飞桨星河社区）](https://aistudio.baidu.com) | 每日运行 Notebook 项目赠送算力卡：官方帮助文档称 V100 16GB 扣 0.5 点/小时、32GB 扣 1 点/小时；每日赠送点数官方新旧说法不一（旧文档称每天 12 小时，近期第三方称 8 点/天），待复核 | 百度账号登录，国内直连，不用绑卡 | 无需信用卡、国内直连、有 GPU | 待复核 2026-12-15 |
| [阿里云 PAI-DSW](https://help.aliyun.com/en/pai/product-overview/free-trial-guide) | 新用户免费试用：750 CU-小时/3 个月（每月 250，未用完月底过期），A10 24GB 显存机型扣 6.991 CU/小时，约可跑 107 小时 | 阿里云账号实名，DSW 新用户（从未建过实例）才能领，不用绑卡 | 无需信用卡、国内直连、有 GPU | 官方 2026-12-15 |
| [Google Colab](https://colab.research.google.com) | T4 16GB 显存，单次最长 12 小时，免费额度官方不公布、动态调整 | Google 账号，不用绑卡 | 无需信用卡、有 GPU | 官方 2026-12-13 |
| [Modal](https://modal.com/pricing) | 每月 $30 免费计算额度，可换约 50 小时 T4 或约 7.6 小时 H100（仅 GPU 部分） | 需要绑支付方式 | AI 可调用、有 GPU | 官方 2026-12-13 |
| [Hugging Face ZeroGPU](https://huggingface.co/docs/hub/spaces-zerogpu) | 免费账号 5 分钟/天共享 GPU（RTX Pro 6000，默认 48GB 显存），可托管 2 个演示应用 | 邮箱验证且账号满 30 天，不用绑卡 | 无需信用卡、有 GPU | 官方 2026-12-13 |
| [Lightning AI](https://lightning.ai/pricing) | 1 台免费 CPU 开发机（每 4 小时需重启）；注册赠送额度说法不一，最高约 $30，其中大头要绑卡解锁 | 不用绑卡可注册 | 无需信用卡、有 GPU | 待复核 2026-12-13 |
| [InstaBox](https://instabox.sh) | 免费机器 4 核 CPU / 8GB 内存 / 20GB 持久盘，带 Docker，可发布公网演示页 | GitHub 账号注册，不用绑卡 | 无需信用卡、AI 可调用 | 实测 2026-12-12 |
| [阿里云高校计划](https://help.aliyun.com/zh/document_detail/2881975.html) | 学生每年 300 元无门槛抵扣金（有效期 1 年）+ 99 元/年学生服务器（2 核 2GB） | 实名 + 学信网学生认证 | 无需信用卡、国内直连、AI 可调用、学生专属 | 官方 2026-12-13 |
| [Azure for Students](https://azure.microsoft.com/en-gb/free/students) | 学生 $100 云额度 / 12 个月，在读期间每年可续领 | 学校邮箱验证学生身份，不用绑卡 | 无需信用卡、AI 可调用、学生专属 | 官方 2026-12-13 |
| [Oracle Cloud 免费层](https://www.oracle.com/cloud/free/) | ARM 服务器 2 核 12GB 长期免费，看起来很香 | 注册必须绑 Visa/Mastercard 做验证 | AI 可调用 | 避坑 2026-12-11 |
<!-- TABLE:END -->

## 怎么读核查标签

- **实测**：维护者实际注册并跑通过，数字来自真实账号。
- **官方**：查过平台官网定价页或文档，未亲自开通。
- **待复核**：官网说法不一致或信息不足，写明不确定，不猜。
- **避坑**：看起来免费，但对目标人群实际用不了，写清卡在哪一步。

## 数据与自动化

- 唯一数据源是 [`data/platforms.json`](data/platforms.json)，结构化 JSON，可直接被程序和 AI agent 读取。
- [`scripts/build.py`](scripts/build.py) 从数据生成网页版（`docs/index.html`）和上表，改数据后跑一遍即可。
- [`scripts/check_sources.py`](scripts/check_sources.py) 检查每个平台来源链接是否还活着；GitHub Actions 每周自动运行，链接失效会让检查失败，提醒维护者复核。

## 收录原则

1. 只收录正规渠道：官方免费层、学生计划、公开活动。
2. 不收录多账号、绕验证、薅额度等玩法。
3. 每条必须写清门槛与限制，尤其是绑卡、实名、过期与“一次性还是每月”。
4. 不确定的数字标“待复核”，不把猜测写成事实。

## 贡献

发现额度变了、链接死了、或有新的正规渠道，欢迎提 issue 或 PR。提交新平台时请附官网链接，并说明你是否亲自开通验证过。格式见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## English

A verified map of legitimate free compute for students in mainland China: quotas, credit-card requirements, mainland accessibility, AI-agent callability, and expiry dates — each entry labelled by how it was checked (tested / official / unverified / pitfall). The dataset lives in [`data/platforms.json`](data/platforms.json); the filterable web version is at https://hanjiaming-dev.github.io/free-compute-atlas/

## License

[MIT](LICENSE)
