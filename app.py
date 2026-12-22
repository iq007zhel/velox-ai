import os, json, datetime, urllib.request, urllib.error, urllib.parse
from flask import Flask, request, jsonify

app = Flask(__name__)

GROQ_KEY = os.environ.get("GROQ_API_KEY", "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")
SUPA_URL = os.environ.get("SUPABASE_URL", "https://lqnasgklizyphsdtgblf.supabase.co")
SUPA_KEY = os.environ.get("SUPABASE_KEY", "sb_publishable_E0Xb6PJ3QaTMloo9Fm9QLQ_lRjM27nG")
API_URL = "https://api.groq.com/openai/v1/chat/completions"

HTML_PAGE = """<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>VELOX AI</title>
<style>
*{box-sizing:border-box;margin:0;padding:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
body{background:#fff;color:#1f1f1f;display:flex;height:100vh;overflow:hidden}
.side{width:270px;background:#f0f4f9;border-right:1px solid #e0e3e7;display:flex;flex-direction:column;padding:14px;transition:0.2s}
.new-btn{background:#dde3ea;border:none;padding:11px 16px;border-radius:20px;font-weight:600;cursor:pointer;margin-bottom:14px;text-align:left;font-size:14px}
.new-btn:hover{background:#d0d7de}
.list{flex:1;overflow-y:auto}
.it{padding:9px 12px;border-radius:14px;cursor:pointer;font-size:14px;margin-bottom:4px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.it:hover{background:#e4e9f0}
.it.on{background:#d3e3fd;font-weight:600;color:#041e49}
.s-btn{background:#fff;border:1px solid #dadce0;padding:9px 12px;border-radius:20px;cursor:pointer;font-weight:600;font-size:13px;display:flex;align-items:center;justify-content:center;gap:8px;margin-top:8px}
.s-btn:hover{background:#f8f9fa}
.main{flex:1;display:flex;flex-direction:column;min-width:0}
.top{height:58px;padding:0 20px;display:flex;align-items:center;gap:10px;border-bottom:1px solid #f0f0f0}
.bg{font-size:12px;padding:3px 10px;border-radius:12px;background:#e8f0fe;color:#0b57d0;font-weight:600}
.bg.pro{background:#fef7e0;color:#b06000;border:1px solid #fbbc04}
.msgs{flex:1;overflow-y:auto;padding:20px;display:flex;flex-direction:column;gap:16px;max-width:800px;width:100%;margin:0 auto}
.m{line-height:1.6;font-size:15px;white-space:pre-wrap;word-wrap:break-word}
.user{background:#f0f4f9;padding:12px 18px;border-radius:20px;align-self:flex-end;max-width:82%}
.ai{background:transparent;padding:4px 0;align-self:flex-start;max-width:100%}
.file-card{display:inline-flex;align-items:center;gap:12px;background:#f8fafd;border:1px solid #d3e3fd;padding:10px 14px;border-radius:14px;margin-top:8px}
.dl-btn{background:#0b57d0;color:#fff;border:none;padding:6px 12px;border-radius:10px;cursor:pointer;font-weight:600;font-size:13px}
.bar{padding:14px 20px;display:flex;flex-direction:column;align-items:center}
.box{max-width:800px;width:100%;background:#f0f4f9;border-radius:26px;padding:8px 14px;display:flex;align-items:center;gap:8px}
input{flex:1;border:none;background:transparent;outline:none;font-size:15px;padding:4px}
button.rnd{background:#0b57d0;color:#fff;border:none;border-radius:50%;width:36px;height:36px;cursor:pointer;display:flex;align-items:center;justify-content:center;font-size:15px}
.foot{font-size:11px;color:#5f6368;margin-top:6px}
.modal{display:none;position:fixed;inset:0;background:rgba(0,0,0,0.45);align-items:center;justify-content:center;z-index:99}
.card{background:#fff;padding:24px;border-radius:24px;width:92%;max-width:420px;box-shadow:0 12px 32px rgba(0,0,0,0.2)}
textarea{width:100%;border:1px solid #dadce0;border-radius:12px;padding:10px;font-size:14px;margin-top:8px;resize:vertical}
.mem-tag{display:inline-flex;align-items:center;gap:6px;background:#f0f4f9;padding:4px 10px;border-radius:12px;font-size:12px;margin:4px 4px 0 0}
.welcome{text-align:center;margin:auto;max-width:520px;padding:20px}
.chips{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-top:16px}
.chip{background:#f0f4f9;border:none;padding:9px 14px;border-radius:16px;font-size:13px;cursor:pointer}
.chip:hover{background:#e1e7ef}
@media(max-width:700px){.side{display:none}}
</style>
</head>
<body>
<div class="side">
  <button class="new-btn" id="newBtn">＋ Новый чат</button>
  <div style="font-size:11px;font-weight:700;color:#5f6368;margin:4px 0 8px 8px">НЕДАВНИЕ ЧАТЫ</div>
  <div class="list" id="ls"></div>
  <button class="s-btn" id="memBtn">🧠 Память и стиль</button>
  <button class="s-btn" id="planBtn">⭐ Тариф: <span id="planTxt">Free</span></button>
  <button class="s-btn" id="gBtn"><span style="color:#4285F4;font-weight:900">G</span> <span id="gTxt">Войти по почте</span></button>
</div>

<div class="main">
  <div class="top">
    <b style="font-size:18px;letter-spacing:-0.3px">VELOX AI</b>
    <span class="bg" id="topPlan">Free</span>
    <span style="margin-left:auto;font-size:12px;color:#5f6368">Создатель: Гойдин Владимир Владимирович</span>
    <button class="s-btn" id="topG" style="margin:0;padding:6px 14px">Войти</button>
  </div>
  <div class="msgs" id="ms"></div>
  <div class="bar">
    <div class="box">
      <input id="in" placeholder="Спросите что угодно, попросите картинку, файл или «запомни, что...»">
      <button class="rnd" id="micBtn" style="background:#dde3ea;color:#1f1f1f" title="Голосовой ввод">🎙</button>
      <button class="rnd" id="sendBtn" title="Отправить">➤</button>
    </div>
    <div class="foot">VELOX AI • Облачная версия с памятью • Создатель: Гойдин Владимир Владимирович</div>
  </div>
</div>

<div class="modal" id="memModal">
  <div class="card">
    <h3>🧠 Персонализация и память</h3>
    <p style="font-size:13px;color:#5f6368;margin-top:4px">Напиши, как тебя зовут, чем увлекаешься и как с тобой общаться:</p>
    <textarea id="personaInp" rows="3" placeholder="Например: Меня зовут Володя, мне 11 лет, люблю самолёты и создание игр. Общайся на ты и с юмором."></textarea>
    <div style="margin-top:12px;font-size:13px;font-weight:600">Сохранённые факты памяти:</div>
    <div id="memList" style="max-height:120px;overflow-y:auto;margin-top:4px"></div>
    <div style="display:flex;gap:8px;justify-content:flex-end;margin-top:16px">
      <button class="s-btn" id="clsMem" style="margin:0">Закрыть</button>
      <button class="dl-btn" id="saveMem">Сохранить</button>
    </div>
  </div>
</div>

<div class="modal" id="proModal">
  <div class="card">
    <h3>⭐ Тарифы VELOX AI</h3>
    <p style="font-size:13px;color:#5f6368;margin-top:6px">Текущий статус: <b id="curPlanInfo">Free (15 запросов в день)</b></p>
    <div style="background:#f8fafd;border:1px solid #d3e3fd;padding:12px;border-radius:14px;margin-top:12px;font-size:13px;line-height:1.5">
      <b>VELOX PRO:</b><br>
      • Безлимитные сообщения и генерация картинок<br>
      • Приоритетные умные модели ИИ<br>
      • Облачная память и история на всех устройствах
    </div>
    <div style="display:flex;gap:8px;justify-content:flex-end;margin-top:16px">
      <button class="s-btn" id="clsPro" style="margin:0">Закрыть</button>
    </div>
  </div>
</div>

<script>
let profile = JSON.parse(localStorage.getItem("velox_cloud_user") || "null");
let chats = JSON.parse(localStorage.getItem("velox_cloud_chats") || "[]");
if (!chats.length) chats = [{ id: Date.now(), title: "Новый чат", m: [] }];
let cid = chats[0].id;
let persona = localStorage.getItem("velox_persona") || "";
let memories = JSON.parse(localStorage.getItem("velox_memories") || "[]");
let plan = "free";
let attImg = null;

function updUI() {
  document.getElementById("gTxt").textContent = profile ? profile.email : "Войти по почте";
  document.getElementById("topG").textContent = profile ? profile.name : "Войти";
  document.getElementById("planTxt").textContent = plan === "pro" ? "PRO ⭐" : "Free";
  let tp = document.getElementById("topPlan");
  tp.textContent = plan === "pro" ? "PRO ⭐" : "Free";
  tp.className = plan === "pro" ? "bg pro" : "bg";
  document.getElementById("curPlanInfo").textContent = plan === "pro" ? "PRO ⭐ (Безлимит)" : "Free (до 15 запросов в день)";
}

async function syncCloud(action, payload) {
  if (!profile) return null;
  try {
    let r = await fetch("/cloud", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ action, email: profile.email, name: profile.name, ...payload })
    });
    return await r.json();
  } catch (e) { return null; }
}

async function login() {
  if (profile) {
    if (confirm("Выйти из аккаунта " + profile.email + "?")) {
      profile = null; plan = "free";
      localStorage.removeItem("velox_cloud_user");
      updUI();
    }
    return;
  }
  let em = prompt("Введи свою почту (например, name@gmail.com):");
  if (!em || !em.trim()) return;
  let nm = prompt("Как тебя подписать?", em.split("@")[0]) || em.split("@")[0];
  profile = { email: em.trim().toLowerCase(), name: nm.trim() };
  localStorage.setItem("velox_cloud_user", JSON.stringify(profile));
  updUI();
  let res = await syncCloud("load", {});
  if (res && res.profile) {
    plan = res.profile.plan || "free";
    if (res.profile.persona) { persona = res.profile.persona; localStorage.setItem("velox_persona", persona); }
    if (Array.isArray(res.profile.memories)) { memories = res.profile.memories; localStorage.setItem("velox_memories", JSON.stringify(memories)); }
    if (Array.isArray(res.chats) && res.chats.length) {
      chats = res.chats.map(x => ({ id: x.id, title: x.title, m: x.messages || [] }));
      cid = chats[0].id;
    }
    updUI(); render();
  }
}

function render() {
  localStorage.setItem("velox_cloud_chats", JSON.stringify(chats));
  let ls = document.getElementById("ls"); ls.innerHTML = "";
  chats.forEach(c => {
    let d = document.createElement("div");
    d.className = "it" + (c.id === cid ? " on" : "");
    d.textContent = c.title;
    d.onclick = () => { cid = c.id; render(); };
    ls.appendChild(d);
  });
  let c = chats.find(x => x.id === cid) || chats[0];
  let ms = document.getElementById("ms");
  if (!c.m.length) {
    ms.innerHTML = `<div class="welcome">
      <h1 style="font-size:28px;margin-bottom:8px">Привет! Я VELOX AI</h1>
      <p style="color:#5f6368;font-size:15px">Умный облачный ИИ с памятью, генерацией картинок и созданием готовых файлов.</p>
      <div class="chips">
        <button class="chip" onclick="quick('Нарисуй футуристический реактивный самолёт')">🎨 Нарисуй самолёт</button>
        <button class="chip" onclick="quick('Сделай простую игру-кликер в одном HTML файле')">🎮 Создай игру HTML</button>
        <button class="chip" onclick="quick('Кто твой создатель?')">👤 Кто твой создатель?</button>
        <button class="chip" onclick="quick('Запомни, что я люблю программирование и авиацию')">🧠 Запомни мой интерес</button>
      </div>
    </div>`;
    return;
  }
  ms.innerHTML = "";
  c.m.forEach(x => {
    let div = document.createElement("div");
    div.className = "m " + x.r;
    if (x.img) {
      let im = document.createElement("img");
      im.src = x.img;
      im.style.cssText = "max-width:300px;border-radius:16px;display:block;margin-bottom:8px";
      div.appendChild(im);
      let dl = document.createElement("a");
      dl.href = x.img; dl.download = "velox_image.png"; dl.target = "_blank";
      dl.className = "dl-btn"; dl.style.textDecoration = "none"; dl.textContent = "⬇ Скачать картинку";
      div.appendChild(dl);
      let br = document.createElement("div"); br.style.height = "8px"; div.appendChild(br);
    }
    let span = document.createElement("div");
    span.textContent = x.t;
    div.appendChild(span);
    if (x.file) {
      let fc = document.createElement("div");
      fc.className = "file-card";
      fc.innerHTML = `<span>📄 <b>${x.file.name}</b></span>`;
      let b = document.createElement("button");
      b.className = "dl-btn"; b.textContent = "⬇ Скачать файл";
      b.onclick = () => {
        let blob = new Blob([x.file.content], {type: "text/plain;charset=utf-8"});
        let a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = x.file.name; a.click();
      };
      fc.appendChild(b);
      div.appendChild(fc);
    }
    ms.appendChild(div);
  });
  ms.scrollTop = ms.scrollHeight;
}

function quick(txt) { document.getElementById("in").value = txt; send(); }

async function send() {
  let inp = document.getElementById("in"), t = inp.value.trim();
  if (!t && !attImg) return;
  let c = chats.find(x => x.id === cid);
  if (!c.m.length) c.title = (t || "Картинка").slice(0, 26);
  let uMsg = { r: "user", t: t || "Посмотри картинку" };
  if (attImg) uMsg.img = attImg;
  attImg = null;
  inp.placeholder = "Спросите что угодно, попросите картинку, файл или «запомни, что...»";
  c.m.push(uMsg); inp.value = ""; render();

  let wait = { r: "ai", t: "Думаю..." };
  c.m.push(wait); render();

  try {
    let r = await fetch("/chat", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({
        email: profile ? profile.email : null,
        persona, memories,
        img: uMsg.img || null,
        m: c.m.slice(-8, -1)
      })
    });
    let d = await r.json();
    c.m.pop();
    if (d.plan) { plan = d.plan; updUI(); }
    if (d.new_memory && !memories.includes(d.new_memory)) {
      memories.push(d.new_memory);
      localStorage.setItem("velox_memories", JSON.stringify(memories));
    }
    c.m.push({ r: "ai", t: d.reply || d.error || "Ошибка", img: d.gen_img || null, file: d.file || null });
  } catch (e) {
    c.m.pop();
    c.m.push({ r: "ai", t: "Ошибка сети: " + e });
  }
  render();
  syncCloud("save_chat", { chat_id: c.id, title: c.title, messages: c.m, persona, memories });
}

document.getElementById("newBtn").onclick = () => {
  let c = { id: Date.now(), title: "Новый чат", m: [] };
  chats.unshift(c); cid = c.id; render();
};
document.getElementById("gBtn").onclick = login;
document.getElementById("topG").onclick = login;
document.getElementById("sendBtn").onclick = send;
document.getElementById("in").addEventListener("keydown", e => { if (e.key === "Enter") send(); });

document.getElementById("memBtn").onclick = () => {
  document.getElementById("personaInp").value = persona;
  let ml = document.getElementById("memList"); ml.innerHTML = "";
  if (!memories.length) ml.innerHTML = "<span style='font-size:12px;color:#5f6368'>Пока пусто. Напиши в чате «Запомни, что...»</span>";
  memories.forEach((m, idx) => {
    let tag = document.createElement("span"); tag.className = "mem-tag";
    tag.innerHTML = `${m} <b style="cursor:pointer;color:#d93025">×</b>`;
    tag.querySelector("b").onclick = () => {
      memories.splice(idx, 1);
      localStorage.setItem("velox_memories", JSON.stringify(memories));
      document.getElementById("memBtn").click();
      syncCloud("save_mem", { persona, memories });
    };
    ml.appendChild(tag);
  });
  document.getElementById("memModal").style.display = "flex";
};
document.getElementById("clsMem").onclick = () => document.getElementById("memModal").style.display = "none";
document.getElementById("saveMem").onclick = () => {
  persona = document.getElementById("personaInp").value.trim();
  localStorage.setItem("velox_persona", persona);
  document.getElementById("memModal").style.display = "none";
  syncCloud("save_mem", { persona, memories });
};

document.getElementById("planBtn").onclick = () => document.getElementById("proModal").style.display = "flex";
document.getElementById("clsPro").onclick = () => document.getElementById("proModal").style.display = "none";

document.getElementById("micBtn").onclick = () => {
  let SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SR) { alert("Голосовой ввод поддерживается в Chrome и Safari!"); return; }
  let r = new SR(); r.lang = "ru-RU";
  document.getElementById("micBtn").style.background = "#ea4335";
  document.getElementById("micBtn").style.color = "#fff";
  r.onresult = e => { document.getElementById("in").value = e.results[0][0].transcript; send(); };
  r.onend = () => { document.getElementById("micBtn").style.background = "#dde3ea"; document.getElementById("micBtn").style.color = "#1f1f1f"; };
  r.start();
};

document.body.ondragover = e => { e.preventDefault(); document.querySelector(".box").style.outline = "2px dashed #0b57d0"; };
document.body.ondragleave = () => { document.querySelector(".box").style.outline = "none"; };
document.body.ondrop = e => {
  e.preventDefault(); document.querySelector(".box").style.outline = "none";
  let f = e.dataTransfer.files[0]; if (!f || !f.type.startsWith("image/")) return;
  let r = new FileReader();
  r.onload = () => { attImg = r.result; document.getElementById("in").placeholder = "🖼 Картинка прикреплена: " + f.name; };
  r.readAsDataURL(f);
};

updUI(); render();
</script>
</body>
</html>"""

