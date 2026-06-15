# AGENTS.md — 产品官网 (Django + Vue 3)

This document describes the project layout, how to run it, and known gotchas.
Any agent (or developer) touching this repo should read it first.

## 项目概述

一个以 **Django 5.1** 为后端、**Vue 3 + Vite 6** 为前端的“产品官网”站点。
后台使用 **django-simpleui**(中文界面),前台已经被 Vue 单页应用完全替换。

## 目录结构

`
C:\Users\Administrator\Documents\产品官网\
├── manage.py                       # Django 入口
├── runserver.bat                   # 一键启动脚本(必须用这个)
├── db.sqlite3                      # SQLite 数据库
├── product_website/                # Django 配置包
│   ├── settings.py                 # INSTALLED_APPS、LANGUAGE_CODE=zh-hans、TIME_ZONE=Asia/Shanghai
│   ├── urls.py                     # 三个 URL: admin/、""(vue_index)、^static/(?P<path>.+)$
│   ├── views.py                    # vue_index 和 static_serve_QQ999
│   ├── asgi.py / wsgi.py
│   └── __init__.py
├── website/                        # Django app(目前基本是空壳,留给未来 models/admin)
│   ├── apps.py                     # WebsiteConfig
│   ├── views.py / models.py / admin.py / tests.py
│   └── migrations/
├── staticfiles/                    # collectstatic 输出 + Vue build 拷贝
│   ├── index.html                  # Vue 入口
│   └── assets/
│       ├── index-mCGrF5NB.js       # Vue 编译后 JS(63 KB)
│       └── index-CEqckXKS.css      # Vue 编译后 CSS(950 B)
├── frontend/                       # Vue 3 源码
│   ├── src/                        # 组件、App.vue 等
│   ├── dist/                       # npm run build 输出(Vue build 后的最终产物)
│   ├── package.json                # vue ^3.5,vite ^6
│   ├── vite.config.js              # base='/static/',dev server 127.0.0.1:5173,/api proxy → :8000
│   └── .node/                      # 便携版 Node.js 22.11.0(无需全局安装)
└── .venv/                          # Python 虚拟环境
`

## 关键 URL

| URL | 用途 |
| --- | --- |
| http://127.0.0.1:8000/ | Vue 前台(首页) |
| http://127.0.0.1:8000/admin/ | Django 后台(simpleui 中文) |
| http://127.0.0.1:8000/admin/login/?next=/admin/ | 后台登录页 |
| http://127.0.0.1:8000/static/... | 静态资源(由我们自己的 view 服务) |
| http://127.0.0.1:5173/ | Vite dev server(开发时) |

## 超级管理员

- 用户名:lmadmin
- 密码:dmin123
- 邮箱:min.liu3@kgsolutions.com
- 昵称:lmcodex

## 启动

**总是** 使用 unserver.bat,不要直接 manage.py runserver:

`powershell
cd "C:\Users\Administrator\Documents\产品官网"
.\runserver.bat
`

脚本内容(固化两个关键参数):

`
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000 --noreload --nostatic
`

- --noreload:避免 reloader 子进程造成诊断困难
- --nostatic:**必须有**(见下方“已知坑”)

如果要跑 Vite 开发服务器(Vue HMR):

`powershell
cd "C:\Users\Administrator\Documents\产品官网\frontend"
.\.node\node-v22.11.0-win-x64\npm.cmd run dev
`

## 已知坑(踩过的雷)

### 1. --nostatic 必须保留

Django unserver 在 DEBUG 模式下会用 django.contrib.staticfiles.handlers.StaticFilesHandler 包裹 WSGI,**截获所有 /static/ 开头的请求**,直接调用 staticfiles.views.serve 处理,**完全不会走 URL 路由表**。

症状:访问 http://127.0.0.1:8000/static/assets/xxx.js 返回 404,错误信息格式是 '<path>' could not be found(反斜杠路径,因为 os.path.normpath),而且 404 页面里 “Raised by” 显示的是 product_website.views.static_serve_QQ999——但那只是 esolver_match._func_path,不是真正抛 404 的函数。

**修复**:启动时加 --nostatic,让我们的 static_serve_QQ999 接管 /static/ 请求。

### 2. PowerShell 路径中文显示问题

C:\Users\Administrator\Documents\产品官网 在 Python 内部(GBK 解码)有时显示为 恢瞳郊利 或 浜у搧瀹樼綉。**这是同一个目录**,不影响功能,但用 inspect.getsourcefile() 等工具看到的路径可能会让调试输出看起来像在另一个目录。

### 3. venv python.exe 是 launcher

.venv\Scripts\python.exe 是 Python Launcher for Windows(envlauncher),它会启动全局 Python(C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe)。这意味着 **Get-Process python 看到的 PID 是全局 Python,不是 venv launcher**。功能上没区别。

### 4. Vue 的 ase: '/static/'

