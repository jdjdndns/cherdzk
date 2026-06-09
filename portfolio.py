import requests
import streamlit as st

BOT_TOKEN = st.secrets["BOT_TOKEN"]
CHAT_ID   = st.secrets["CHAT_ID"]

st.set_page_config(
    page_title="Портфолио | Фриланс-разработчик",
    page_icon="⚙️",
    layout="wide",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp { background-color: #0F1117; }
.block-container { padding-top: 2rem; padding-bottom: 4rem; max-width: 900px; }

.hero { padding: 5rem 0 4rem; text-align: center; }
.hero-eyebrow {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.8rem;
    letter-spacing: 0.15em;
    color: #00D4FF;
    text-transform: uppercase;
    margin-bottom: 1.2rem;
}
.hero-title {
    font-size: clamp(2.2rem, 5vw, 3.6rem);
    font-weight: 700;
    color: #EAEAEA;
    line-height: 1.15;
    margin-bottom: 1.2rem;
}
.hero-title span { color: #00D4FF; }
.hero-sub {
    font-size: 1.05rem;
    color: #8A8F98;
    max-width: 520px;
    margin: 0 auto 2.5rem;
    line-height: 1.7;
}
.badge {
    display: inline-block;
    background: rgba(0, 212, 255, 0.08);
    border: 1px solid rgba(0, 212, 255, 0.25);
    color: #00D4FF;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.75rem;
    padding: 0.3rem 0.9rem;
    border-radius: 2rem;
    margin: 0.2rem;
}
.section-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.18em;
    color: #00D4FF;
    text-transform: uppercase;
    margin-bottom: 0.4rem;
}
.section-title {
    font-size: 1.75rem;
    font-weight: 700;
    color: #EAEAEA;
    margin-bottom: 2rem;
}
.divider { border: none; border-top: 1px solid #1E2028; margin: 3.5rem 0; }
.service-card {
    background: #161820;
    border: 1px solid #1E2028;
    border-radius: 12px;
    padding: 1.6rem;
    height: 100%;
}
.service-card:hover { border-color: rgba(0, 212, 255, 0.3); }
.service-icon { font-size: 1.8rem; margin-bottom: 0.8rem; }
.service-name { font-size: 1rem; font-weight: 600; color: #EAEAEA; margin-bottom: 0.5rem; }
.service-desc { font-size: 0.88rem; color: #8A8F98; line-height: 1.6; }
.portfolio-card {
    background: #161820;
    border: 1px solid #1E2028;
    border-left: 3px solid #00D4FF;
    border-radius: 8px;
    padding: 1.4rem 1.6rem;
    margin-bottom: 1rem;
}
.portfolio-tag {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    color: #00D4FF;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-bottom: 0.4rem;
}
.portfolio-title { font-size: 1rem; font-weight: 600; color: #EAEAEA; margin-bottom: 0.4rem; }
.portfolio-desc { font-size: 0.88rem; color: #8A8F98; line-height: 1.6; }
.form-wrapper {
    background: #161820;
    border: 1px solid #1E2028;
    border-radius: 14px;
    padding: 2rem 2.2rem;
}
.form-title { font-size: 1.2rem; font-weight: 600; color: #EAEAEA; margin-bottom: 1.4rem; }
div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea,
div[data-testid="stSelectbox"] div[data-baseweb="select"] {
    background-color: #0F1117 !important;
    border: 1px solid #2A2D38 !important;
    border-radius: 8px !important;
    color: #EAEAEA !important;
}
div[data-testid="stTextInput"] label,
div[data-testid="stTextArea"] label,
div[data-testid="stSelectbox"] label {
    color: #8A8F98 !important;
    font-size: 0.85rem !important;
}
div[data-testid="stButton"] button {
    background: #00D4FF !important;
    color: #0F1117 !important;
    font-weight: 600 !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 0.55rem 1.8rem !important;
    font-size: 0.95rem !important;
    width: 100%;
}
div[data-testid="stButton"] button:hover { opacity: 0.85 !important; }
</style>
""", unsafe_allow_html=True)


def send_to_telegram(name, service, task_link, contact):
    text = (
        f"📥 *New order request*\n\n"
        f"👤 Name: {name}\n"
        f"🛠 Услуга: {service}\n"
        f"📎 Task link: {task_link or '—'}\n"
        f"💬 Contact: {contact}"
    )
    try:
        r = requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
            data={"chat_id": CHAT_ID, "text": text, "parse_mode": "Markdown"},
            timeout=10,
        )
        return r.status_code == 200
    except requests.RequestException:
        return False


st.markdown("""
<div class="hero">
    <div class="hero-eyebrow">Freelance-разработчик</div>
    <div class="hero-title">
        Автоматизация, боты<br>и <span>чистый код</span>
    </div>
    <div class="hero-sub">
        Помогаю бизнесу экономить время — пишу Telegram-ботов,
        собираю данные и связываю сервисы через API.
    </div>
    <div>
        <span class="badge">Python</span>
        <span class="badge">aiogram 3.x</span>
        <span class="badge">Parsing</span>
        <span class="badge">API integrations</span>
        <span class="badge">Automation</span>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)

st.markdown("""
<div class="section-label">Чем могу помочь</div>
<div class="section-title">Услуги</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3, gap="medium")

with col1:
    st.markdown("""
    <div class="service-card">
        <div class="service-icon">🤖</div>
        <div class="service-name">Telegram-боты</div>
        <div class="service-desc">
            Боты под любую задачу: приём заявок, CRM-интеграции,
            парсинг данных, авторассылки и уведомления.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="service-card">
        <div class="service-icon">📋</div>
        <div class="service-name">Боты для заявок</div>
        <div class="service-desc">
            Бот задаёт клиенту вопросы по шагам, собирает контакт
            и присылает тебе оформленную карточку заявки.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="service-card">
        <div class="service-icon">📊</div>
        <div class="service-name">Данные и отчёты</div>
        <div class="service-desc">
            Парсинг, мониторинг цен и Excel-отчёты,
            которые генерируются автоматически без ручной работы.
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)

st.markdown("""
<div class="section-label">Примеры работ</div>
<div class="section-title">Портфолио</div>
""", unsafe_allow_html=True)

projects = [
    {
        "tag": "Telegram-бот",
        "title": "Бот мониторинга цен",
        "desc": "Бот принимает ссылки на товары, парсит цены и присылает уведомление в Telegram когда цена снизилась. Стек: Python, aiogram 3, aiohttp, BeautifulSoup.",,
    },
    {
        "tag": "Парсинг + Excel",
        "title": "Автоматический отчёт по каталогу",
        "desc": "Скрипт обходит каталог из 1000+ позиций, собирает названия, цены и описания, выгружает отформатированный Excel-файл с красивой шапкой и автоподгоном колонок.",,
    },
    {
        "tag": "Telegram-бот",
        "title": "Бот для приёма заявок",
        "desc": "Бот проводит клиента по шагам, собирает имя, контакт и описание задачи, затем присылает владельцу оформленную карточку заявки. Стек: Python, aiogram 3, FSM.",,
    },
]

for p in projects:
    st.markdown(f"""
    <div class="portfolio-card">
        <div class="portfolio-tag">{p['tag']}</div>
        <div class="portfolio-title">{p['title']}</div>
        <div class="portfolio-desc">{p['desc']}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)

st.markdown("""
<div class="section-label">Есть задача?</div>
<div class="section-title">Оставить заявку</div>
""", unsafe_allow_html=True)

_, form_col, _ = st.columns([1, 3, 1])

with form_col:
    st.markdown('<div class="form-wrapper">', unsafe_allow_html=True)
    st.markdown('<div class="form-title">Расскажите о проекте</div>', unsafe_allow_html=True)

    name      = st.text_input("Ваше имя", placeholder="Алексей")
    service   = st.selectbox("Услуга", [
        "Telegram-бот",
        "Бот для приёма заявок",
        "Парсинг / Отчёты",
        "Другое",
    ])
    task_link = st.text_input("Ссылка на ТЗ или описание", placeholder="https://docs.google.com/...")
    contact   = st.text_input("Ваш Telegram или Email", placeholder="@username or mail@example.com")

    st.markdown("<br>", unsafe_allow_html=True)
    submit = st.button("Отправить заявку →")

    if submit:
        if not name.strip() or not contact.strip():
            st.error("Заполни поля «Имя» и «Контакт».")
        else:
            with st.spinner("Отправляю..."):
                ok = send_to_telegram(name, service, task_link, contact)
            if ok:
                st.success("✅ Заявка отправлена! Свяжусь в течение нескольких часов.")
            else:
                st.error("❌ Не удалось отправить. Напиши мне напрямую.")

    st.markdown('</div>', unsafe_allow_html=True)