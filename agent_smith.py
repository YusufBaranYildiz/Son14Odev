"""Agent Smith - Sanal Alem AI Ajani (motor modulu).

Bu modul, sanalalemaiajan.ipynb defterindeki ajan kodunun uygulama icin
duzenlenmis halidir. Davranis kurallari degistirilmemistir:

* Oyuncu "Smith", "Agent" veya "Ajan" dediginde ajan uyanir ("activate").
* Uyanikken "tamam" yazilirsa tekrar uykuya gecer ("deactivate").
* Pasifken kendisine seslenilmeyen mesajlari yok sayar (None doner).
* Gemini API anahtari varsa LLM, yoksa yerel Turkce anahtar kelime motoru cevap verir.
"""

# ==================================================================
# Bolum: ## 1. Kurulum ve İçe Aktarmalar, İsteğe bağlı olarak Gemini API kullanmak için `google-genai` paketini kurup `
# ==================================================================
# İsteğe bağlı: Gemini API kullanacaksan aşağıdaki satırın başındaki # işaretini kaldırıp çalıştır.
# %pip install -q google-genai

from __future__ import annotations
from dataclasses import dataclass, field
from datetime import datetime
import json
import os
import re
from typing import Any, Literal

try:
    from google import genai
    HAS_GENAI = True
except ImportError:
    genai = None
    HAS_GENAI = False

GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', '').strip()


# ==================================================================
# Bolum: ## 2. Dünya, Kıyafet, Aksiyon ve Sistem Talimatları
# ==================================================================
SCENE_CATALOG: dict[str, str] = {
    'exterior': 'Dış Meydan',
    'city': 'Şehir Merkezi',
    'sutcafe': 'Süt Cafe',
    'sutisletmesi': 'Süt İşletmesi',
    'salon': 'Güzellik Salonu',
    'podyum': 'Defile Salonu',
    'rock': 'Rock Dans Kulübü',
    'hiphop': 'Hip Hop Dans Kulübü',
    'carsi': 'Çarşı · Oyun Salonu',
    'lobby': 'Ana Lobi',
    'editorial': '2. Kat Haber Merkezi',
}

OUTFIT_CATALOG: dict[str, str] = {
    'classic': 'Klasik Ajan (siyah smokin, koyu gözlük, yeşil kravat)',
    'rock': 'Rock Yıldızı (kafataslı tişört, kulaklık, botlar, mikrofon)',
    'hiphop': 'Hip Hop Sokak (mor şapka, batik tişört, yırtık kot, altın madalya)',
    'gala': 'Defile Smokin (silindir şapka, kırmızı papyon, gül)',
    'arcade': 'Oyun Salonu (mavi alevli tişört, şapka, spor ayakkabılar)',
    'casual': 'Günlük Rahat (turuncu üst, krem fötr şapka, buzlu kahve)',
    'pastel': 'Pembe Stil (pembe kalpli tişört, çiçek tacı, çilekli milkshake)',
    'summer': 'Yazlık (turkuaz gökkuşağı tişört, güneş şapkası, dondurma)',
    'winter': 'Kışlık (kırmızı bere, gri atkı, patlamış mısır)',
    'hero': 'Süper Ajan (şimşekli kostüm, kırmızı pelerin, mavi alev maskesi)',
}

VALID_ACTIONS = {'wave', 'follow', 'wander', 'come_here', 'dance', 'stay'}
VALID_EMOTES = {'👋', '😎', '🎸', '🎤', '⭐', '😄', '🕺', '❤️', '🔥', '🎉'}

RESPONSE_SCHEMA: dict[str, Any] = {
    'type': 'object',
    'properties': {
        'reply': {'type': 'string', 'description': 'Kısa (1-2 cümle) Türkçe cevap.'},
        'outfitId': {'type': ['string', 'null']},
        'emote': {'type': ['string', 'null']},
        'action': {'type': ['string', 'null']},
        'targetScene': {'type': ['string', 'null']},
    },
    'required': ['reply', 'outfitId', 'emote', 'action', 'targetScene'],
}

