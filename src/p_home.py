from parts import *

PIN_POS = {"Ленинградская область": (230, 250), "Санкт-Петербург": (205, 268), "Республика Карелия": (260, 165),
           "Мурманская область": (300, 70), "Псковская область": (180, 330), "Костромская область": (330, 330),
           "Красноярский край": (760, 360), "Новосибирская область": (640, 430)}


def geo_map(h=560, tip=True):
    pins = ""
    for name, n in REGIONS:
        x, y = PIN_POS[name]
        big = " big" if n > 5 else ""
        pins += f'<span class="pin{big}" style="left:{x/12:.2f}%;top:{y/5.6:.2f}%"></span>'
        if name == "Ленинградская область":
            pins += f'<span class="chip solid" style="position:absolute;right:{100 - (x - 12)/12:.2f}%;top:calc({y/5.6:.2f}% - 6px);height:26px;font-size:12px">{name} · {n}</span>'
        elif name in ("Красноярский край", "Новосибирская область", "Мурманская область"):
            pins += f'<span class="chip" style="position:absolute;left:calc({x/12:.2f}% + 22px);top:calc({y/5.6:.2f}% - 6px);height:26px;font-size:12px">{name} · {n}</span>'
    t = f'''<div class="pin-tip" style="left:25%;top:23%"><p class="xs">Республика Карелия</p><p class="h4 mt-16">6 проектов</p>
      <p class="s mt-16">Дороги · Энергетика · Изыскания</p><a class="link mt-24" style="margin-top:16px">Проекты региона {AR}</a></div>''' if tip else ""
    return f'''<div class="map">
  <div class="ph" style="position:absolute;inset:0;border-radius:0;background:#E2E2E0;align-items:flex-end;justify-content:flex-start;padding:28px">Векторная карта России · регионы работ подсвечены</div>
  <div style="position:absolute;left:10.00%;top:7.14%;width:51.67%;height:83.93%;;border-radius:40% 60% 50% 50%;background:#D3D3D1"></div>
  <div style="position:absolute;left:43.33%;top:23.21%;width:51.67%;height:67.86%;;border-radius:50% 40% 50% 60%;background:#DADAD8"></div>
  {pins}{t}
  <div class="legend"><div><i></i>Объекты и проекты</div><div><i class="reg"></i>Регионы работ</div><div class="xs" style="margin-top:12px">Клик по точке — проекты региона</div></div>
</div>'''


