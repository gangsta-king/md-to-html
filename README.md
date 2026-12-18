# Project: Markdown-to-HTML Converter

Эта программа **конвертирует** `Markdown` элементы в `html` элементы.

## Содержание

- [О проекте](https://github.com/gangsta-king/md-to-html.git)

- Этот проект помогает удобно и быстро **конвертировать** `Markdown` элементы в `html` элементы, что позволяет показывать содержание `Markdown` через ***IDE*** в браузере, а так же в **консоле**.

- Его можно использовать скачав сам файл ***`PYTHON`*** из общественного репозитория на [GitHub](https://github.com/gangsta-king/md-to-html.git) в ***IDE*** среде с **компилятором** или запускать его через терминал с помощъя команды `./convert.py` или `python3 convert.py`.

## О проекте

Это инструмент для веб разработчиков который упрощает работу с отчётами в масштабных проектах, и быстрого написания `html` элементов

> Записывает файл ===> обрабатывает ===> вывод в консоле ===> создание отдельного `html` файла.

![screenshot](images/image.png)

## Используемые технологии

- **PYTHON**

## Структура проекта

```
project_name/
├── main.py           # Основная программа
├── output_1.html      # Результат в html
└── README.md           # Документация проекта
```

## Установка и запуск

### 1. Клонирование репозитория
```bash
git clone https://github.com/gangsta-king/md-to-html.git
cd project_name
```

### 3. Запуск
```bash
python main.py
```

## Примеры использования

```
PS C:\Users\user> cd desktop
PS C:\Users\user\desktop> cd md-to-html
PS C:\Users\user\desktop\md-to-html> python convert.py
README.md
========== HTML RESULT ==========

<!DOCTYPE html>
<html lang='en'>

<head>
<meta charset='UTF-8'>
<title>Converted Document</title>
</head>
<body>

<h1>Project: Markdown-to-HTML Converter</h1>
<p>Эта программа <strong>конвертирует</strong> <code>Markdown</code> элементы в <code>html</code> элементы.</p>
<h2>Содержание</h2>
<ul>
<li><a href="https://github.com/gangsta-king/md-to-html.git">О проекте</a></li>
</ul>
<ul>
<li>Этот проект помогает удобно и быстро <strong>конвертировать</strong> <code>Markdown</code> элементы в <code>html</code> элементы, что позволяет показывать содержание <code>Markdown</code> через <strong>*IDE</strong><em> в браузере, а так же в </em><em>консоле</em>*.</li>
</ul>
<ul>
<li>Его можно использовать скачав сам файл <strong>*<code>PYTHON</code></strong><em> из общественного репозитория на <a href="https://github.com/gangsta-king/md-to-html.git">GitHub</a> в </em><strong>IDE</strong><em> среде с </em><em>компилятором</em>* или запускать его через терминал с помощъя команды <code>./convert.py</code> или <code>python3 convert.py</code>.</li>
</ul>
<h2>О проекте</h2>
<p>Это инструмент для веб разработчиков который упрощает работу с отчётами в масштабных проектах, и быстрого написания <code>html</code> элементов</p>
<blockquote><p>Записывает файл ===&gt; обрабатывает ===&gt; вывод в консоле ===&gt; создание отдельного <code>html</code> файла.</p></blockquote>
<p><a href="images/image.png">screenshot</a></p>
<h2>Используемые технологии</h2>
<ul>
<li><strong>PYTHON</strong></li>
</ul>
<h2>Структура проекта</h2>
<pre><code>
project_name/
├── main.py           # Основная программа
├── output_1.html      # Результат в html
└── README.md           # Документация проекта
</code></pre>
<h2>Установка и запуск</h2>
<h3>1. Клонирование репозитория</h3>
<pre><code>
git clone https://github.com/gangsta-king/md-to-html.git
cd project_name
</code></pre>
<h3>3. Запуск</h3>
<pre><code>
python main.py
</code></pre>
<h2>Примеры использования</h2>
<pre><code>

</code></pre>

</body>

HTML file successfully created!
PS C:\Users\user\desktop\md-to-html>
```