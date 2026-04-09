# 音频识别并按文字稿排序

这是一个独立工具，用于将 `input/audio/` 中的音频识别成文字，并根据 `input/script.md` 的文字稿顺序整理输出结果。

适合场景：

- 一批无序的短音频片段
- 一份已经确定好的口播稿或字幕稿
- 需要先识别音频内容，再按稿子顺序输出预览表和重命名结果

## 目录结构

```text
.
├── audio_ordering/
├── input/
├── output/
├── scripts/
└── tests/
```

## 运行环境

建议环境：

- Python 3.10 或更高版本
- 64 位 Windows、macOS 或 Linux
- 能正常安装 `pip` 依赖

关于 `faster-whisper`：

- 首次运行时会下载模型文件，因此第一次执行需要联网
- 没有独立 GPU 也可以运行，只是 CPU 推理会更慢
- 音频越长、数量越多，首次处理时间越久

当前工具默认支持的常见音频格式：

- `wav`
- `mp3`
- `m4a`
- `flac`
- `aac`
- `ogg`

## 安装

推荐先创建虚拟环境，再安装依赖：

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

如果你不使用虚拟环境，也可以直接运行：

```bash
python -m pip install -r requirements.txt
```

## 输入准备

运行前请准备：

- `input/audio/`：放待处理音频文件
- `input/script.md`：放文字稿或排序依据

## 使用

预览模式：

```bash
python scripts/order_audio_by_script.py --audio-dir input/audio --script-path input/script.md --output-dir output
```

执行模式：

```bash
python scripts/order_audio_by_script.py --audio-dir input/audio --script-path input/script.md --output-dir output --execute
```

## 输出结果

输出结果会写入 `output/`：

- `output/ordering_preview.csv`
- `output/ordering_preview.md`
- `output/sorted_audio/`

如果重复运行 `--execute`，工具会先清理旧的 `sorted_audio/` 内容，再写入当前结果，避免残留上一次的旧文件。

## 注意事项

- 原始音频不会被覆盖
- 低置信度匹配结果需要人工复核
- 第一次运行如果模型尚未下载，耗时会明显更长

## 测试

```bash
pytest -q
```
