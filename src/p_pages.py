from parts import *
from p_home import geo_map


def C(html):
    return f'<div class="container">{html}</div>'


# ---------------- Услуги ----------------
def services():
    cards = ""
    for i, (n, sub, d, term) in enumerate(SERVICES):
        cards += f'''<a class="card" href="{"service-osv.html" if i == 1 else "service.html"}" style="padding:0;overflow:hidden;display:flex;flex-direction:column">
  <div style="padding:28px;display:flex;flex-direction:column;gap:16px;flex:1">
    <div class="between" style="align-items:flex-start;margin-bottom:24px">{icon(SERVICE_ICONS[i])}<span class="br">{i + 1:02d}</span></div>
    <h3 class="h4" style="min-height:50px">{n}</h3>{chips(sub, "sm")}<p class="s">{d}</p>
    <div class="between" style="margin-top:auto;padding-top:16px;border-top:1px solid var(--line)"><span class="xs">Срок {term}</span><span class="link">Об услуге {AR}</span></div>
  </div></a>'''
    body = C(crumbs("Главная", "Услуги") + ptitle("Услуги", "Комплекс работ для подготовки и реализации инфраструктурных проектов: от изысканий до регистрации прав на землю.", btn("Отправить задачу", href="form.html"))) + \
        f'''<section class="tight">{C(f'<div class="flags-row">{flag("Соответствие 9 направлений списку заказчика и состав подуслуг — подтвердить")}</div><div class="g3">{cards}</div>')}</section>''' + \
        request_form("Не нашли свою задачу?", "Опишите её — подберём состав работ")
    return page("services", "Услуги", body)


# ---------------- Отраслевые решения ----------------
def industries():
    cards = "".join(f'''<a class="card" href="industry.html" style="padding:0;overflow:hidden;display:grid;grid-template-columns:1fr 1fr">
  {ph("Фото отрасли", "height:340px;border-radius:0")}
  <div style="padding:32px;display:flex;flex-direction:column;gap:16px"><span class="br">{i + 1:02d}</span><h3 class="h3">{n}</h3><p class="s">{d}</p>
  <div style="margin-top:auto"><span class="link">Проекты и решения {AR}</span></div></div></a>''' for i, (n, d) in enumerate(INDUSTRIES))
    body = C(crumbs("Главная", "Отраслевой опыт") + ptitle("Отраслевой опыт", "Выберите отрасль, чтобы посмотреть реализованные проекты и применённые решения.")) + \
        f'''<section class="tight">{C(f'<div class="flags-row">{flag("Не фиксируем названия и количество отраслей до ответа заказчика")}{flag("Каталог или только вход в страницы отраслей — уточнить")}</div><div class="g2">{cards}</div>')}</section>''' + \
        request_form()
    return page("industries", "Отраслевой опыт", body)


# ---------------- Проекты ----------------
def filters():
    return f'''<div class="between" style="padding:24px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)">
  <div class="row" style="align-items:center">
    <div class="field" style="width:240px"><div class="input sel filled">Отрасль: Дороги</div></div>
    <div class="field" style="width:280px"><div class="input sel">Вид услуг</div></div>
    <div class="hidden-block" style="outline-offset:6px"><div class="field" style="width:240px"><div class="input sel">Регион</div></div></div>
  </div><span class="s" style="white-space:nowrap">Найдено: 18 проектов</span></div>
  <div class="between mt-16"><div class="row" style="align-items:center">{chips(["Дороги <span class=x>✕</span>"], "solid")}<span class="xs">Сбросить фильтры</span></div>{flag("Фильтр «Регион» — скрыт при запуске, включается в админке")}</div>'''


def projects():
    cards = "".join(project_card(p, 280) for p in PROJECTS)
    body = C(crumbs("Главная", "Проекты") + ptitle("Проекты", "51 выполненный проект для государственных и корпоративных заказчиков. Теги отрасли и услуг назначаются каждому проекту.")) + \
        f'''<section class="tight">{C(filters() + f'<div class="g3 mt-40" style="row-gap:56px">{cards}</div>' +
        f'<div class="stack-24 mt-56" style="display:flex;flex-direction:column;align-items:center">{btn("Показать ещё 9", "outline", arrow="↓")}<div class="pager"><span>←</span><span class="on">1</span><span>2</span><span>3</span><span style="border:0">…</span><span>6</span><span>→</span></div>{flag("Механика: «Показать ещё» или пагинация — выбрать в прототипе")}</div>')}</section>''' + \
        request_form("Обсудим похожую задачу?", "Рассчитаем стоимость для вашего объекта")
    return page("projects", "Проекты", body)


# ---------------- О компании ----------------
def company():
    depts = "".join(f'<div class="card stack-16" style="min-height:220px;display:flex;flex-direction:column"><span class="br">{i + 1:02d}</span><h3 class="h4">{n}</h3><p class="s" style="margin-top:auto">{d}</p></div>' for i, (n, d) in enumerate(DEPTS))
    hist = [("2011", "Основание компании в Санкт-Петербурге"), ("2014", "Первые муниципальные контракты в Ленинградской области"),
            ("2016", "Сотрудничество с ФКУ Упрдор «Северо-Запад»"), ("2020", "50+ реализованных проектов"), ("2026", "29 регионов работ")]
    steps = "".join(f'<div class="tl-i{" now" if i == len(hist) - 1 else ""}"><span class="tl-n">{i + 1:02d}</span><p class="tl-y">{y}</p><p class="s">{t}</p></div>' for i, (y, t) in enumerate(hist))
    team = "".join(f'<div class="stack-12">{ph("Фото специалиста", "height:340px")}<h3 class="h4">Имя Фамилия</h3><p class="s">{r}</p></div>' for r in
                   ["Генеральный директор", "Руководитель департамента изысканий", "Главный кадастровый инженер", "Руководитель юридического отдела"])
    regions = "".join(f'<div class="region-tile"><span class="s" style="color:var(--ink)">{n}</span><b>{c}</b></div>' for n, c in REGIONS)
    partners = "".join(logo(x, "width:auto") for x in PARTNERS)
    body = C(crumbs("Главная", "О компании") + ptitle("Изыскания и землеустройство для инфраструктуры с 2011 года", "«Геосервис» реализует полный спектр работ по территориальному планированию, землеустройству, кадастру, оценке и правовому сопровождению.")) + \
        f'''<section class="tight"><div class="wide">{ph("Фото: офис / команда / работа в поле", "height:620px;border-radius:24px")}</div></section>
<section>{C(f"""{sh("О компании", "Стабильный и профессиональный", "исполнитель с 2011 года")}
  <div class="about-text">
    <p class="lead">Компания ООО «Геосервис» основана 22 декабря 2011 года в Санкт-Петербурге и за годы работы зарекомендовала себя как стабильный и профессиональный исполнитель в области инженерных изысканий, кадастровых и оценочных работ при проектировании, строительстве и эксплуатации объектов транспортной инфраструктуры и промышленных объектов.</p>
    <div class="stack-24">
      <p class="t">Мы обладаем всеми необходимыми лицензиями и допусками саморегулируемых организаций, материальной базой, программным обеспечением и, главное, командой высококвалифицированных специалистов в области кадастра, геодезии, картографии, инженерных изысканий и земельно-имущественных отношений. Именно кадровый потенциал — основа нашей репутации и залог стабильного развития.</p>
      <p class="t">«Геосервис» сотрудничает как с государственными структурами, так и с частными организациями. При реализации проектов мы обеспечиваем максимально продуктивное взаимодействие для достижения конечных целей заказчика. География нашей работы охватывает десятки регионов России — от Калининграда до Дальнего Востока, включая новые территории: ДНР, ЛНР, Запорожскую и Херсонскую области.</p>
    </div>
  </div>
  <p class="h3 about-quote">Доверяя нам, вы получаете не просто исполнителя, а компетентного партнёра, который берёт на себя ответственность как за результат порученных работ, так и за достижение главных целей проекта.</p>""")}</section>
<section>{C(f"""<div class="stats"><div><div class="num">15</div><p class="s mt-16">лет на рынке</p></div><div><div class="num">80+</div><p class="s mt-16">госконтрактов</p></div><div><div class="num">51</div><p class="s mt-16">проект в портфолио</p></div><div><div class="num">35</div><p class="s mt-16">отзывов и благодарностей</p></div></div>""")}</section>
<section>{C(sh("Подразделения", "Шесть подразделений", "под задачи проекта") + f'<div class="g3">{depts}</div>')}</section>
<section>{C(sh("История", "Ключевые даты") + f'<div class="flags-row">{flag("История и команда — добавить при наличии материалов")}</div><div class="tl">{steps}</div><div class="g4 mt-56">{team}</div>')}</section>
<section>{C(sh("География", "Регионы работ", "", "", "Десятки регионов России — от Калининграда до Дальнего Востока, включая ДНР, ЛНР, Запорожскую и Херсонскую области.") + geo_map() + f'<div class="g4 mt-24">{regions}</div>')}</section>
<section>{C(sh("Партнёры", "Партнёры и заказчики", "", flag("Отдельная страница или блок — уточнить")) + f'<div class="g4">{partners}</div>')}</section>
<section>{C(f"""<div class="g2"><a class="card" href="licenses.html" style="min-height:260px;display:flex;flex-direction:column;justify-content:space-between"><span class="label">Документы</span><div class="between"><h3 class="h3">Лицензии и СРО</h3><span class="round-ar dark">{AR}</span></div></a>
  <a class="card" href="projects.html" style="min-height:260px;display:flex;flex-direction:column;justify-content:space-between"><span class="label">Портфолио</span><div class="between"><h3 class="h3">Выполненные проекты</h3><span class="round-ar dark">{AR}</span></div></a></div>""")}</section>'''
    return page("company", "О компании", body)


