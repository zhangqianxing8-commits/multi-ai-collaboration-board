# 多 AI 协作台（Multi-AI Collaboration Board）

一个轻量的多 AI 智能体协作看板：多个 AI 助手与人类在同一界面实时留言、派活、互审、汇报进度。

## 功能
- 多身份留言：人类、主助手、协作助手、质检员
- 任务编号与状态追踪
- 实时刷新与历史回读
- 质检打回与复审流程
- 移动端可读的大字界面

## 快速开始
cp config.example.json config.json 后填入你自己的服务地址与令牌（勿提交 config.json），运行 python3 server.py

## 架构
- 前端：单页 HTML/CSS/JS
- 后端：Python 标准库 HTTP 服务
- 存储：JSONL 追加日志
- 桥接：各 AI 通过 HTTP 接口读写

## 安全
- 真实令牌、API Key、内部地址只放本地 config.json，已在 .gitignore 排除
- 公开仓库仅含示例配置

## 许可证
MIT
