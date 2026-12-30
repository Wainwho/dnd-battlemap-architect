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

### 5. Custom GPT (ChatGPT) / ручная вставка

Скопируйте содержимое [`skills/dnd-battlemap-architect/SKILL.md`](./skills/dnd-battlemap-architect/SKILL.md) в поле **Instructions** вашего Custom GPT или системный промпт.

---

## Как это работает

### Этап 1: 4 варианта планировки (`HARD GATE`)

На любой новый запрос о карте (даже очень подробный или с прямой просьбой «нарисуй») первый ответ содержит **только**:

- подтверждение размера сетки (по умолчанию `16×12`, масштаб `1 клетка = 5 ft`, режим `no grid`);
- **4 принципиально разных варианта** в виде ASCII-схем с единой легендой:
  1. **Classic / Tactical** — понятная линия фронта, симметрия или чёткий фокус;
  2. **Asymmetric / Flanking** — узкие горлышки, фланги, обходные маршруты;
  3. **Multi-level / Hazard** — перепады высот, вода, пропасти, проломы и туннели;
  4. **Compact / Dense** — баррикады, колонны, плотные укрытия и зоны контроля;
- вопрос, какой вариант утверждаем (`1–4`) и какие правки внести перед рендером.

### Этап 2: Финальная карта (после подтверждения)

Только после явного выбора варианта (`1–4`) или явного снятия гейта (`skip layouts, generate now`) скилл собирает единый промпт на английском языке, подбирает точный `aspect_ratio` под сетку и рендерит карту с жёсткими правилами:

- **Ортографическая проекция 90°** — без перспективы, точки схода и «колодезного» завала стен внутрь.
- **Анти-профиль** — вертикальные и объёмные объекты рисуются строго сверху (стоячее яйцо — почти круглый силуэт сверху; колонны, бочки и чаши — круги; статуи — шлем, плечи и база; печи, наковальни и камины — строго верхний срез).
- **Коллизии и физика опор** — статуи и пропы стоят только на свободном полу с буферной зоной; никаких наложений на сундуки, монеты и обломки; упавшие колонны и мосты опираются на две точки или лежат плоско; двери и лестницы не перекрыты мебелью; канаты и парные предметы логичны.
- **Иерархия света** — разделение на основной свет (порталы, руны, окна), вторичный (факелы, жаровни, очаги) и локальные акценты (свечи, лампы).
- **Чистота VTT** — окружение за стенами (порода, лес, берег — без пустых рамок), никаких персонажей, токенов, компасов, шкал, текста и водяных знаков (`no grid` по умолчанию).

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
├── skills/
│   └── dnd-battlemap-architect/                    # Канонический пакет скилла (agentskills.io)
│       ├── SKILL.md                                # Главный файл скилла с YAML frontmatter
│       ├── references/
│       │   ├── visual-rules.md                     # Стандарты проекции, окружения, воды и света
│       │   ├── gotchas.md                          # Разбор типовых багов генерации и фиксы
│       │   └── asset-catalog.md                    # Каталог референсов и антипаттернов
│       ├── scripts/
│       │   └── validate_grid.py                    # Валидатор размеров, легенды и связности ASCII-сеток
│       └── assets/
│           ├── references/                         # 9 эталонных top-down VTT карт
│           └── anti-patterns/                      # 4 примера частых ошибок генерации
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