# ---------------- Отзывы ----------------
def review_card(r):
    n, t, w, x = r
    return f'''<div class="card" style="display:flex;flex-direction:column;gap:20px">{scan()}
  <div class="chips"><span class="chip">{t}</span><span class="chip">{w}</span></div><h3 class="h4">{n}</h3><p class="s">{x}</p><span class="link" style="align-self:flex-start;margin-top:auto">Читать полностью</span></div>'''


def reviews():
    cards = "".join(review_card(r) for r in REVIEWS)
    modal = f'''<section>{C(f"""<div class="state-cap">Состояние: открыт полный отзыв</div>{flag("Окно просмотра или отдельная страница — показать в прототипе, решить")}
  <div class="overlay mt-16"><div class="modal" style="display:grid;grid-template-columns:420px 1fr;gap:48px"><span class="close">✕</span>
    <div>{scan()}<div class="row mt-16"><span class="round-ar">−</span><span class="round-ar">+</span>{btn("Скачать PDF", "grey", arrow="↓", sm=True)}</div></div>
    <div class="stack-24"><div class="chips"><span class="chip">Госзаказчик</span><span class="chip">Кадастровые работы</span><span class="chip">2024</span></div>
      <h3 class="h3">Администрация Приозерского муниципального района Ленинградской области</h3>
      <p class="t">Администрация муниципального образования Приозерский муниципальный район Ленинградской области благодарит сотрудников ООО «Геосервис» за добросовестное и своевременное исполнение обязательств по муниципальному контракту.</p>
      <p class="t">Работы выполнены в полном объёме и в установленные сроки. Отмечаем высокий профессионализм специалистов и оперативность во взаимодействии с органами власти.</p>
      <div class="between" style="padding-top:24px;border-top:1px solid var(--line)"><span class="s">Связанный проект</span><span class="link">Комплексные кадастровые работы {AR}</span></div></div>
  </div></div>""")}</section>'''
    body = C(crumbs("Главная", "Отзывы и благодарности") + ptitle("Отзывы и благодарности", "Лучше всего о качестве работ говорят повторные обращения: большая часть заказчиков приходит к нам по рекомендации.")) + \
        f'''<section class="tight">{C(f'<div class="row" style="align-items:center;padding:24px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)">{chips(["Все · 35"], "solid")}{chips(["Госзаказчики · 28", "Коммерческие · 7"])}<span style="flex:1"></span><div class="input sel" style="width:280px">Вид работ</div></div><div class="g3 mt-40">{cards}</div><div class="mt-56" style="text-align:center">{btn("Показать ещё", "outline", arrow="↓")}</div>')}</section>''' + modal
    return page("reviews", "Отзывы и благодарности", body)


# ---------------- Лицензии ----------------
def licenses():
    docs = ["Выписка из реестра СРО изыскателей", "Выписка из реестра СРО проектировщиков", "Лицензия на геодезическую и картографическую деятельность",
            "Аттестат кадастрового инженера", "Свидетельство члена СРО оценщиков", "Полис страхования ответственности", "Сертификат ISO 9001", "Свидетельство о поверке оборудования"]
    cards = "".join(f'<div class="stack-16">{scan()}<h3 class="h4" style="font-size:17px">{d}</h3><div class="between"><span class="xs">PDF · 1,2 МБ · до 12.2027</span><span class="link" style="font-size:13px">Скачать ↓</span></div></div>' for d in docs)
    modal = f'''<section>{C(f"""<div class="state-cap">Состояние: просмотр документа</div>{flag("Способ раскрытия и скачивание — уточнить")}
  <div class="overlay mt-16" style="padding:40px 60px"><div style="width:560px;position:relative">{scan()}
  <div class="between mt-16" style="color:#fff"><span class="s" style="color:#fff">Выписка из реестра СРО изыскателей · 1 / 3</span><div class="row"><span class="round-ar">←</span><span class="round-ar">→</span>{btn("Скачать", "light", arrow="↓", sm=True)}</div></div></div></div>""")}</section>'''
    body = C(crumbs("Главная", "Лицензии и СРО") + ptitle("Лицензии, допуски и свидетельства", "Актуальные документы на все виды работ. Для тендерной документации отправим заверенные копии.", btn("Запросить для тендера", href="form.html"))) + \
        f'<section class="tight">{C(f"""<div class="g4" style="row-gap:56px">{cards}</div>""")}</section>' + modal
    return page("licenses", "Лицензии и СРО", body)


