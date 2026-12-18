# open-source-demo

一个零依赖的 Python 命令行文本统计器，用来快速查看一段文本的基本信息。

## 功能

- 统计行数、段落数
- 统计字符数（含空白与不含空白）
- 统计英文/数字词数与中文字符数
- 找出最长一行的长度
- 列出出现频率最高的英文/数字词

## 环境要求

- Python 3.8 或更高版本
- 只使用 Python 标准库，无需安装第三方依赖
- 输入文本建议使用 UTF-8 编码

## 运行方法

在项目目录中执行：

```powershell
python app.py --text "Hello world! 你好，世界！"
```

读取一个 UTF-8 文本文件：

```powershell
python app.py .\note.txt
```

通过管道从标准输入读取（PowerShell）：

```powershell
Get-Content .\note.txt -Raw | python app.py
```

直接运行：

```powershell
python app.py
```

此时程序会等待输入文本。输入完成后，在 Windows 上按 `Ctrl+Z` 再按回车；在支持 `Ctrl+D` 的系统中按 `Ctrl+D`。

查看全部参数：

```powershell
python app.py --help
```

只显示前 3 个高频词：

```powershell
python app.py --text "Python is simple and Python is useful." --top 3
```

## 项目结构

```text
open-source-demo/
├── .gitignore
├── LICENSE
├── README.md
└── app.py
```

## 许可证

本项目使用 MIT 许可证，详见 [LICENSE](LICENSE)。