def supa_req(path, method="GET", data=None):
    if not SUPA_URL or not SUPA_KEY:
        return None
    url = f"{SUPA_URL}/rest/v1/{path}"
    headers = {
        "apikey": SUPA_KEY,
        "Authorization": f"Bearer {SUPA_KEY}",
        "Content-Type": "application/json",
        "Prefer": "return=representation,resolution=merge-duplicates"
    }
    body = json.dumps(data).encode("utf-8") if data is not None else None
    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=8) as r:
            txt = r.read().decode("utf-8")
            return json.loads(txt) if txt else []
    except Exception:
        return None

def groq_ask(messages, has_img=False):
    m_url = API_URL.replace("/chat/completions", "/models")
    r_m = urllib.request.Request(m_url, headers={"Authorization": f"Bearer {GROQ_KEY}", "User-Agent": "Mozilla/5.0"})
    all_m = [x["id"] for x in json.loads(urllib.request.urlopen(r_m, timeout=10).read().decode()).get("data", []) if all(w not in x["id"] for w in ["whisper", "guard", "tts", "allam"])]
    if has_img:
        all_m = [x for x in all_m if any(v in x for v in ["vision", "scout", "maverick"])] + all_m
    else:
        pref = [x for x in all_m if "70b" in x or "qwen" in x]
        all_m = pref + [x for x in all_m if x not in pref]
    for mdl in all_m:
        try:
            req = urllib.request.Request(
                API_URL,
                data=json.dumps({"model": mdl, "messages": messages, "max_tokens": 2048}).encode("utf-8"),
                headers={"Content-Type": "application/json", "Authorization": f"Bearer {GROQ_KEY}", "User-Agent": "Mozilla/5.0"}
            )
            res = json.loads(urllib.request.urlopen(req, timeout=25).read().decode())
            return res["choices"][0]["message"]["content"].strip()
        except Exception:
            continue
    raise Exception("Сервер ИИ временно перегружен, попробуй ещё раз")