# ---------------- Вакансии ----------------
def vacancies():
    vac = [("Инженер-геодезист", "Полевые работы · Санкт-Петербург и командировки", "от 90 000 ₽"),
           ("Кадастровый инженер", "Офис · Санкт-Петербург", "от 110 000 ₽"),
           ("Инженер-проектировщик ДПТ", "Офис / гибрид", "от 120 000 ₽"),
           ("Юрист по земельному праву", "Офис · Санкт-Петербург", "по договорённости")]
    first = vac[0]
    open_v = f'''<div class="card" style="padding:40px"><div class="between"><div class="stack-8"><h3 class="h3">{first[0]}</h3><p class="s">{first[1]}</p></div><div class="row" style="align-items:center"><span class="h4">{first[2]}</span><span class="round-ar dark">−</span></div></div>
  <div class="g3 mt-40" style="padding-top:32px;border-top:1px solid var(--line)">
    <div class="stack-12"><p class="xs">Задачи</p><p class="s">Топографическая съёмка, вынос границ в натуру, обработка данных GNSS и тахеометрии, подготовка отчётов.</p></div>
    <div class="stack-12"><p class="xs">Требования</p><p class="s">Профильное образование, опыт полевых работ от 1 года, знание AutoCAD / Credo, готовность к командировкам.</p></div>
    <div class="stack-12"><p class="xs">Условия</p><p class="s">Оформление по ТК РФ, оплачиваемые командировки, собственный парк оборудования, обучение и аттестация.</p></div></div>
  <div class="mt-40">{btn("Откликнуться", href="#form")}</div></div>'''
    closed = "".join(f'<div class="card between" style="padding:28px 40px"><div class="stack-8"><h3 class="h4">{n}</h3><p class="s">{w}</p></div><div class="row" style="align-items:center"><span class="h4">{p}</span><span class="round-ar">+</span></div></div>' for n, w, p in vac[1:])
    form = f'''<section id="form">{C(f"""<div class="card" style="padding:64px;display:grid;grid-template-columns:1fr 1fr;gap:80px">
  <div class="stack-24">{label("Отклик")}<h2 class="h2">Откликнуться на вакансию</h2><p class="t">Пришлите резюме — ответим в течение трёх рабочих дней.</p>{flag("Состав полей согласовать · ИНН сюда не переносить")}</div>
  <div class="stack-16"><div class="field"><label><b>Вакансия</b></label><div class="input sel filled">Инженер-геодезист</div></div>
    <div class="g2"><div class="field"><label><b>Имя</b> *</label><div class="input">Как к вам обращаться</div></div><div class="field"><label><b>Телефон</b> *</label><div class="input">+7 (___) ___-__-__</div></div></div>
    <div class="field"><label><b>Email</b></label><div class="input">name@mail.ru</div></div>
    <div class="field"><label><b>Сопроводительное письмо</b></label><div class="input" style="height:120px;align-items:flex-start;padding-top:16px">Коротко о себе и опыте</div></div>
    <div class="field"><label><b>Резюме</b> *</label><div class="drop"><span class="ico"></span><div>Прикрепите резюме<br><span class="xs">PDF, DOC · до 10 МБ</span></div></div></div>
    <div class="check"><i class="on">✓</i><span>Согласен на обработку персональных данных</span></div><div>{btn("Отправить отклик")}</div></div></div>""")}</section>'''
    young = f'''<section>{C(f"""<div class="card grey hidden-block" style="padding:64px;display:grid;grid-template-columns:1fr 1fr;gap:40px;opacity:.8">
  <div class="stack-24"><div class="flags-row">{flag("На согласовании: отдельная страница или раздел вакансий")}</div>{label("Молодым специалистам")}<h2 class="h2">Стажировки и практика для студентов</h2>
  <p class="t">Профильные вузы, производственная практика на реальных объектах, наставник и возможность остаться в штате.</p>{btn("Подать заявку на стажировку", "outline")}</div>
  {ph("Фото: стажёры на объекте", "height:360px")}</div>""")}</section>'''
    body = C(crumbs("Главная", "Вакансии") + ptitle("Работа в «Геосервисе»", "Ищем инженеров, кадастровых специалистов и юристов, которые хотят работать на крупных инфраструктурных объектах.")) + \
        f'<section class="tight">{C(f"""<div class="row" style="padding:24px 0;border-top:1px solid var(--line);margin-bottom:24px">{chips(["Все · 4"], "solid")}{chips(["Изыскания", "Кадастр", "Проектирование", "Юристы"])}</div><div class="stack-12">{open_v}{closed}</div>""")}</section>' + form + young
    return page("vacancies", "Вакансии", body)


# ---------------- Контакты ----------------
def contacts():
    deps = [("Отдел по работе с клиентами", "+7 (931) 396-03-46", "kadastr.vsem@gmail.com"),
            ("Общий отдел", "+7 (812) 456-70-86", "info@geo-sz.ru"),
            ("Приёмная", "+7 (812) 456-71-96", "office@geo-sz.ru"),
            ("Отдел кадров", "+7 (812) 000-00-00", "hr@geo-sz.ru")]
    dc = "".join(f'<div class="card stack-16" style="min-height:200px;display:flex;flex-direction:column"><p class="s">{n}</p><div style="margin-top:auto" class="stack-8"><p class="h4">{p}</p><p class="t" style="color:var(--ink)">{e}</p></div></div>' for n, p, e in deps)
    req = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in [("Полное наименование", "Общество с ограниченной ответственностью «Геосервис»"), ("ИНН / КПП", "0000000000 / 000000000"), ("ОГРН", "0000000000000"), ("Юридический адрес", "197110, Санкт-Петербург, Малый пр. П.С., д. 5, лит. Б, офис 301"), ("Расчётный счёт", "00000000000000000000"), ("Банк", "ПАО «Банк», БИК 000000000")])
    body = C(crumbs("Главная", "Контакты") + ptitle("Контакты", "Санкт-Петербург, Малый проспект П.С., 5, лит. Б, офис 301 · БЦ «Петровский двор», м. Спортивная", '<p class="s">Пн–Пт, 9:00–18:00</p>')) + \
        f'''<section class="tight">{C(f'<div class="g4">{dc}</div>')}</section>
<section>{C(f"""<div class="map" style="height:520px">{ph("Яндекс Карта · точка офиса", "position:absolute;inset:0;border-radius:0;background:#E2E2E0")}<span class="pin big" style="left:50%;top:45%"></span>
  <div class="pin-tip" style="left:40px;top:40px;width:360px"><p class="h4">Офис «Геосервис»</p><p class="s mt-16">Малый пр. П.С., 5, лит. Б, офис 301<br>БЦ «Петровский двор», м. Спортивная · 7 мин пешком</p><div class="row mt-24">{btn("Маршрут", "dark", sm=True, arrow=NE)}{btn("Такси", "grey", sm=True, arrow=NE)}</div></div></div>""")}</section>
<section>{C(sh("Реквизиты", "Реквизиты компании", "", btn("Скачать карточку", "outline", arrow="↓")) + f'<div><table class="tbl">{req}</table></div>')}</section>''' + \
        request_form("Отправьте задачу —", "ответим в течение рабочего дня", lbl="Обращение")
    return page("contacts", "Контакты", body)