def home():
    hero = f'''<div class="wide" style="padding-top:20px"><div class="hero">
  {ph("Фото / видео: аэросъёмка линейного объекта, работа изыскателей в поле")}
  {header("", True)}
  <div class="hero-in" style="grid-template-columns:1fr auto">
    <div class="stack-24"><h1 class="h1" style="font-size:60px;max-width:900px">Изыскания и землеустройство для инфраструктурных проектов</h1>
      <p class="lead" style="max-width:560px;color:rgba(255,255,255,.72)">Работаем на месте по всему Северо-Западу — вашей команде не нужно выезжать.</p></div>
    {btn("Отправить задачу", "light", href="form.html")}
  </div></div></div>'''

    TOP = [(2, ["Геодезия, геология, экология, гидрометеорология", "Сопровождение до положительного заключения экспертизы"]),
           (0, ["Линейные и площадные объекты", "Согласование и утверждение в органах власти"]),
           (1, ["Изъятие, аренда, сервитуты", "Регистрация прав на все участки под объектом"]),
           (4, ["Дороги, ЛЭП, трубопроводы", "ЗОУИТ и публичные сервитуты в ЕГРН"]),
           (8, ["Межевые и технические планы", "Внесение границ объектов и зон в ЕГРН"]),
           (5, ["Съёмка с БПЛА и лазерное сканирование", "Ортофотопланы и цифровые модели рельефа"])]
    MARK = '<span style="position:absolute;right:32px;top:32px;width:10px;height:10px;background:var(--ink)"></span>'

    def text_part(idx, facts, pad="48px"):
        n, sub, d, term = SERVICES[idx]
        fx = "".join(f'<p class="s">— {f}</p>' for f in facts + [f"Срок {term}"])
        return f'''<div style="padding:{pad};display:flex;flex-direction:column;position:relative;min-height:440px">{MARK}
    <h3 class="h3" style="max-width:480px;padding-right:40px">{n}</h3>
    <p class="t mt-24" style="max-width:460px;color:var(--ink)">{d}</p>
    <div class="mt-24" style="display:flex;flex-direction:column;gap:6px">{fx}</div>
    <div style="margin-top:auto;padding-top:40px">{btn("Подробнее", "light", arrow="", href="service.html")}</div></div>'''

    def wide(idx, facts, photo_left=False):
        n = SERVICES[idx][0]
        photo = ph("Фото направления: " + n.lower(), "border-radius:0;height:100%")
        parts = [photo, text_part(idx, facts)] if photo_left else [text_part(idx, facts), photo]
        return f'<div style="display:grid;grid-template-columns:1fr 1fr;background:#EAEAE8;border-radius:16px;overflow:hidden">{"".join(parts)}</div>'

    def pair(a, b):
        return '<div class="g2">' + "".join(f'<div style="background:#EAEAE8;border-radius:16px">{text_part(i, f, "40px")}</div>' for i, f in (a, b)) + '</div>'

    cards = wide(*TOP[0]) + pair(TOP[1], TOP[2]) + wide(*TOP[3], photo_left=True) + pair(TOP[4], TOP[5])
    services = f'''<section id="services"><div class="container">
  {sh("Услуги", "Комплекс работ для подготовки и реализации", "инфраструктурных проектов", flag("Состав топ-6 услуг — согласовать"))}
  <div class="stack-20" style="display:flex;flex-direction:column;gap:20px">{cards}</div>
  <div class="mt-40" style="display:flex;justify-content:center">{btn("Все услуги", "dark", href="services.html")}</div>
</div></section>'''

    ICONS = [
        '<path d="M8 28 L14 4 M24 28 L18 4 M16 8v3 M16 15v3 M16 22v3"/>',
        '<path d="M18 3 L8 18 h7 l-2 11 L24 13 h-7 z"/>',
        '<path d="M3 12h10a4 4 0 0 1 4 4v13 M3 18h6a2 2 0 0 1 2 2v9 M3 9v12 M23 29V16a8 8 0 0 0-8-8H3"/>',
        '<path d="M16 4 C16 4 7 14 7 20 a9 9 0 0 0 18 0 C25 14 16 4 16 4z M12 21a4 4 0 0 0 4 4"/>',
        '<path d="M3 28V14l7 5v-5l7 5v-5l7 5V5h5v23z M3 28h26"/>',
        '<path d="M5 28V10l11-6 11 6v18 M5 28h22 M12 28v-8h8v8 M10 14h2 M20 14h2"/>',
    ]
    ind_cards = "".join(f'''<a class="card ind-card" href="industry.html">
  <div class="ind-top"><span class="ind-ico"><svg viewBox="0 0 32 32">{ICONS[i % len(ICONS)]}</svg></span><span class="round-ar">{AR}</span></div>
  <h3 class="h4">{n}</h3><p class="s">{d}</p></a>''' for i, (n, d) in enumerate(INDUSTRIES))
    industries = f'''<section><div class="container">
  {sh("Отраслевые решения", "Знаем требования вашей отрасли", "и порядок согласований", btn("Выбрать отрасль", "outline", href="industries.html"))}
  <div class="flags-row">{flag("Список и количество отраслей — на согласовании с заказчиком")}</div>
  <div class="g3">{ind_cards}</div></div></section>'''

    p = PROJECTS
    pcards = "".join(f'''<a class="hp-proj" href="project.html">{ph("Фото объекта", "height:280px")}
  <p class="xs">{x["reg"]} · {x["ind"]} · {x["y"]}</p><h3 class="h4">{x["t"]}</h3><p class="s">{x["d"]}</p></a>''' for x in (p[0], p[1], p[3]))
    projects = f'''<section><div class="container">
  {sh("Проекты", "Выполненные проекты", "", btn("Все проекты", "outline", href="projects.html"))}
  <div class="g3" style="row-gap:48px">{pcards}</div></div></section>'''

    tiles = "".join(f'<div class="region-tile"><span class="s" style="color:var(--ink)">{n}</span><b>{c}</b></div>' for n, c in REGIONS[:4])
    geo = f'''<section><div class="container">
  {sh("География", "Работаем там, где строится", "ваш объект", flag("Блок обязательный · что открывается при выборе региона — уточнить"), "Офис в Санкт-Петербурге, выездные бригады и собственное оборудование. Знаем местные администрации Северо-Запада и порядок согласований в регионах.")}
  {geo_map()}
  <div class="g4 mt-24">{tiles}</div></div></section>'''

    stats = [("15 лет", "на рынке изысканий и землеустройства"), ("80+", "государственных и муниципальных контрактов"),
             ("51", "проект в портфолио"), ("29", "регионов работ")]
    about = f'''<section><div class="container">
  <div class="sh" style="margin-bottom:56px"><div class="sh-label">{label("О компании")}</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:20px 80px;align-items:start">
    <h2 class="h2">15 лет сопровождаем инфраструктурные проекты</h2>
    <div class="stack-24"><p class="t">«Геосервис» основан в 2011 году в Санкт-Петербурге. Шесть подразделений закрывают весь путь объекта — от изысканий и документации по планировке до оформления прав и постановки на учёт.</p>
      <p class="t">Кадастровые инженеры со стажем 5–30 лет, собственный парк оборудования для наземной и аэросъёмки, юридическое сопровождение на всех этапах.</p>
      <div>{btn("О компании", "outline", href="company.html")}</div></div>
  </div></div>
  <div class="about-stats">{"".join(f'<div><div class="num">{a}</div><p class="s mt-16">{b}</p></div>' for a, b in stats)}</div>
  {ph("Фото: команда на объекте", "height:420px;margin-top:56px")}
  <div class="mt-56 stack-16"><p class="xs">Партнёры и заказчики</p>
    <div class="marquee">{"".join(f'<div class="logo-ph">{x}</div>' for x in PARTNERS[:6])}</div></div>
</div></section>'''

    rv = "".join(f'''<div class="card" style="display:grid;grid-template-columns:150px 1fr;gap:24px">{scan()}
  <div class="stack-12" style="display:flex;flex-direction:column"><span class="xs">{t} · {w}</span><h3 class="h4">{n}</h3><p class="s">{x}</p><a class="link" style="margin-top:auto;align-self:flex-start">Читать полностью</a></div></div>'''
                 for n, t, w, x in REVIEWS[:2])
    reviews = f'''<section><div class="container">
  {sh("Отзывы", "Отзывы и благодарности", "заказчиков", '<div class="row"><span class="round-ar">←</span><span class="round-ar dark">→</span></div>')}
  <div class="g2">{rv}</div>
  <div class="between mt-32"><div class="progress" style="width:300px"><i style="width:33%"></i></div>{btn("Все отзывы", "outline", href="reviews.html")}</div></div></section>'''

    lic = "".join(f'<div class="stack-12">{scan()}<p class="s" style="color:var(--ink)">{n}</p></div>' for n in
                  ["Выписка из реестра СРО изыскателей", "Лицензия на геодезическую и картографическую деятельность", "Свидетельство СРО проектировщиков", "Аттестат кадастрового инженера", "Полис страхования ответственности"])
    licenses = f'''<section><div class="container">
  {sh("Документы", "Лицензии и СРО", "", '<div class="row">' + btn("Запросить для тендера", "dark", href="form.html") + btn("Все документы", "outline", href="licenses.html") + '</div>')}
  <div class="g5">{lic}</div></div></section>'''

    faq_items = "".join(f'<div class="acc-i"><h3 class="h4">{q}</h3><span class="pm">+</span></div>' for q in
                        ["Работаете ли вы в других регионах без выезда нашей команды?", "Какие данные нужны для расчёта стоимости?", "Участвуете ли вы в тендерах по 44-ФЗ и 223-ФЗ?"])
    faq = f'''<section><div class="container hidden-block">
  <div class="flags-row">{flag("Скрыто при запуске · включается после появления реальных вопросов")}</div>
  {sh("FAQ", "Вопросы и ответы")}
  <div class="acc">{faq_items}</div></div></section>'''

    body = hero + f'''<section class="tight"><div class="container">
  <div class="cells c4" style="border-top:0">
    <div class="cell" style="min-height:0;justify-content:flex-start;gap:24px"><span class="ico"></span><div class="stack-8"><h3 class="h4">Член СРО изыскателей</h3><p class="s">Допуск к работам на особо опасных объектах</p></div></div>
    <div class="cell" style="min-height:0;justify-content:flex-start;gap:24px"><span class="ico"></span><div class="stack-8"><h3 class="h4">Лицензия Росреестра</h3><p class="s">Геодезическая и картографическая деятельность</p></div></div>
    <div class="cell" style="min-height:0;justify-content:flex-start;gap:24px"><span class="ico"></span><div class="stack-8"><h3 class="h4">80+ госконтрактов</h3><p class="s">Работаем по 44-ФЗ и 223-ФЗ</p></div></div>
    <div class="cell" style="min-height:0;justify-content:flex-start;gap:24px"><span class="ico"></span><div class="stack-8"><h3 class="h4">Собственное оборудование</h3><p class="s">GNSS, тахеометры, БПЛА, лазерные сканеры</p></div></div>
  </div></div></section>''' + services + industries + projects + geo + about + reviews + licenses + request_form() + faq
    return page("index", "Главная", body, header_html="")