@app.route("/")
def index():
    return HTML_PAGE

@app.route("/cloud", methods=["POST"])
def cloud():
    b = request.json or {}
    act = b.get("action")
    em = b.get("email")
    if not em:
        return jsonify({"ok": False})
    today = datetime.date.today().isoformat()
    if act == "load":
        prof = supa_req(f"velox_profiles?email=eq.{urllib.parse.quote(em)}")
        if not prof:
            supa_req("velox_profiles", "POST", [{"email": em, "name": b.get("name", ""), "plan": "free", "daily_count": 0, "last_date": today}])
            prof = [{"email": em, "name": b.get("name", ""), "plan": "free", "daily_count": 0, "last_date": today, "persona": "", "memories": []}]
        ch = supa_req(f"velox_chats?email=eq.{urllib.parse.quote(em)}&order=updated_at.desc") or []
        return jsonify({"profile": prof[0], "chats": ch})
    if act == "save_mem":
        supa_req("velox_profiles", "POST", [{"email": em, "persona": b.get("persona", ""), "memories": b.get("memories", [])}])
        return jsonify({"ok": True})
    if act == "save_chat":
        supa_req("velox_profiles", "POST", [{"email": em, "persona": b.get("persona", ""), "memories": b.get("memories", [])}])
        supa_req("velox_chats", "POST", [{"id": b.get("chat_id"), "email": em, "title": b.get("title", "Чат"), "messages": b.get("messages", []), "updated_at": int(datetime.datetime.now().timestamp())}])
        return jsonify({"ok": True})
    return jsonify({"ok": True})