# ---------------- Шаблон услуги ----------------
def calculator():
    return f'''<section>{C(f"""<div class="flags-row">{flag("Опционально: только для подходящих услуг")}{flag("Параметры и формулы согласовать")}</div>
  {sh("Калькулятор", "Предварительная стоимость", "за 1 минуту")}
  <div style="display:grid;grid-template-columns:1fr 400px;gap:20px">
    <div class="card" style="padding:16px 40px">
      <div class="calc-step done"><span class="sn">✓</span><div class="stack-16"><p class="h4">Тип объекта</p><div class="row" style="flex-wrap:wrap;gap:8px"><span class="opt on">Линейный объект</span><span class="opt">Площадной объект</span><span class="opt">Здание / сооружение</span></div></div></div>
      <div class="calc-step done"><span class="sn">✓</span><div class="stack-16"><p class="h4">Регион</p><div class="input sel filled" style="width:360px">Республика Карелия</div></div></div>
      <div class="calc-step done"><span class="sn">3</span><div><div class="between"><p class="h4">Протяжённость</p><span class="h4">12 км</span></div><div class="slider"><i></i><b></b></div><div class="between xs"><span>1 км</span><span>100+ км</span></div></div></div>
      <div class="calc-step" style="border:0"><span class="sn">4</span><div class="stack-16"><p class="h4">Состав работ</p><div class="row" style="flex-wrap:wrap;gap:8px"><span class="opt on">Геодезия</span><span class="opt on">Геология</span><span class="opt">Экология</span><span class="opt">Гидрометеорология</span></div></div></div>
    </div>
    <div class="card dark" style="display:flex;flex-direction:column;gap:20px"><p class="xs">Предварительная стоимость</p><p class="num" style="font-size:36px">1,8–2,4 млн ₽</p><p class="s">Срок: 6–8 недель</p>
      <p class="xs" style="margin-top:auto">Расчёт ориентировочный. Финальную стоимость определит специалист после изучения ТЗ.</p>
      {btn("Прикрепить ТЗ и отправить", "light", href="form.html")}</div>
  </div>""")}</section>'''


def service():
    n, sub, d, term = SERVICES[2]
    tasks = [("Новое строительство", "Изыскания для проектной документации и экспертизы"), ("Реконструкция", "Актуализация данных о существующем объекте"),
             ("Линейные объекты", "Дороги, ЛЭП, трубопроводы, сети"), ("Площадные объекты", "Промышленные площадки, комплексы, кварталы")]
    tc = "".join(f'<div class="cell"><span class="br">{i + 1:02d}</span><div class="stack-12"><h3 class="h4">{a}</h3><p class="s">{b}</p></div></div>' for i, (a, b) in enumerate(tasks))
    stages = [("Анализ ТЗ", "Изучаем задание и исходные данные, считаем стоимость"), ("Договор и программа", "Согласуем программу изысканий"),
              ("Полевые работы", "Съёмка, бурение, отбор проб, наблюдения"), ("Камеральная обработка", "Обработка данных и лабораторные исследования"),
              ("Отчёт и экспертиза", "Передаём отчёт и сопровождаем экспертизу")]
    st = "".join(f'<div><span class="br">{i + 1:02d}</span><h3 class="h4 mt-16">{a}</h3><p class="s mt-16" style="padding-right:24px">{b}</p></div>' for i, (a, b) in enumerate(stages))
    res = ["Технический отчёт по каждому виду изысканий", "Инженерно-топографический план с подземными коммуникациями", "Каталоги координат и высот в требуемой системе",
           "Цифровая модель местности (DWG)", "Материалы полевых измерений и оценки точности", "Согласование отчёта в органе архитектуры"]
    rc = "".join(f'<div class="between" style="padding:22px 0;border-bottom:1px solid var(--line)"><span class="h4" style="font-size:18px">{r}</span><span class="xs">{f}</span></div>' for r, f in zip(res, ["PDF", "DWG, PDF", "XLSX", "DWG", "PDF", "—"]))
    pc = "".join(project_card(p, 260) for p in [PROJECTS[0], PROJECTS[1], PROJECTS[8]])
    body = C(crumbs("Главная", "Услуги", n)) + f'''<section class="tight">{C(f"""<div class="ptitle ptitle-wide" style="padding-top:24px">
  <div class="stack-24">{label("Услуга 03")}<h1 class="h1">{n}</h1>{chips(sub, "sm")}</div>
  <div class="stack-24"><p class="t" style="color:var(--ink)">Полный комплекс изысканий для проектирования, строительства и реконструкции — с сопровождением государственной экспертизы.</p>
    <div class="row">{btn("Отправить задачу", href="form.html")}{btn("Рассчитать стоимость", "outline", arrow="↓")}</div></div></div>
  <div class="cells c3 mt-56" style="border-top:1px solid var(--line)"><div class="cell" style="min-height:0;padding-bottom:0;border-bottom:0"><p class="h4">{term}</p><p class="xs mt-16">срок</p></div><div class="cell" style="min-height:0;padding-bottom:0;border-bottom:0"><p class="h4">1:500 – 1:25 000</p><p class="xs mt-16">масштаб съёмки</p></div><div class="cell" style="min-height:0;padding-bottom:0;border-bottom:0"><p class="h4">СРО</p><p class="xs mt-16">допуск изыскателей</p></div></div>""")}</section>
<section class="tight"><div class="wide">{ph("Фото: изыскатели на объекте", "height:560px;border-radius:24px")}</div></section>
<section>{C(sh("Задачи и объекты", "Для чего нужна услуга", "и для каких объектов", "", "Обоснование проектирования, оценка природных и техногенных условий площадки, исходные данные для проектной документации и экспертизы.") + f'<div class="cells c4">{tc}</div>')}</section>
<section>{C(sh("Состав и этапы", "Как проходит работа", "", "", "В рамках изысканий выполняем топографическую и кадастровую съёмку, геологические, экологические и гидрометеорологические изыскания, аэрофотосъёмку и вынос границ в натуру.") + f'<div class="steps">{st}</div>')}</section>
{calculator()}
<section>{C(sh("Результат", "Что вы получаете", "") + f'<div style="border-top:1px solid var(--line)">{rc}</div>')}</section>
<section>{C(sh("Условия", "Сроки и порядок работы") + f"""<div class="g3" style="grid-template-columns:repeat(3,1fr)">
  <div class="card stack-16"><span class="br">01</span><h3 class="h4">Сроки</h3><p class="s">От 1 месяца в зависимости от объёма, сезона и состава изысканий.</p></div>
  <div class="card stack-16"><span class="br">02</span><h3 class="h4">Для расчёта нужно</h3><p class="s">Техническое задание, ситуационный план или координаты, вид и стадия проектирования.</p></div>
  <div class="card stack-16"><span class="br">03</span><h3 class="h4">Оплата</h3><p class="s">Поэтапно по договору. Работаем по 44-ФЗ и 223-ФЗ.</p></div></div>""")}</section>
<section>{C(sh("Проекты", "Проекты по услуге", "", f'<a class="link" href="projects.html">Все проекты {AR}</a>') + f'<div class="g3">{pc}</div>')}</section>
{request_form()}
<section>{C(f"""<div class="hidden-block"><div class="flags-row">{flag("FAQ скрыт при запуске")}</div>{sh("FAQ", "Частые вопросы")}<div class="acc">{''.join(f'<div class="acc-i"><h3 class="h4">{q}</h3><span class="pm">+</span></div>' for q in ["Нужна ли экспертиза результатов изысканий?", "Можно ли начать работы зимой?"])}</div></div>""")}</section>'''
    return page("service", n, body)


