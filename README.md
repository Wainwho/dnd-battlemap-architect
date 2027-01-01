# D&D 5e Battlemap Architect

Установочный агентский скилл и кросс-платформенный плагин (`Agent Skills` / Antigravity / Claude Code / Gemini CLI / Codex / Cursor) для генерации тактических карт (`battlemaps`) под **D&D 5e** и VTT (**Foundry VTT**, **Roll20**, **Owlbear Rodeo**).

Главная идея — **сначала согласование планировки, потом рендер**: модель не имеет права генерировать финальное изображение или выдавать финальный промпт, пока пользователь явно не выберет один из 4 структурно разных вариантов планировки (`HARD GATE`).

---

## Установка

### 1. Универсально через `npx skills` (Claude Code, Antigravity, Codex, Cursor, Copilot, OpenCode)

```bash
npx skills add Wainwho/dnd-battlemap-architect
```

### 2. Claude Code (Marketplace / Plugin)

```bash
claude plugin marketplace add Wainwho/dnd-battlemap-architect
claude plugin install dnd-battlemap-architect@dnd-battlemap-architect-marketplace
```

### 3. Локальный инсталлятор (Windows PowerShell / macOS & Linux)

Клонируйте репозиторий и запустите скрипт под нужный агент:

```bash
git clone https://github.com/Wainwho/dnd-battlemap-architect.git
cd dnd-battlemap-architect
```

**Windows (PowerShell):**

```powershell
# Нативный плагин Antigravity (~/.gemini/config/plugins/dnd-battlemap-architect)
.\install.ps1 -Target antigravity

# Кросс-платформенная папка скиллов (~/.agents/skills/dnd-battlemap-architect)
.\install.ps1 -Target agents

# Claude Code (~/.claude/skills/dnd-battlemap-architect)
.\install.ps1 -Target claude

# Установить сразу для Antigravity + Claude Code + ~/.agents
.\install.ps1 -Target all
```

**macOS / Linux (Bash):**

```bash
# Нативный плагин Antigravity
bash install.sh --target antigravity

# Кросс-платформенная папка скиллов (~/.agents/skills/)
bash install.sh --target agents

# Claude Code / Codex / Gemini CLI / Cursor
bash install.sh --target claude
bash install.sh --target codex
bash install.sh --target gemini
bash install.sh --target cursor

# Установить в текущий проект (.agents/skills/) вместо глобальной установки
bash install.sh --target agents --scope project
```

### 4. Gemini CLI (Extension)

```bash
gemini extensions install https://github.com/Wainwho/dnd-battlemap-architect
```

### 5. ChatGPT (Custom GPT) и веб-чат Gemini (Gems)

Смотрите пошаговое руководство с готовой автономной инструкцией под лимит 8 000 символов Custom GPT (пользователям ничего прикреплять не нужно — стиль 2D-графики и 90° надир зашиты прямо в текст):
👉 **[docs/chatgpt-and-gemini-setup.md](./docs/chatgpt-and-gemini-setup.md)**

---

## Как это работает

### Этап 1: 4 варианта планировки (`HARD GATE`)

На любой новый запрос о карте (даже очень подробный или с прямой просьбой «нарисуй») первый ответ содержит **только**:

- подтверждение размера сетки (по умолчанию `16×12`, масштаб `1 клетка = 5 ft`, режим `no grid`);
- **4 принципиально разных варианта** в виде ASCII-схем с единой легендой:
  1. **Classic / Tactical** — понятная линия фронта, фокусная ось и живая асимметрия;
  2. **Asymmetric / Flanking** — узкие горлышки, фланги, обходные маршруты;
  3. **Multi-level / Hazard** — перепады высот, вода, пропасти, проломы и туннели;
  4. **Compact / Dense** — баррикады, колонны, плотные укрытия и зоны контроля;
- вопрос, какой вариант утверждаем (`1–4`) и какие правки внести перед рендером.

### Этап 2: Финальная карта (после подтверждения)

Только после явного выбора варианта (`1–4`) или явного снятия гейта (`skip layouts, generate now`) скилл собирает единый промпт на английском языке, подбирает точный `aspect_ratio` под сетку и рендерит карту с жёсткими правилами:

