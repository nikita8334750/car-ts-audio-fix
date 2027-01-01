![Видео для автомагнитолы](docs/cover.svg)

# Видео для автомагнитолы

Подготовка видео в MPEG-TS с преобразованием звуковых дорожек через FFmpeg. Поддерживает пакетную обработку.

[Исходный код](src/car_ts_audio_fix/cli.py) · [Скачать ZIP](https://github.com/nikita8334750/car-ts-audio-fix/archive/refs/heads/main.zip) · [Каталог проектов](https://github.com/nikita8334750/project-lab)

[![CI](https://github.com/nikita8334750/car-ts-audio-fix/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/nikita8334750/car-ts-audio-fix/actions/workflows/ci.yml) · [MIT](LICENSE) · [Релизы](https://github.com/nikita8334750/car-ts-audio-fix/releases)

## Как это работает

```mermaid
flowchart LR
    A["MKV"] --> B["FFprobe"] --> C["FFmpeg"] --> D["MPEG-TS"]
```

Интеграционный тест создаёт секундный ролик с тишиной, запускает CLI и проверяет через FFprobe сохранение MPEG-2 Video и переход с AAC на MP2.

## Как проверить совместимость

Установите Python 3.11 или новее, FFmpeg и FFprobe. Из корня проекта выполните команды для установки и создания трёх коротких тестовых роликов.

```bash
python -m pip install -e .
car-ts-audio-fix movie.mkv --compat-test --test-seconds 20
```

Сравните звук на магнитоле в вариантах MP2, AC3 и AAC. По умолчанию утилита копирует видеопоток и преобразует первую звуковую дорожку в MP2, стерео, 48 кГц, 192 кбит/с.

## Быстрый старт

### Один файл

```bash
car-ts-audio-fix /path/video.mkv
```

### Папка рекурсивно

```bash
car-ts-audio-fix /path/videos --recursive --jobs 4
```

### Выбрать аудиодорожку

```bash
car-ts-audio-fix movie.mkv --audio-track 1
```

### Конвертировать все аудиодорожки

```bash
car-ts-audio-fix movie.mkv --all-audio
```

### Совместимость-тест (3 коротких файла)

```bash
car-ts-audio-fix movie.mkv --compat-test --test-seconds 20
```

Создаст:
- `movie.test_mp2.ts`
- `movie.test_ac3.ts`
- `movie.test_aac.ts`

### AAC в TS и LATM

Некоторые устройства ожидают LATM-пакетизацию AAC в TS:

```bash
car-ts-audio-fix movie.mkv --audio-codec aac --aac-latm
```

Для `--compat-test` флаг `--aac-latm` применяется к AAC-варианту теста.

### Safe-video (максимальная совместимость видео)

Если видео не воспроизводится на магнитоле, включите безопасный режим:

```bash
car-ts-audio-fix movie.mkv --safe-video
```

Видео перекодируется в H.264 baseline (`yuv420p`, level 3.1).

### Dry-run

Показать команды ffmpeg без выполнения:

```bash
car-ts-audio-fix movie.mkv --dry-run
```

## Важные опции

- `--audio-codec mp2|ac3|aac`
- `--audio-bitrate ...` (дефолты: mp2=192k, ac3=384k, aac=192k)
- `--sr 48000` (частота)
- `--ac 2` (каналы)
- `--skip-compatible` — пропускать уже совместимые `.ts`
- `--overwrite` — перезаписывать выходной файл
- `--outdir DIR` — отдельная директория вывода
- `--keep-original-audio` — оставить оригинальные дорожки + добавить совместимую

> ⚠️ Внимание: при `--keep-original-audio` магнитола может выбрать «не ту» дорожку и снова играть без звука. Поэтому по умолчанию эта опция выключена.

## Exit codes

- `0` — успех (включая skip)
- `2` — не найдены `ffmpeg`/`ffprobe`
- `3` — частичные ошибки в batch

## Ограничения и допущения

- Требуется внешняя установка `ffmpeg`/`ffprobe`.
- По умолчанию берется первая видеодорожка и первая аудиодорожка (или выбранная `--audio-track`).
- Для batch-режима ошибки отдельных файлов не останавливают весь запуск.
- В safe-video используется фиксированный baseline-профиль для максимальной совместимости, ценой скорости/качества.

## FAQ

### «Нет звука»

1. Проверьте, что файл действительно `.ts`.
2. Попробуйте `--compat-test` и выберите вариант, который реально звучит на устройстве.
3. Убедитесь, что выбрана правильная аудиодорожка (`--audio-track`).
4. Если исходник 5.1, оставляйте `--ac 2`.

### «Не идёт видео»

Запустите с `--safe-video`, чтобы перекодировать видео в максимально совместимый H.264 baseline.

### «Почему видео не перекодируется по умолчанию?»

Чтобы работать быстро и без потерь качества. Обычно проблема в аудио/контейнере, поэтому по умолчанию видео копируется (`-c:v copy`).