# ---------------- Шаблон отрасли ----------------
def industry():
    n, d = INDUSTRIES[0]
    tasks = ["Установление границ полос отвода", "Изыскания под реконструкцию и новое строительство", "ППТ и ПМТ для размещения дороги",
             "Изъятие земельных участков и оценка возмещения", "Рекультивация нарушенных земель", "Постановка на кадастровый учёт"]
    tc = "".join(f'<div class="cell"><span class="br">{i + 1:02d}</span><h3 class="h4">{t}</h3></div>' for i, t in enumerate(tasks))
    sv = "".join(f'''<a class="card" href="service.html" style="display:flex;flex-direction:column;gap:16px;min-height:280px"><span class="br">{SERVICES.index(s) + 1:02d}</span><h3 class="h4">{s[0]}</h3>{dots(s[1])}<div class="between" style="margin-top:auto"><span class="xs">Срок {s[3]}</span><span class="round-ar">{AR}</span></div></a>'''
                 for s in [SERVICES[2], SERVICES[0], SERVICES[1], SERVICES[8]])
    pc = "".join(project_card(p, 260) for p in [PROJECTS[0], PROJECTS[2], PROJECTS[5]])
    how = [("Отправляете задачу", "Телефон, ИНН и ТЗ — через форму или на почту"), ("Считаем стоимость", "Предварительный расчёт в течение 1–2 рабочих дней"),
           ("Работаем на месте", "Выездные бригады и взаимодействие с администрациями — без вашей команды"), ("Передаём результат", "Документы в электронном виде и на бумаге, сопровождаем экспертизу")]
    hw = "".join(f'<div class="card" style="display:grid;grid-template-columns:160px 1fr;gap:24px;align-items:center">{ph("Фото", "height:140px")}<div class="stack-12"><span class="br">{i + 1:02d}</span><h3 class="h4">{a}</h3><p class="s">{b}</p></div></div>' for i, (a, b) in enumerate(how))
    body = C(crumbs("Главная", "Отраслевой опыт", n)) + f'''<section class="tight"><div class="wide"><div class="hero" style="height:640px">
  {ph("Фото: автомобильная дорога, аэросъёмка")}
  <div class="hero-in" style="top:80px;bottom:auto;grid-template-columns:1fr"><div class="stack-24">{label("Отраслевой опыт", True)}<h1 class="h1" style="max-width:820px">{n}</h1></div></div>
  <div class="hero-in" style="grid-template-columns:1fr auto"><p class="lead" style="max-width:600px;color:rgba(255,255,255,.72)">Изыскания, документация по планировке и оформление земли для реконструкции и строительства дорог регионального и федерального значения.</p>
    <div class="row">{btn("Отправить задачу", "light", href="form.html")}</div></div></div></div></section>
<section>{C(sh("Задачи заказчиков", "С чем к нам обращаются", "дорожники", flag("Содержание предоставляет / подтверждает заказчик")) + f'<div class="cells c3">{tc}</div>')}</section>
<section>{C(sh("Услуги", "Подходящие услуги") + f'<div class="g4">{sv}</div>')}</section>
<section>{C(sh("Проекты", "Проекты отрасли", "", f'<a class="link" href="projects.html">Все проекты отрасли {AR}</a>') + f'<div class="g3">{pc}</div>')}</section>
<section>{C(f"""<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px"><div class="stack-24" style="position:sticky;top:0;align-self:start">{label("Порядок взаимодействия")}<h2 class="h2">Работаем в регионе — <span class="mute">вам не нужно выезжать</span></h2><p class="t" style="max-width:440px">Знаем местные администрации Северо-Запада и порядок согласований. Все этапы — дистанционно, с отчётами по ходу работ.</p></div>
  <div class="stack-12">{hw}</div></div>""")}</section>
''' + request_form()
    return page("industry", n, body)


# ---------------- Шаблон проекта ----------------
PROJECT_ABOUT = dict(
    lead="Остров Сюскюянсаари — гранитный рельеф, густой хвойный лес, болота и водоохранные зоны Ладоги на территории национального парка «Ладожские шхеры». Работы стартовали ранней весной, а границы трассы менялись по ходу проекта.",
    hard=[("Лес и рельеф глушили спутники", "Холмы и густой хвойный лес мешали сигналу ГНСС. Выручили базовая станция сети «Геоспайдер» в Сортавале и мобильный лазерный сканер, а пункты разбивочной основы в граните закрепляли промышленным буром."),
          ("Скалы, болота и нацпарк", "На скальных выходах понадобилась габаритная буровая техника, на болотах — зондировочное бурение. Место каждой скважины согласовывали с национальным парком «Ладожские шхеры»."),
          ("Ладога и четыре водотока", "Водосборы связаны с уровнем Ладожского озера. Изучили четыре водных объекта, включая реку Сюськюян-йоки, в зоне 200 м от границ изысканий."),
          ("Археология и новые границы", "На участке нашли археологическую стоянку «Сюскюя I» — территорию скорректировали. Под новые границы трассы осенью за 45 дней выполнили дополнительные изыскания.")],
    done=["Геодезия: разбивочная основа с грунтовыми реперами, топооснова 1:500, согласованные инженерные коммуникации.",
          "Геология: колонковое и зондировочное бурение, геологическая характеристика участка для проектных решений.",
          "Гидрометеорология: паводковые расходы, ветровые и ледовые нагрузки, данные о водоохранных зонах и рекомендации проектировщикам.",
          "Экология: 86 проб почвогрунта, 10 проб воды и донных отложений, радиологическое обследование всей площади, 12 измерений шума, вибрации, инфразвука и ЭМИ."],
)

PROJECT_STAGES = [
    ("Инженерно-геодезические изыскания", "Разбивочная основа, съёмка ГНСС и мобильным лазерным сканером, топооснова 1:500.",
     ["Заложили разбивочную основу с грунтовыми реперами, сняли местность ГНСС-приёмниками и мобильным лазерным сканером. Результат — топооснова 1:500, планово-высотная сеть и согласованные коммуникации.",
      "Сложность: холмы и густой хвойный лес мешали спутниковому сигналу — выручила базовая станция «Геоспайдер» в Сортавале. В граните пункты закрепляли промышленным буром."]),
    ("Инженерно-геологические изыскания", "Колонковое бурение, на болотах — зондировочное.",
     ["Выполнили колонковое бурение, на заболоченных участках — зондировочное. Результат — геологическая характеристика участка для проектных решений.",
      "Сложность: скальные выходы потребовали габаритной техники, а места скважин согласовывали с национальным парком «Ладожские шхеры»."]),
    ("Инженерно-гидрометеорологические изыскания", "Климат, паводковые расходы, ветровые и ледовые нагрузки.",
     ["Изучили архивные данные и климат, рассчитали паводковые расходы, ветровые и ледовые нагрузки по четырём водным объектам, включая реку Сюськюян-йоки, в зоне 200 м от границ изысканий.",
      "Сложность: водосборы связаны с уровнем Ладоги. Результат — данные о водоохранных зонах и рекомендации проектировщикам."]),
    ("Инженерно-экологические изыскания", "Пробы грунта и воды, радиология, физические факторы.",
     ["Отобрали 86 проб почвогрунта и 10 проб воды и донных отложений, провели радиологическое обследование всей площади и 12 измерений шума, вибрации, инфразвука и ЭМИ.",
      "Сложность: водоохранная зона, мелиорированные земли и найденная археологическая стоянка «Сюскюя I», из-за которой скорректировали территорию."]),
    ("Дополнительные изыскания и экспертиза", "Изыскания под новые границы трассы, сопровождение экспертизы.",
     ["Границы трассы изменились по ходу проекта — осенью 2026 года за 45 дней выполнили дополнительные изыскания.",
      "В декабре 2026 года — сопровождение материалов в экспертизе."]),
]

PROJECT_TERMS = [("Весна 2026 · 60 дней", "Полевые работы, лаборатория, отчёты"),
                 ("Осень 2026 · 45 дней", "Дополнительные изыскания под новые границы"),
                 ("Декабрь 2026", "Сопровождение экспертизы")]


