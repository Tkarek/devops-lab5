# Лабораторная работа № 5. CI/CD

Самостоятельный вариант по методичке. Приложение FastAPI хранит учебных пользователей в памяти. В файле `tests/test_user.py` пять тестов.

## 1. Проверить приложение у себя

Распакуй архив и открой PowerShell в папке с `Dockerfile`. Проверь версии.

```powershell
git --version
docker version
py -3.12 --version
```

Если установлен Python 3.12, выполни:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest -v tests/
```

Если Python 3.12 на компьютере отсутствует, те же тесты можно запустить в Docker. Для этого нужен работающий Docker Desktop.

```powershell
$lab5Path = (Get-Location).Path
docker run --rm --mount "type=bind,source=$lab5Path,target=/app,readonly" -w /app python:3.12-slim sh -c 'python -m pip install -q -r requirements-dev.txt && PYTHONDONTWRITEBYTECODE=1 python -m pytest -v -p no:cacheprovider tests/'
```

Сними экран после появления `5 passed`. Для проверки образа локально выполни:

```powershell
docker build -t lab5-my-app:local .
docker run --rm -d --name lab5-local -p 127.0.0.1:8000:8000 lab5-my-app:local
```

Открой [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs). В **GET /users/{user_id}** нажми **Try it out**, введи `1` и нажми **Execute**. Должен появиться статус `200` и пользователь `Anna`. Сними экран результата. Контейнер можно остановить командой `docker stop lab5-local`.

## 2. Создать репозитории и настроить доступ

1. На [GitHub](https://github.com/new) создай пустой репозиторий `devops-lab5`. Оставь выключенными пункты про README, .gitignore и лицензию. Скопируй адрес HTTPS.
2. На [Docker Hub](https://hub.docker.com/) создай репозиторий `my-app` в своём личном пространстве имён.
3. Открой в Docker Hub **Account settings → Personal access tokens**. Создай токен с правом **Read & Write** (или **Repo Read & Write**). В теге образа используется твой Docker ID.
4. На GitHub открой **Settings → Secrets and variables → Actions**. На вкладке **Variables** создай `DOCKERHUB_USERNAME` со своим Docker ID. На вкладке **Secrets** создай `DOCKERHUB_TOKEN` и вставь токен. Для отчёта можно снять экран со списком названий после сохранения. Значение токена в кадр попадать не должно.

## 3. Отправить код и запустить тесты в dev

В командах ниже замени `ТВОЙ_ЛОГИН` на логин GitHub. Папка из архива не содержит историю Git.

```powershell
git init -b main
git add src requirements.txt Dockerfile .gitignore .dockerignore
git commit -m "Initial Python app"
git remote add origin "https://github.com/ТВОЙ_ЛОГИН/devops-lab5.git"
git push -u origin main

git switch -c dev
git add tests .github requirements-dev.txt README.md
git commit -m "Add tests and CI/CD workflows"
git push -u origin dev
```

Если Git попросит настроить автора коммита, задай `git config user.name "Твоё имя"` и `git config user.email "Твой email для GitHub"` в этой папке, затем повтори команду commit. При запросе входа заверши его в браузере.

Открой вкладку **Actions** и запуск **Test Python App** на ветке `dev`. Дождись зелёной отметки, раскрой шаг **Run tests**, сфотографируй страницу с веткой и результатом.

## 4. Слить dev в main и проверить публикацию

```powershell
git switch main
git merge dev
git push origin main
```

В **Actions** для `main` должны последовательно пройти **Test Python App** и **Build and Delivery**. Второй процесс запускает задание публикации только после успешных тестов в `main`. Сними успешный шаг **Build and push image**. На Docker Hub в репозитории `my-app` открой вкладку **Tags** и сними тег `latest`.

## 5. Запустить образ из Docker Hub

Подставь свой Docker ID. Если репозиторий закрытый, сначала войди через `docker login`.

```powershell
docker pull ТВОЙ_DOCKER_ID/my-app:latest
docker run --rm -d --name lab5-from-hub -p 127.0.0.1:8000:8000 ТВОЙ_DOCKER_ID/my-app:latest
```

Открой [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) и повтори проверку GET для пользователя с ID 1. Если порт занят локальным контейнером, сначала выполни `docker stop lab5-local`. По окончании останови загруженный контейнер командой `docker stop lab5-from-hub`.
