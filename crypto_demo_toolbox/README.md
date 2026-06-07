# 基于 Python 的密码学算法与典型攻击演示工具箱

本项目用于《密码学导论》课程实践。项目以教学演示为目标，集成古典密码、RSA 加解密、SHA256/HMAC 摘要计算，以及 RSA 共模攻击、低指数广播攻击两个典型攻击复现实验。

## 功能

- Caesar 加密与解密
- Vigenere 加密与解密
- RSA 小参数教学加解密
- SHA256 与 HMAC-SHA256 计算
- RSA 共模攻击演示
- RSA 广播攻击演示
- 单元测试验证核心功能正确性

## 运行环境

- Python 3.9+
- 无第三方依赖

## 使用方法

```bash
python main.py
```

## 测试方法

```bash
python -m pytest tests
```

未安装 pytest 时，可先安装：

```bash
pip install pytest
```

## 目录结构

```text
crypto_demo_toolbox/
├── main.py
├── crypto_modules/
│   ├── classical.py
│   ├── rsa_demo.py
│   ├── hash_demo.py
│   └── attacks.py
├── tests/
│   └── test_toolbox.py
└── report/
```

## 注意事项

RSA 模块使用小参数，仅用于教学演示，不能用于真实安全场景。