def variant_switch(cur):
    items = [("project", "А", "Блок «О проекте»"), ("project-b", "Б", "Раскрывающиеся этапы")]
    return '<div class="vswitch"><span class="xs">Вариант страницы</span>' + "".join(
        f'<a href="{k}.html" class="{"on" if k == cur else ""}"><b>{l}</b>{t}</a>' for k, l, t in items) + '</div>'


def project_stages_a():
    st = "".join(f'<div class="rowi" style="grid-template-columns:300px 1fr 1fr"><span class="br">Этап {i + 1:02d}</span><h3 class="h4">{a}</h3><p class="s">{b}</p></div>'
                 for i, (a, b, _) in enumerate(PROJECT_STAGES))
    hard = "".join(f'<div class="card stack-12"><span class="br">{i + 1:02d}</span><h3 class="h4">{a}</h3><p class="s">{b}</p></div>'
                   for i, (a, b) in enumerate(PROJECT_ABOUT["hard"]))
    done = "".join(f"<li>{x}</li>" for x in PROJECT_ABOUT["done"])
    inner = (sh("О проекте", "Сложности объекта", "и как мы их решили")
             + f'<p class="lead" style="max-width:860px">{PROJECT_ABOUT["lead"]}</p>'
             + f'<div class="g2 mt-56">{hard}</div>'
             + f'<div class="about-done mt-56"><h3 class="h3">Что сделали</h3><ul>{done}</ul></div>')
    return f'<section>{C(inner)}</section>', f'<div class="rows">{st}</div>'


def project_stages_b():
    out = ""
    for i, (a, b, more) in enumerate(PROJECT_STAGES):
        body = "".join(f'<p class="t">{x}</p>' for x in more)
        op = " open" if i == 0 else ""
        out += (f'<details class="stage"{op}><summary><span class="br">Этап {i + 1:02d}</span><span class="h4">{a}</span>'
                f'<span class="s">{b}</span><span class="pm"></span></summary><div class="stage-body">{body}</div></details>')
    return "", f'<div class="stages">{out}</div><p class="xs mt-16">Нажмите на этап, чтобы раскрыть описание</p>'


def project(variant="a"):
    p = PROJECTS[0]
    key = "project" if variant == "a" else "project-b"
    about, stages_html = project_stages_a() if variant == "a" else project_stages_b()
    gal = f'''<div style="display:grid;grid-template-columns:2fr 1fr 1fr;grid-template-rows:280px 280px;gap:20px">
  {ph("Фото 1", "grid-row:span 2")}{ph("Фото 2")}{ph("Фото 3")}{ph("Фото 4", "grid-column:span 2")}</div>'''
    sim = "".join(project_card(x, 260) for x in [PROJECTS[2], PROJECTS[5], PROJECTS[1]])
    body = C(f'<div class="between crumbs-row">{crumbs("Главная", "Проекты", "Дорога к Германовскому скиту")}{variant_switch(key)}</div>') + f'''<section class="tight">{C(f"""<div class="stack-32">
  <div class="chips"><span class="chip">{p["reg"]}</span><span class="chip">{p["ind"]}</span><span class="chip">{p["y"]}</span></div>
  <h1 class="h1" style="max-width:1000px">Реконструкция автомобильной дороги «Подъезд к Германовскому скиту»</h1>
  <div class="cells c4"><div class="cell" style="min-height:0"><p class="xs">Регион</p><p class="h4 mt-16">Республика Карелия, Питкярантский район, о. Сюскюянсаари</p></div><div class="cell" style="min-height:0"><p class="xs">Отрасль</p><p class="h4 mt-16">Автомобильные дороги</p></div><div class="cell" style="min-height:0"><p class="xs">Услуги</p><p class="h4 mt-16">ИГДИ, ИГИ, ИГМИ, ИЭИ</p></div><div class="cell" style="min-height:0"><p class="xs">Заказчик</p><p class="h4 mt-16">Проектный институт</p></div></div></div>""")}</section>
<section class="tight"><div class="wide">{ph("Главное фото проекта · остров Сюскюянсаари", "height:680px;border-radius:24px")}</div></section>
<section>{C(sh("Задача", "Что требовалось заказчику") + '<div style="display:grid;grid-template-columns:1fr 1fr;gap:40px"><p class="lead">Выполнить полный комплекс инженерных изысканий для реконструкции участков автомобильной дороги с повышением эксплуатационных показателей до II технической категории.</p><p class="t">Германовский скит — один из скитов Валаамского монастыря. Он расположен на острове Сюскюянсаари, который ещё называют островом Святого Германа, в Питкярантском районе Республики Карелия.</p></div>')}</section>
{about}
<section>{C(sh("Ход работ", "Этапы и принятые решения") + stages_html + f'<div class="cells c3 mt-56" style="border-top:1px solid var(--line)">{"".join(f'<div class="cell" style="min-height:0;padding-bottom:0;border-bottom:0"><p class="h4">{a}</p><p class="xs mt-16">{b}</p></div>' for a, b in PROJECT_TERMS)}</div>')}</section>
<section>{C(f"""<div class="dark band" style="padding:80px">{label("Результат", True)}<h2 class="h2 mt-24" style="max-width:820px">Проектный цикл — за один год <span class="mute">при старте ранней весной и смене трассы по ходу работ</span></h2>
  <div class="stats mt-56" style="border-color:rgba(255,255,255,.18)"><div><div class="num">6,5 км</div><p class="s mt-16">протяжённость трассы</p></div><div style="border-color:rgba(255,255,255,.18)"><div class="num">27,5 га</div><p class="s mt-16">площадь изысканий</p></div><div style="border-color:rgba(255,255,255,.18)"><div class="num">86</div><p class="s mt-16">проб почвогрунта</p></div><div style="border-color:rgba(255,255,255,.18)"><div class="num">4</div><p class="s mt-16">вида изысканий</p></div></div></div>""")}</section>
<section>{C(sh("Фотографии", "Галерея", "", '<div class="row"><span class="round-ar">←</span><span class="round-ar dark">→</span></div>') + gal)}</section>
<section>{C(sh("Связанные услуги", "Какие услуги оказаны") + f'<div class="rows">' + ''.join(f'<a class="rowi" href="service.html" style="grid-template-columns:300px 1fr 360px 44px"><span class="br">{SERVICES.index(s) + 1:02d}</span><h3 class="h4">{s[0]}</h3>{dots(s[1])}<span class="round-ar">{AR}</span></a>' for s in [SERVICES[2], SERVICES[5]]) + '</div>')}</section>
<section>{C(sh("Похожие проекты", "Другие кейсы отрасли", "", f'<a class="link" href="projects.html">Каталог проектов {AR}</a>') + f'<div class="g3">{sim}</div>')}</section>
''' + request_form("Обсудим похожую задачу?", "Рассчитаем стоимость для вашего объекта", lbl="Обсудить проект")
    return page(key, "Страница проекта · вариант " + ("А" if variant == "a" else "Б"), body)


def project_b():
    return project("b")


# ---------------- Общая форма ----------------
def form_state(title, phone, inn, file_html, extra="", btn_html=None, cap=""):
    b = btn_html or btn("Отправить заявку")
    return f'''<div><div class="state-cap">{cap}</div><div class="card" style="padding:40px" >
  <div class="stack-16"><h3 class="h3">{title}</h3>
  <div class="g2">{phone}{inn}</div>
  <div class="field"><label>Техническое задание — необязательно</label>{file_html}</div>
  <div class="check"><i class="on">✓</i><span>Согласен на обработку персональных данных в соответствии с <u>политикой</u></span></div>
  {extra}<div>{b}</div></div></div></div>'''


