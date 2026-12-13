# 贡献指南

欢迎补充新平台或修正过期信息。请遵守收录原则：只收正规渠道，不收多账号、绕验证等玩法。

## 新增或修改平台

1. 编辑 `data/platforms.json`，每个平台包含：
   - `id`：英文短标识，如 `kaggle`
   - `name` / `url`：平台名与官网链接（必须是 https）
   - `category`：如 GPU 训练、云服务器、演示托管
   - `quota`：免费额度，写清是一次性还是每月/每周
   - `requirements`：门槛，如手机号、实名、绑卡、学生认证
   - `best_for` / `caveats`：适合做什么、有什么坑
   - `tags`：从 `nocard`、`china`、`agent`、`student`、`gpu` 中选
   - `verification`：`level`（tested / official / unverified / pitfall）、`date`（YYYY-MM-DD）、`note`（怎么核查的）
2. 运行 `python3 scripts/build.py` 重新生成网页和 README 表格。
3. 运行 `python3 tests/test_data.py` 确认数据格式无误。
4. 提交 PR，并在说明里写清信息来源；亲自开通验证过的请注明。

## 核查等级怎么选

- 真的注册并用过 → `tested`
- 只查了官网 → `official`
- 官网说法不一致或没查清 → `unverified`，并在 `caveats` 写明不确定点
- 看起来免费但目标人群用不了 → `pitfall`，写清卡在哪一步