rontend/vite.config.js 把 ase 设置为 /static/,所以 Vue build 产物里的 index.html 会引用 /static/assets/xxx.js、/static/assets/xxx.css。**如果改了这里,记得重新 
pm run build 并把 rontend/dist/* 同步到 staticfiles/**。

### 5. curl 在 PowerShell 里的怪行为

- curl -w "%{http_code}" -o  在 PowerShell 里会把 body 也输出到 stdout。
- 推荐:curl.exe -sS -o NUL -w '%{http_code}' "http://..."(用 curl.exe 而不是 curl 别名,避免 PowerShell 的 Invoke-WebRequest)。

### 6. 不要 cd 到中文目录后再 	askkill

如果路径含中文,有时 	askkill 会因为编码问题失败。改用 Get-CimInstance Win32_Process -Filter "Name='python.exe'" | ForEach-Object { taskkill /F /T /PID .ProcessId }。

### 7. 源码文件被存成 GBK 会导致全页 CJK 渲染成 �

**症状**:浏览器打开任意页面,中文字符全部变成 U+FFFD(`�`)tofu 方框(包括 H2、`.info-value`、`.lede` 等所有用 `var(--serif)` 或 `var(--sans)` 的位置)。NavBar 的品牌名有时候看着"正常",纯属浏览器对短字节序列的容错解析巧合,**不是真正常**。

**根因**:某个 `.vue` / `.css` / `.js` 文件被编辑器存成了 **GBK (CP936) 编码**,但 `<meta charset="UTF-8">` 和 Vite 都按 UTF-8 解析,GBK 双字节序列被当成无效 UTF-8 → 替换字符。

**快速诊断**(PowerShell):

```powershell
$enc = [System.Text.Encoding]::GetEncoding(936)
$utf8 = [System.Text.Encoding]::UTF8
Get-ChildItem -Recurse frontend/src -Include *.vue,*.css,*.js | ForEach-Object {
  $bytes = [System.IO.File]::ReadAllBytes($_.FullName)
  $hasBom = $bytes.Length -ge 3 -and $bytes[0] -eq 0xEF -and $bytes[1] -eq 0xBB -and $bytes[2] -eq 0xBF
  $content = $utf8.GetString($bytes)
  $hasRepl = $content.Contains([char]0xFFFD)
  if ($hasRepl) { Write-Host "GBK_FILE: $($_.FullName)" -ForegroundColor Red }
}
```

或者 Python 一行:

```python
from pathlib import Path
for f in Path('frontend/src').rglob('*.*'):
    if f.suffix in ('.vue','.css','.js') and f.read_bytes().count(b'ï»¿') == 0 and b'Ä' in f.read_bytes():
        print('GBK file:', f)  # C4 是 GBK 双字节高字节特征
```

**修复**:GBK → UTF-8(无 BOM),然后重新 build + 同步:

```powershell
$gbk = [System.Text.Encoding]::GetEncoding(936)
$utf8NoBom = New-Object System.Text.UTF8Encoding $False
$content = [System.IO.File]::ReadAllText("frontend/src/components/ContactPage.vue", $gbk)
[System.IO.File]::WriteAllText("frontend/src/components/ContactPage.vue", $content, $utf8NoBom)

# 重新构建并同步
cd frontend
.\.node\node-v22.11.0-win-x64\npm.cmd run build
Copy-Item -Recurse -Force .\dist\* ..\staticfiles\
```

**预防**:

- 编辑器(尤其是 VSCode/记事本)保存 `.vue` / `.css` / `.js` 时,显式选 **UTF-8 无 BOM**,编码选错后字节级别看不出来。
- 建议在 `frontend/.editorconfig` 里固化:`charset = utf-8`、`end_of_line = lf`、`insert_final_newline = true`。
- 临时文件用 GBK 打开(比如 Windows 记事本默认)再保存,会无声地把整个文件转 GBK。**禁用记事本编辑源码**。
- PowerShell 控制台显示 UTF-8 中文是乱码(`鏈嶅姟鐑嚎` 这种),但文件本身是 UTF-8 没坏——这是 console codepage 的问题,不要因此去 `Set-Content -Encoding UTF8`(默认会加 BOM,Vite 吃 BOM 但不优雅)。

### 8. `?` 占位符 vs 真正的图标

`frontend/src/components/ContactPage.vue` 早期版本里 4 张信息卡顶部 / 表单错误 / 表单成功 / footer 版权符号,全部是 ASCII `?` 占位符。**这些 `?` 是源代码字面量**,不是字体渲染问题。

替换约定:

- 信息卡:inline SVG,`stroke="currentColor"`,`color` 取 `.info-icon { color: var(--gold) }`,`viewBox="0 0 24 24"`,CSS 给 `.info-icon svg { width: 32px; height: 32px; }`。
- 表单 feedback:inline SVG,`.form-icon { width: 16px; height: 16px; vertical-align: -3px; margin-right: 6px; }`。
- Footer 版权:用 `©`(U+00A9),**不要** 用 `(c)` 或 `?`。

## 修改文件后要做的事

- 改了 product_website/views.py 或 product_website/urls.py:清理 __pycache__ 并重启 Django。
  `powershell
  Remove-Item -Recurse -Force .\product_website\__pycache__
  `
- 改了 Vue 源码(rontend/src/*):
  `powershell
  cd frontend
  .\node\node-v22.11.0-win-x64\npm.cmd run build
  # 把 dist 复制到 staticfiles/
  Copy-Item -Recurse -Force .\dist\* ..\staticfiles\
  `
- 改了 rontend/vite.config.js(尤其是 ase):同上,重新 build 并同步。

## 数据库

默认是 SQLite(db.sqlite3)。当前只存了超级管理员 lmadmin。如果需要重置:

`powershell
Remove-Item db.sqlite3
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
`

## 当前状态

- Django 服务器**已经在跑**(PID 监听 127.0.0.1:8000)
- 4 个核心端点全部 200
- Vue build 已就绪(staticfiles/index.html + ssets/*)
- 后台 simpleui 中文可用