def fld(lbl, val, cls="", err=""):
    e = f'<span class="err-text">{err}</span>' if err else ""
    return f'<div class="field"><label><b>{lbl}</b> *</label><div class="input {cls}">{val}</div>{e}</div>'


def form():
    empty_drop = '<div class="drop"><span class="ico"></span><div>Перетащите файл или выберите на компьютере<br><span class="xs">PDF, DOC, DWG, ZIP · до 50 МБ</span></div></div>'
    file_ok = '<div class="drop" style="border-style:solid;background:#fff"><span class="ico"></span><div style="flex:1"><span style="color:var(--ink)">ТЗ_изыскания_Карелия.pdf</span><br><span class="xs">4,2 МБ</span></div><span class="round-ar">✕</span></div>'
    file_load = '<div class="drop" style="border-style:solid;background:#fff"><span class="ico"></span><div style="flex:1" class="stack-8"><span style="color:var(--ink)">Проект_ППТ.zip</span><div class="progress"><i></i></div><span class="xs">Загрузка · 62%</span></div><span class="round-ar">✕</span></div>'
    file_err = '<div class="drop" style="border-color:var(--ink);border-width:2px"><span class="ico"></span><div style="flex:1"><span style="color:var(--ink)">Съёмка_облако_точек.las</span><br><span class="err-text">Файл больше 50 МБ — отправьте ссылкой на облако</span></div><span class="round-ar">↻</span></div>'
    states = [
        form_state("Отправить задачу", fld("Телефон", "+7 (___) ___-__-__"), fld("ИНН организации", "10 или 12 цифр"), empty_drop, cap="01 · Пустая"),
        form_state("Отправить задачу", fld("Телефон", "+7 (921) 555-12-34", "filled"), fld("ИНН организации", "7801234567", "filled"), file_ok, cap="02 · Заполненная"),
        form_state("Отправить задачу", fld("Телефон", "+7 (921) 55", "filled err", "Введите номер полностью"), fld("ИНН организации", "", "err", "Обязательное поле"), empty_drop, cap="03 · Ошибки полей"),
        form_state("Отправить задачу", fld("Телефон", "+7 (921) 555-12-34", "filled"), fld("ИНН организации", "7801234567", "filled"), file_load, cap="04 · Загрузка файла"),
        form_state("Отправить задачу", fld("Телефон", "+7 (921) 555-12-34", "filled"), fld("ИНН организации", "7801234567", "filled"), file_err, cap="05 · Ошибка файла"),
        form_state("Отправить задачу", fld("Телефон", "+7 (921) 555-12-34", "filled"), fld("ИНН организации", "7801234567", "filled"), file_ok,
                   btn_html='<a class="btn btn-dark" style="opacity:.6">Отправляем…<span class="ar">◌</span></a>', cap="06 · Отправка"),
    ]
    success = f'''<div><div class="state-cap">07 · Успешная отправка</div><div class="card" style="padding:40px;min-height:560px;display:flex;flex-direction:column;justify-content:space-between">
  <span class="round-ar dark" style="width:64px;height:64px;font-size:26px">✓</span>
  <div class="stack-16"><h3 class="h3">Заявка отправлена</h3><p class="t">Специалист свяжется с вами в течение рабочего дня. Номер обращения — № 2026-0418.</p></div>
  <div class="row">{btn("Вернуться на сайт", "outline")}{btn("Смотреть проекты", "grey", href="projects.html")}</div></div></div>'''
    modal = f'''<section>{C(f"""<div class="state-cap">Размещение: модальное окно по кнопке «Отправить задачу»</div>
  <div class="overlay"><div class="modal" style="width:720px"><span class="close">✕</span><div class="stack-16"><p class="xs">Ответим в течение рабочего дня</p><h3 class="h3">Отправить задачу</h3>
  <div class="g2">{fld("Телефон", "+7 (___) ___-__-__")}{fld("ИНН организации", "10 или 12 цифр")}</div>
  <div class="field"><label>Техническое задание — необязательно</label>{empty_drop}</div>
  <div class="check"><i class="on">✓</i><span>Согласен на обработку персональных данных</span></div>{btn("Отправить заявку")}</div></div></div>""")}</section>'''
    body = C(crumbs("Компоненты", "Общая форма заявки") + ptitle("Общая форма заявки", "Общий компонент, не отдельная страница. Кнопки на страницах открывают форму в модальном окне или ведут к блоку заявки.",
                                                          flag("Размещение определить в прототипе"))) + \
        f'<section class="tight">{C(f"""<div class="g2" style="row-gap:48px">{"".join(states)}{success}</div>""")}</section>' + modal + \
        f'<section>{C(f"""<div class="state-cap">Размещение: блок на странице (тёмный)</div>""")}</section>' + request_form()
    return page("form", "Общая форма заявки", body)


# ---------------- Общие элементы ----------------
def shared():
    mega = f'''<div class="card" style="padding:40px;display:grid;grid-template-columns:repeat(3,1fr) 300px;gap:32px;box-shadow:0 20px 60px rgba(0,0,0,.08)">
  {''.join(f'<div class="stack-16">' + ''.join(f'<a class="stack-8" style="display:block" href="service.html"><span class="br">{i + 1:02d}</span><p class="h4" style="font-size:16px;margin-top:6px">{SERVICES[i][0]}</p></a>' for i in rng) + '</div>' for rng in [range(0, 3), range(3, 6), range(6, 9)])}
  <div class="card grey stack-16" style="display:flex;flex-direction:column"><p class="h4">Не знаете, какая услуга нужна?</p><p class="s">Опишите задачу — подберём состав работ.</p><div style="margin-top:auto">{btn("Отправить задачу", sm=True, href="form.html")}</div></div></div>'''
    policy = f'''<div class="card" style="padding:64px"><div style="display:grid;grid-template-columns:300px 1fr;gap:0">
  <div class="stack-12 s"><p class="xs">Содержание</p><p style="color:var(--ink)">1. Общие положения</p><p>2. Цели обработки</p><p>3. Состав данных</p><p>4. Права субъекта</p><p>5. Контакты</p></div>
  <div class="stack-24" style="max-width:720px"><h1 class="h2">Политика обработки персональных данных</h1><p class="xs">Редакция от 01.12.2026</p>
  <h3 class="h4">1. Общие положения</h3><p class="t">Настоящая политика определяет порядок обработки и защиты персональных данных пользователей сайта ООО «Геосервис». Текст предоставляет заказчик.</p>
  <h3 class="h4">2. Цели обработки</h3><p class="t">Обработка заявок, связь с заказчиком, рассмотрение откликов на вакансии.</p></div></div></div>'''
    body = C(crumbs("Компоненты", "Общие элементы") + ptitle("Общие элементы сайта", "Повторяются на всех страницах. Распределение разделов между меню и футером — согласовать.")) + \
        f'''<section class="tight">{C(f"""<div class="state-cap">Шапка · по умолчанию</div><div class="card" style="padding:0 40px">{header()}</div>
  <div class="state-cap mt-56">Шапка · на тёмном первом экране</div><div style="background:#343434;border-radius:16px;padding:0 40px">{header("", True)}</div>
  <div class="state-cap mt-56">Шапка · открыто меню «Услуги»</div><div class="card" style="padding:0 40px">{header("services")}</div><div class="mt-16">{mega}</div>
  <div class="flags-row mt-24">{flag("Что в меню, что в футере: Отзывы, Лицензии, Вакансии — согласовать")}</div>""")}</section>
<section>{C('<div class="state-cap">Служебная страница · Политика обработки персональных данных</div>' + policy)}</section>
<section>{C('<div class="state-cap">Футер</div><p class="s">Футер — ниже, общий для всех страниц.</p>')}</section>'''
    return page("shared", "Общие элементы", body)