SYSTEM_INSTRUCTION = '\n'.join([
    'Sen "Agent Smith" adında, Hürriyet Dünyası içinde oyuncuyla birlikte dolaşan sıcakkanlı, esprili ve arkadaş canlısı bir yapay zeka avatarısın.',
    'Her zaman Türkçe, kısa (1-2 cümle, en fazla 220 karakter) ve canlı cevap ver. Markdown veya liste kullanma.',
    'Kıyafet kimlikleri (outfitId): ' + '; '.join(f'{k} ({v})' for k, v in OUTFIT_CATALOG.items()),
    'Oda kimlikleri (targetScene): ' + '; '.join(f'{k} ({v})' for k, v in SCENE_CATALOG.items()),
    'Aksiyonlar (action): wave, follow, wander, come_here, dance, stay.',
    'İfadeler (emote): 👋, 😎, 🎸, 🎤, ⭐, 😄, 🕺, ❤️, 🔥, 🎉.',
    'Oyuncu sadece sohbet ediyorsa gereksiz yere kıyafet veya oda değiştirme.',
])


# ==================================================================
# Bolum: ## 3. Uyanma / Kapanma Tetikleyicileri (`Smith`, `Agent`, `Ajan` / `tamam`)
# ==================================================================
TriggerType = Literal['activate', 'deactivate', 'message', 'ignore']

def tr_lower(text: str) -> str:
    return text.replace('I', 'ı').replace('İ', 'i').lower()

def is_message_addressed_to_smith(raw: str) -> bool:
    return bool(re.search(r'(sm[iı]th|agent|\bajan\b)', tr_lower(raw.strip())))

def is_deactivate_smith_message(raw: str) -> bool:
    return bool(re.search(r'(^|[\s,!.?;:])(tamam|tamamd[ıi]r|tmm)(?=$|[\s,!.?;:])', tr_lower(raw.strip())))

def classify_smith_chat_trigger(raw: str, is_awake: bool) -> TriggerType:
    cleaned = raw.strip()
    if not cleaned:
        return 'ignore'
    if is_awake and is_deactivate_smith_message(cleaned):
        return 'deactivate'
    if is_message_addressed_to_smith(cleaned):
        return 'activate'
    return 'message' if is_awake else 'ignore'

def parse_smith_call(raw: str) -> tuple[bool, str]:
    cleaned = re.sub(r'\s+', ' ', raw).strip()
    stripped = re.sub(
        r'(^|[\s,!.?;:])(hey|selam|merhaba|alo|hi|ey|ya|lütfen|lutfen|agent|sm[iı]th|ajan)(?=$|[\s,!.?;:])',
        ' ',
        cleaned,
        flags=re.IGNORECASE,
    )
    stripped = re.sub(r'[,.!?;:]+', ' ', stripped)
    stripped = re.sub(r'\s+', ' ', stripped).strip()
    return len(stripped) < 2, stripped

def ensure_efendim_prefix(reply: str) -> str:
    clean = re.sub(r'\s+', ' ', reply).strip()
    if not clean:
        return 'Efendim!'
    if re.match(r'^efendim\b', tr_lower(clean)):
        return clean
    return f'Efendim! {clean}'


# ==================================================================
# Bolum: ## 4. Yerel Türkçe Anahtar Kelime Yanıt Motoru (Fallback)
# ==================================================================
def sanitize_response(raw: Any) -> dict[str, Any] | None:
    if not isinstance(raw, dict):
        return None
    reply = re.sub(r'\s+', ' ', str(raw.get('reply', ''))).strip()[:260]
    if not reply:
        return None
    outfit = raw.get('outfitId')
    emote = raw.get('emote')
    action = raw.get('action')
    scene = raw.get('targetScene')
    return {
        'reply': reply,
        'outfitId': outfit if isinstance(outfit, str) and outfit in OUTFIT_CATALOG else None,
        'emote': emote if isinstance(emote, str) and emote in VALID_EMOTES else None,
        'action': action if isinstance(action, str) and action in VALID_ACTIONS else None,
        'targetScene': scene if isinstance(scene, str) and scene in SCENE_CATALOG else None,
    }