- **Точное следование ASCII без отсебятины** — модель не придумывает разрушения, проломы стен (`X`), руины, лишние двери или балконы, если пользователь их не просил; на Этапе 2 схема переносится строго по зонам с фиксацией целых стен и точного числа входов.
- **Честный 90° надир (Anti-RPG-Maker Lock)** — строгий горизонтальный архитектурный разрез сверху с жёстким запретом на всё, что связано с RPG Maker / 2.5D-наклоном камеры: никаких видимых вертикальных стен, полок с бутылками в фас, вертикальных колонн, арочных дверей, ножек столов и балясин перил.
- **2D ручная стилистика референсов** — чёткий тонкий чёрный контур, матовые акварельные/гуашевые заливки, мягкие тени и органичное внешнее окружение вместо глянцевого 3D CGI.
- **Коллизии, физика опор и многоэтажность** — пропы стоят на чистом полу с буферной зоной; лестницы ведут на реальные площадки; 2-й этаж совпадает по контуру и колоннам с 1-м и не копирует уличную дверь.
- **Иерархия света и чистота VTT** — 3 уровня света, отсутствие персонажей, токенов, компасов, шкал масштаба, текста и водяных знаков (`no grid` по умолчанию).

---

## Валидатор ASCII-сеток

В комплект входит CLI-валидатор `skills/dnd-battlemap-architect/scripts/validate_grid.py` (Python 3.9+, без внешних зависимостей). Он проверяет:

- компактные (`##..#`) и пробельные (`# # . . #`) сетки, в том числе внутри Markdown-блоков ```` ``` ````;
- точные размеры сетки (`--size WxH`) и соответствие символов легенде;
- наличие незаблокированных входов/проломов (`D`, `X`) и полную BFS-связность всех проходимых клеток;
- рекомендуемый `aspect_ratio` для генератора изображений.

```bash
python3 skills/dnd-battlemap-architect/scripts/validate_grid.py --size 16x12 layout.md
```

---

## Структура репозитория

```text
dnd-battlemap-architect/
├── plugin.json                                     # Манифест плагина Antigravity
├── gemini-extension.json                           # Манифест расширения Gemini CLI
├── .claude-plugin/
│   ├── plugin.json                                 # Манифест плагина Claude Code
│   └── marketplace.json                            # Манифест маркетплейса Claude Code
├── docs/
│   └── chatgpt-and-gemini-setup.md                 # Инструкция + промпт под ChatGPT Custom GPT и Gemini Gems
├── skills/
│   └── dnd-battlemap-architect/                    # Канонический пакет скилла (agentskills.io)
│       ├── SKILL.md                                # Главный файл скилла с YAML frontmatter
│       ├── references/
│       │   ├── visual-rules.md                     # Стандарты 90° надира, 2D-стиля, многоэтажности и света
│       │   ├── gotchas.md                          # Разбор типовых багов генерации и фиксы
│       │   └── asset-catalog.md                    # Каталог референсов и антипаттернов
│       ├── scripts/
│       │   └── validate_grid.py                    # Валидатор размеров, легенды и связности ASCII-сеток
│       └── assets/
│           ├── references/                         # 9 эталонных top-down VTT карт
│           └── anti-patterns/                      # 6 примеров частых ошибок генерации
├── install.ps1                                     # Инсталлятор для Windows (PowerShell)
├── install.sh                                      # Инсталлятор для macOS / Linux (Bash)
├── LICENSE                                         # Лицензия MIT
└── README.md
```

## Когда использовать

- Тактические карты для боёв D&D 5e (подземелья, сокровищницы, таверны, руины, башни, пещеры, переправы, лесные поляны).
- Сцены, где критичны честная геометрия 90° сверху, читаемые укрытия и отсутствие багов коллизий.

**Не подходит для:** карт мира/континента, гекс-кроулов, портретов персонажей, токенов, иконок предметов и изометрических/3D-иллюстраций.

## Лицензия

[MIT](./LICENSE)