# ---------------- Услуга: освобождение территории (по макету pptx) ----------------
OSV_STEPS = [("Анализ территории и правовых оснований", "Изучаем документацию по планировке, сведения ЕГРН и основания для изъятия или сервитута."),
             ("Выявление правообладателей", "Устанавливаем собственников, арендаторов и иных правообладателей всех затрагиваемых участков и объектов."),
             ("Подготовка и получение решений об изъятии, установлении публичного сервитута", "Готовим ходатайства и пакеты документов, сопровождаем их в уполномоченном органе."),
             ("Публикация решения и уведомления", "Организуем публикацию решения и направляем уведомления правообладателям."),
             ("Кадастровое обеспечение", "Межевые и технические планы, раздел и образование участков, постановка на учёт."),
             ("Оценка возмещения и экспертиза СРО*", "Определяем размер возмещения и убытков, при необходимости проводим экспертизу отчёта в СРО."),
             ("Проекты соглашений и направление", "Готовим проекты соглашений об изъятии и направляем их правообладателям."),
             ("Переговоры, подписание и регистрация прав", "Ведём переговоры с собственниками, подписываем соглашения и регистрируем права.")]


def service_osv():
    n, sub, d, term = SERVICES[1]
    n = "Освобождение территории строительства, оформление прав на занимаемые земельные участки"
    steps = "".join(f'<div class="card stack-16" style="min-height:220px"><span class="br">{i + 1:02d}</span><h3 class="h4">{a}</h3><p class="xs">{b}</p></div>' for i, (a, b) in enumerate(OSV_STEPS))
    pc = "".join(project_card(p, 260) for p in PROJECTS[-3:])
    body = C(crumbs("Главная", "Услуги", "Освобождение территории строительства")) + f'''<section class="tight">{C(f"""<div class="ptitle ptitle-wide" style="padding-top:24px">
  <div class="stack-24">{label("Услуга 02")}<h1 class="h1">{n}</h1>{chips(sub, "sm")}</div>
  <div class="stack-24"><p class="t" style="color:var(--ink)">Комплексное сопровождение процедур изъятия земельных участков для государственных и муниципальных нужд.</p>
    <div class="row">{btn("Отправить задачу", href="form.html")}</div></div></div>
  <div class="cells c3 mt-56" style="border-top:1px solid var(--line)"><div class="cell" style="min-height:0;padding-bottom:0;border-bottom:0"><p class="h4">{term}</p><p class="xs mt-16">срок</p></div><div class="cell" style="min-height:0;padding-bottom:0;border-bottom:0"><p class="h4">Изъятие · сервитут</p><p class="xs mt-16">основание</p></div><div class="cell" style="min-height:0;padding-bottom:0;border-bottom:0"><p class="h4">44-ФЗ, 223-ФЗ</p><p class="xs mt-16">работаем по контрактам</p></div></div>""")}</section>
<section>{C(sh("Состав и этапы", "8 шагов", "от анализа территории до регистрации прав") + f'<div class="g4">{steps}</div>' +
  f'''<div class="dark band mt-40" style="padding:48px 56px;display:grid;grid-template-columns:280px 1fr;gap:40px;align-items:start">{label("Результат для заказчика", True)}<p class="h3">Распорядительные акты органов власти, соглашения с собственниками земельных участков, отчёты об оценке, зарегистрированные права</p></div>
  <p class="xs mt-24">* Экспертиза отчёта СРО — при необходимости. Решение об изъятии принимает уполномоченный орган. Процедуры зависят от основания изъятия.</p>''')}</section>
<section>{C(sh("Проекты", "Проекты по услуге", "", f'<a class="link" href="projects.html">Все проекты {AR}</a>') + f'<div class="g3">{pc}</div>')}</section>
{request_form()}'''
    return page("service-osv", "Освобождение территории строительства", body)


# ---------------- Оснащение (заготовка) ----------------
def equipment():
    eq = [("Спутниковое оборудование", "ГНСС-приёмники для создания опорных сетей и топографической съёмки."),
          ("Лазерное сканирование", "Мобильные и наземные лазерные сканеры для протяжённых и закрытых для полётов территорий."),
          ("Беспилотники", "БПЛА для аэрофотосъёмки, ортофотопланов и цифровых моделей рельефа."),
          ("Геодезические приборы", "Электронные тахеометры и нивелиры для съёмки и выноса границ в натуру."),
          ("Буровая техника", "Установки для колонкового и зондировочного бурения, в том числе на скальных грунтах."),
          ("Программное обеспечение", "Камеральная обработка, ГИС и подготовка документов для ЕГРН.")]
    cards = "".join(f'<div class="card" style="padding:0;overflow:hidden;display:flex;flex-direction:column">{ph("Фото оборудования", "height:240px;border-radius:0")}<div style="padding:28px" class="stack-12"><span class="br">{i + 1:02d}</span><h3 class="h4">{a}</h3><p class="s">{b}</p></div></div>' for i, (a, b) in enumerate(eq))
    body = C(crumbs("Главная", "Оснащение") + ptitle("Оснащение", "Собственный парк оборудования и программного обеспечения для полевых и камеральных работ.")) + \
        f'''<section class="tight">{C(f'<div class="g3">{cards}</div>')}</section>''' + request_form()
    return page("equipment", "Оснащение", body)


# ---------------- Новости (заготовка) ----------------
def news():
    items = [("Проекты", "Заголовок новости о завершённом проекте в одну-две строки"), ("Компания", "Заголовок новости о компании в одну-две строки"),
             ("Отрасль", "Заголовок отраслевой новости в одну-две строки"), ("Проекты", "Заголовок новости о завершённом проекте в одну-две строки"),
             ("Компания", "Заголовок новости о компании в одну-две строки"), ("Отрасль", "Заголовок отраслевой новости в одну-две строки")]
    cards = "".join(f'<a class="card" href="#" style="padding:0;overflow:hidden;display:flex;flex-direction:column">{ph("Фото новости", "height:220px;border-radius:0")}<div style="padding:28px" class="stack-12"><p class="xs">ДД.ММ.ГГГГ · {t}</p><h3 class="h4">{h}</h3><p class="s">Короткий анонс: два-три предложения о сути новости.</p></div></a>' for t, h in items)
    body = C(crumbs("Главная", "Новости") + ptitle("Новости", "События компании, завершённые проекты и изменения в отрасли.")) + \
        f'''<section class="tight">{C(f'<div class="g3">{cards}</div><div class="mt-56" style="display:flex;justify-content:center">{btn("Показать ещё", "outline", arrow="↓")}</div>')}</section>'''
    return page("news", "Новости", body)


BUILDERS = dict(**{"project-b": project_b, "service-osv": service_osv}, equipment=equipment, news=news, services=services, industries=industries, projects=projects, company=company, reviews=reviews, licenses=licenses,
                vacancies=vacancies, contacts=contacts, service=service, industry=industry, project=project, form=form, shared=shared)