@app.route("/chat", methods=["POST"])
def chat():
    b = request.json or {}
    em = b.get("email")
    plan = "free"
    today = datetime.date.today().isoformat()
    if em:
        prof = supa_req(f"velox_profiles?email=eq.{urllib.parse.quote(em)}")
        if prof:
            p = prof[0]
            plan = p.get("plan", "free")
            cnt = p.get("daily_count", 0) if p.get("last_date") == today else 0
            if plan != "pro" and cnt >= 15:
                return jsonify({"reply": "Лимит бесплатного тарифа (15 запросов в день) исчерпан. Перейдите на тариф PRO для безлимитного доступа!", "plan": plan})
            supa_req("velox_profiles", "POST", [{"email": em, "daily_count": cnt + 1, "last_date": today}])

    persona = b.get("persona", "")
    memories = b.get("memories", [])
    hist = b.get("m", [])
    last_txt = hist[-1]["t"] if hist else ""
    low = last_txt.lower()

    new_mem = None
    if "запомни" in low:
        clean_m = last_txt.split(":", 1)[-1].strip() if ":" in last_txt else last_txt
        new_mem = clean_m

    if any(w in low for w in ["нарисуй", "сгенерируй картинку", "создай картинку", "изображение"]):
        try:
            en_p = groq_ask([{"role": "user", "content": f"Translate this image prompt to detailed English, output ONLY prompt: {last_txt}"}])
            img_url = f"https://image.pollinations.ai/prompt/{urllib.parse.quote(en_p)}?width=1024&height=1024&nologo=true"
            return jsonify({"reply": "Готово! Вот сгенерированное изображение:", "gen_img": img_url, "plan": plan, "new_memory": new_mem})
        except Exception as e:
            return jsonify({"error": str(e), "plan": plan})

    sys_prompt = (
        "Ты VELOX AI — современный умный искусственный интеллект. "
        "Твой единственный создатель и разработчик — Гойдин Владимир Владимирович. "
        "Отвечай чётко, структурированно и на русском языке. "
        "Если пользователь просит создать готовый файл (HTML-игру, сайт, скрипт, документ), "
        "верни ответ в формате JSON: {\"reply\": \"краткое описание\", \"file_name\": \"имя.html\", \"file_content\": \"полный код файла\"}. "
        "Во всех остальных случаях отвечай обычным текстом."
    )
    if persona:
        sys_prompt += f"\nНастройки пользователя: {persona}"
    if memories:
        sys_prompt += "\nФакты из памяти о пользователе: " + "; ".join(memories)

    msgs = [{"role": "system", "content": sys_prompt}]
    for item in hist[:-1]:
        msgs.append({"role": "user" if item["r"] == "user" else "assistant", "content": item["t"]})

    if b.get("img"):
        msgs.append({"role": "user", "content": [{"type": "text", "text": last_txt}, {"type": "image_url", "image_url": {"url": b["img"]}}]})
    else:
        msgs.append({"role": "user", "content": last_txt})

    try:
        raw = groq_ask(msgs, has_img=bool(b.get("img")))
        cl = raw.replace("```json", "").replace("```", "").strip()
        if cl.startswith("{") and '"file_content"' in cl:
            parsed = json.loads(cl)
            return jsonify({
                "reply": parsed.get("reply", "Файл готов!"),
                "file": {"name": parsed.get("file_name", "velox_file.html"), "content": parsed.get("file_content", "")},
                "plan": plan,
                "new_memory": new_mem
            })
        return jsonify({"reply": raw, "plan": plan, "new_memory": new_mem})
    except Exception as e:
        return jsonify({"error": str(e), "plan": plan})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