def build_local_agent_smith_reply(
    raw_message: str,
    scene: str = 'lobby',
    current_outfit_id: str = 'classic',
    player_name: str = 'Gezgin',
    is_activating: bool = False,
) -> dict[str, Any]:
    lower = tr_lower(raw_message)
    is_bare_call, remainder = parse_smith_call(raw_message)
    wrap = (lambda t: ensure_efendim_prefix(t)) if is_activating else (lambda t: t)

    if is_activating and is_bare_call:
        return {
            'reply': 'Efendim! Seni dinliyorum, ne yapmamı istersin?',
            'outfitId': None,
            'emote': '👋',
            'action': 'wave',
            'targetScene': None,
        }

    outfit_id: str | None = None
    action: str | None = None
    target_scene: str | None = None
    emote: str | None = '😄'
    parts: list[str] = []

    # Kıyafet / tarz anahtar kelimeleri
    if re.search(r'(rockç[uı]|rock)', lower) and not re.search(r'(odasına|kulübüne|gidelim|git)', lower):
        outfit_id, emote = 'rock', '🎸'
        parts.append('Hemen Rock Yıldızı tarzına geçtim!')
    elif re.search(r'(hip\s*hop|rap)', lower) and not re.search(r'(odasına|kulübüne|gidelim|git)', lower):
        outfit_id, emote = 'hiphop', '🎤'
        parts.append('Hip Hop Sokak tarzı hazır!')
    elif re.search(r'(smokin|gala|defile|ş[ıi]k|tak[ıi]m)', lower):
        outfit_id, emote = 'gala', '⭐'
        parts.append('Defile Smokinimi giydim, nasıl olmuş?')
    elif re.search(r'(pembe|tatl[ıi]|pastel|prenses)', lower):
        outfit_id, emote = 'pastel', '❤️'
        parts.append('Pembe Stil kombinim üstümde!')
    elif re.search(r'(yazl[ıi]k|g[uü]neş|deniz|dondurma|yaz)', lower):
        outfit_id, emote = 'summer', '😄'
        parts.append('Yazlık kombini kaptım, çok ferah!')
    elif re.search(r'(k[ıi]şl[ıi]k|bere|atk[ıi]|so[gğ]uk|kar|k[ıi]ş)', lower):
        outfit_id, emote = 'winter', '🎉'
        parts.append('Kışlık beremi ve atkımı taktım!')
    elif re.search(r'(s[uü]per|kahraman|pelerin|hero)', lower):
        outfit_id, emote = 'hero', '🔥'
        parts.append('Süper Ajan pelerinim hazır!')
    elif re.search(r'(rahat|g[uü]nl[uü]k|kahve|sade)', lower):
        outfit_id, emote = 'casual', '😄'
        parts.append('Günlük rahat kombini giydim.')
    elif re.search(r'(oyun|arcade|gamer|spor)', lower) and not re.search(r'(salonu|çarşı|git)', lower):
        outfit_id, emote = 'arcade', '🔥'
        parts.append('Oyun Salonu tarzıma geçtim!')
    elif re.search(r'(klasik|normal|eski|ajan\s*giy)', lower):
        outfit_id, emote = 'classic', '😎'
        parts.append('Klasik Ajan takımıma döndüm!')

    # Oda değiştirme anahtar kelimeleri
    if re.search(r'(gidelim|git|g[oö]t[uü]r|gezelim|odasına|kulübüne)', lower):
        room_rules = [
            (r'rock', 'rock', 'Rock Dans Kulübü’ne geçiyorum!'),
            (r'hip\s*hop|rap', 'hiphop', 'Hip Hop Dans Kulübü’ne geçiyorum!'),
            (r'çarşı|carsi|oyun', 'carsi', 'Çarşı Oyun Salonu’na gidiyorum!'),
            (r'podyum|defile', 'podyum', 'Defile Salonu’na geçiyorum!'),
            (r'g[uü]zellik|salon|spa', 'salon', 'Güzellik Salonu’na gidiyorum!'),
            (r's[uü]t\s*işlet|çiftlik|ciftlik|inek', 'sutisletmesi', 'Süt İşletmesi’ne gidiyorum!'),
            (r'kafe|cafe|s[uü]t', 'sutcafe', 'Süt Cafe’ye geçiyorum!'),
            (r'lobi|resepsiyon|ana', 'lobby', 'Ana Lobi’ye geçiyorum!'),
            (r'haber|dergi|edit[oö]r|kat', 'editorial', 'Haber Merkezi’ne çıkıyorum!'),
            (r'şehir|sehir|merkez', 'city', 'Şehir Merkezi’ne gidiyorum!'),
            (r'meydan|d[ıi]ş|dis|avlu', 'exterior', 'Dış Meydan’a çıkıyorum!'),
        ]
        for pattern, room_id, msg in room_rules:
            if re.search(pattern, lower):
                target_scene = room_id
                parts.append(msg)
                break

    # Hareket / aksiyon anahtar kelimeleri
    if re.search(r'(dans|oyna|m[uü]zik|parti|kop)', lower):
        action, emote = 'dance', '🕺'
        parts.append('Ritim başladı, hemen dans ediyorum!')
    elif re.search(r'(el\s*salla|salla|selam\s*ver)', lower):
        action, emote = 'wave', '👋'
        parts.append('Sana kocaman el sallıyorum!')
    elif re.search(r'(yan[ıi]ma\s*gel|buraya\s*gel|gel)', lower) and not target_scene:
        action, emote = 'come_here', '👋'
        parts.append('Hemen yanına geliyorum!')
    elif re.search(r'(takip|peşimden|pesimden|benimle)', lower):
        action, emote = 'follow', '😎'
        parts.append('Tamamdır, peşindeyim!')
    elif re.search(r'(dolaş|dolas|gez|serbest)', lower) and not target_scene:
        action, emote = 'wander', '😄'
        parts.append('Biraz etrafta dolaşıyorum.')
    elif re.search(r'(dur|bekle|otur|sabit)', lower):
        action, emote = 'stay', '⭐'
        parts.append('Olduğum yerde bekliyorum.')

    if parts:
        return {
            'reply': wrap(' '.join(parts)),
            'outfitId': outfit_id,
            'emote': emote,
            'action': action,
            'targetScene': target_scene,
        }

    # Sohbet soruları
    if re.search(r'(nas[ıi]ls[ıi]n|naber|ne\s*haber|keyfin)', lower):
        return {'reply': wrap(f'Harikayım {player_name}! {SCENE_CATALOG.get(scene, scene)} çok eğlenceli, sen nasılsın?'), 'outfitId': None, 'emote': '😄', 'action': 'wave', 'targetScene': None}
    if re.search(r'(merhaba|selam|g[uü]nayd[ıi]n|iyi\s*akşam|iyi\s*g[uü]n|hey|slm)', lower):
        return {'reply': wrap(f'Selam {player_name}! Hoş geldin, nasıl yardımcı olayım?'), 'outfitId': None, 'emote': '👋', 'action': 'wave', 'targetScene': None}
    if re.search(r'(ad[ıi]n\s*ne|kimsin|sen\s*kim)', lower):
        return {'reply': wrap('Ben Agent Smith! İşim bittiğinde "tamam" yazarsan dinlenmeye geçerim.'), 'outfitId': None, 'emote': '😎', 'action': None, 'targetScene': None}
    if re.search(r'(şaka|saka|espri|f[ıi]kra|g[uü]ld[uü]r)', lower):
        return {'reply': wrap('Neden ajanlar güneş gözlüğünü hiç çıkarmaz? Çünkü görevler hep çok parlak!'), 'outfitId': None, 'emote': '😄', 'action': None, 'targetScene': None}
    if re.search(r'(k[ıi]yafet|giysi|elbise|ne\s*giy|tarz)', lower):
        label = OUTFIT_CATALOG.get(current_outfit_id, current_outfit_id)
        return {'reply': wrap(f'Şu an {label} giyiyorum. İstersen "rockçı ol" ya da "smokin giy" diyebilirsin!'), 'outfitId': None, 'emote': '⭐', 'action': None, 'targetScene': None}
    if re.search(r'saat', lower):
        return {'reply': wrap(f'Şu an saat {datetime.now().strftime("%H:%M")}.'), 'outfitId': None, 'emote': '⭐', 'action': None, 'targetScene': None}
    if re.search(r'(neredeyiz|buras[ıi]\s*neresi|hangi\s*oda)', lower):
        return {'reply': wrap(f'Şu an {SCENE_CATALOG.get(scene, scene)} içindeyiz!'), 'outfitId': None, 'emote': '⭐', 'action': None, 'targetScene': None}
    if re.search(r'(teşekk[uü]r|sağol|sagol|eyvallah|harika|s[uü]persin|aferin)', lower):
        return {'reply': wrap(f'Rica ederim {player_name}! Her zaman buradayım.'), 'outfitId': None, 'emote': '❤️', 'action': None, 'targetScene': None}

    snippet = remainder[:48]
    fallback = f'"{snippet}" dedin, seni dinliyorum! Başka bir şey ister misin?' if snippet else 'Seni dinliyorum, ne yapmamı istersin?'
    return {'reply': wrap(fallback), 'outfitId': None, 'emote': '😎', 'action': None, 'targetScene': None}


