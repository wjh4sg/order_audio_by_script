# 音频识别并按文字稿排序

这是一个独立工具，用于将 `input/audio/` 中的音频识别成文字，并根据 `input/script.md` 的文字稿顺序整理输出结果。

## 使用

```bash
python scripts/order_audio_by_script.py --audio-dir input/audio --script-path input/script.md --output-dir output
```

运行前请准备好常见音频文件，例如 `wav`、`mp3`、`m4a`、`flac`、`aac` 或 `ogg`：

- `input/audio/`：放待识别的音频文件
- `input/script.md`：放文字稿或排序依据

输出结果会写入 `output/`。

如果你希望直接复制排序后的音频文件，可以再加上 `--execute`。
