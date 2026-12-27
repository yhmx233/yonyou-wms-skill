# 用友低代码仓储验收 · Codex Skill

用来接手用友低代码仓储项目，核查入库、预占、退回、出库与拣货任务，生成下一位开发者可复查的交接记录。默认只读。仓库只含通用指南和虚构样例，不含应用源码、账号或教学环境数据。

## 安装

在 Codex 中发送以下指令，安装后重启 Codex。

> 请用 $skill-installer 安装 https://github.com/yhmx233/yonyou-wms-skill/tree/main/skills/yonyou-wms

也可以将 [yonyou-wms](skills/yonyou-wms) 文件夹复制到 ~/.codex/skills/ 下。

## 试用

> 用 $yonyou-wms 读取本地最新仓储交接，列出已验证、待验证和最先需要排查的风险，只读，不操作平台。

> 用 $yonyou-wms 核对本轮流水和期末库存。按单号列出异常，区分审批成功和实际过账。

离线示例需要 Python 3.9+，仅使用标准库。在仓库根目录运行

```sh
python skills/yonyou-wms/scripts/check.py skills/yonyou-wms/references/demo.csv
```

预期 10 笔流水、2 个库存维度，均已归零。工具按文件顺序检查从零开始的隔离批次，无法证明平台事务、审批或真实余额正确。实际验收请按[测试说明](skills/yonyou-wms/references/acceptance.md)另行回读。