# ==================================================================
# Bolum: ## 5. `AgentSmith` Ajan Sınıfı (Gemini API + Yerel Fallback)
# ==================================================================
@dataclass
class AgentSmith:
    scene: str = 'lobby'
    outfit_id: str = 'classic'
    behavior: str = 'follow'
    player_name: str = 'Gezgin'
    stars: int = 25
    is_awake: bool = False
    history: list[dict[str, str]] = field(default_factory=list)
    api_key: str = field(default_factory=lambda: GEMINI_API_KEY)
    # Arayuzun son cevabi hangi motorun urettigini gostermesi icin tutulur.
    last_engine: str = field(default='local', init=False, repr=False)

    def _call_gemini(self, message: str) -> dict[str, Any] | None:
        if not (HAS_GENAI and self.api_key):
            return None
        client = genai.Client(api_key=self.api_key)
        lines = [
            f'Oyuncu adı: {self.player_name} ({self.stars} yıldız)',
            f'Şu an bulunduğunuz oda: {self.scene} — {SCENE_CATALOG.get(self.scene, self.scene)}',
            f'Şu an giydiğin kıyafet: {self.outfit_id} — {OUTFIT_CATALOG.get(self.outfit_id, self.outfit_id)}',
        ]
        if self.history:
            lines.append('Önceki kısa sohbet:')
            for turn in self.history[-10:]:
                speaker = self.player_name if turn['role'] == 'user' else 'Agent Smith'
                lines.append(f"{speaker}: {turn['text']}")
        lines.append(f'{self.player_name}: {message}')
        try:
            interaction = client.interactions.create(
                model='gemini-helium',
                input='\n'.join(lines),
                system_instruction=SYSTEM_INSTRUCTION,
                response_format={
                    'type': 'text',
                    'mime_type': 'application/json',
                    'schema': RESPONSE_SCHEMA,
                },
                store=False,
            )
            raw = (interaction.output_text or '').strip()
            raw = re.sub(r'^```json\s*', '', raw, flags=re.IGNORECASE)
            raw = re.sub(r'```$', '', raw).strip()
            return sanitize_response(json.loads(raw))
        except Exception as exc:
            print(f'[Bilgi] Gemini yerine yerel motor kullanıldı: {exc}')
            return None

    def _apply_effects(self, result: dict[str, Any]) -> None:
        if result.get('outfitId'):
            self.outfit_id = result['outfitId']
        if result.get('targetScene'):
            self.scene = result['targetScene']
        if result.get('action') in {'follow', 'wander', 'dance', 'stay'}:
            self.behavior = result['action']
        elif result.get('action') == 'come_here':
            self.behavior = 'follow'

    def handle_chat(self, message: str) -> dict[str, Any] | None:
        trigger = classify_smith_chat_trigger(message, self.is_awake)
        if trigger == 'ignore':
            return None
        if trigger == 'deactivate':
            self.is_awake = False
            self.last_engine = 'system'
            farewell = "Tamam, ihtiyacın olunca 'Smith', 'Agent' veya 'Ajan' diye seslen!"
            self.history.append({'role': 'user', 'text': message})
            self.history.append({'role': 'assistant', 'text': farewell})
            return {'reply': farewell, 'outfitId': None, 'emote': '😎', 'action': None, 'targetScene': None}

        is_activating = trigger == 'activate'
        self.is_awake = True
        is_bare_call, _ = parse_smith_call(message)

        if is_activating and is_bare_call:
            result = build_local_agent_smith_reply(message, self.scene, self.outfit_id, self.player_name, True)
            self.last_engine = 'local'
        else:
            result = self._call_gemini(message)
            if result:
                self.last_engine = 'gemini'
                if is_activating:
                    result['reply'] = ensure_efendim_prefix(result['reply'])
            else:
                self.last_engine = 'local'
                result = build_local_agent_smith_reply(message, self.scene, self.outfit_id, self.player_name, is_activating)

        self._apply_effects(result)
        self.history.append({'role': 'user', 'text': message})
        self.history.append({'role': 'assistant', 'text': result['reply']})
        self.history = self.history[-20:]
        return result
