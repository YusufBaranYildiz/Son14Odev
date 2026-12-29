(function (root, factory) {
    if (typeof module === "object" && module.exports) {
        module.exports = factory();
    } else {
        root.AgentSmithEngine = factory();
    }
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
    "use strict";

    const SCENE_CATALOG = Object.freeze({
        exterior: "Dış Meydan",
        city: "Şehir Merkezi",
        sutcafe: "Süt Cafe",
        sutisletmesi: "Süt İşletmesi",
        salon: "Güzellik Salonu",
        podyum: "Defile Salonu",
        rock: "Rock Dans Kulübü",
        hiphop: "Hip Hop Dans Kulübü",
        carsi: "Çarşı · Oyun Salonu",
        lobby: "Ana Lobi",
        editorial: "2. Kat Haber Merkezi",
    });

    const OUTFIT_CATALOG = Object.freeze({
        classic: "Klasik Ajan (siyah smokin, koyu gözlük, yeşil kravat)",
        rock: "Rock Yıldızı (kafataslı tişört, kulaklık, botlar, mikrofon)",
        hiphop: "Hip Hop Sokak (mor şapka, batik tişört, yırtık kot, altın madalya)",
        gala: "Defile Smokin (silindir şapka, kırmızı papyon, gül)",
        arcade: "Oyun Salonu (mavi alevli tişört, şapka, spor ayakkabılar)",
        casual: "Günlük Rahat (turuncu üst, krem fötr şapka, buzlu kahve)",
        pastel: "Pembe Stil (pembe kalpli tişört, çiçek tacı, çilekli milkshake)",
        summer: "Yazlık (turkuaz gökkuşağı tişört, güneş şapkası, dondurma)",
        winter: "Kışlık (kırmızı bere, gri atkı, patlamış mısır)",
        hero: "Süper Ajan (şimşekli kostüm, kırmızı pelerin, mavi alev maskesi)",
    });

    const VALID_ACTIONS = new Set(["wave", "follow", "wander", "come_here", "dance", "stay"]);
    const VALID_EMOTES = new Set(["👋", "😎", "🎸", "🎤", "⭐", "😄", "🕺", "❤️", "🔥", "🎉"]);
    const UNICODE_WORD_CHAR = /[\p{L}\p{N}_]/u;

    function trLower(text) {
        return String(text).replace(/I/g, "ı").replace(/İ/g, "i").toLowerCase();
    }

    function getCatalogLabel(catalog, key) {
        return Object.prototype.hasOwnProperty.call(catalog, key) ? catalog[key] : key;
    }

    function isMessageAddressedToSmith(raw) {
        const lowered = trLower(String(raw).trim());
        return /(?:sm[iı]th|agent|(?:^|[^\p{L}\p{N}_])ajan(?=$|[^\p{L}\p{N}_]))/u.test(lowered);
    }

    function isDeactivateSmithMessage(raw) {
        return /(^|[\s,!.?;:])(tamam|tamamd[ıi]r|tmm)(?=$|[\s,!.?;:])/.test(trLower(String(raw).trim()));
    }

    function classifySmithChatTrigger(raw, isAwake) {
        const cleaned = String(raw).trim();
        if (!cleaned) {
            return "ignore";
        }
        if (isAwake && isDeactivateSmithMessage(cleaned)) {
            return "deactivate";
        }
        if (isMessageAddressedToSmith(cleaned)) {
            return "activate";
        }
        return isAwake ? "message" : "ignore";
    }

    function parseSmithCall(raw) {
        const cleaned = String(raw).replace(/\s+/g, " ").trim();
        let stripped = cleaned.replace(
            /(^|[\s,!.?;:])(hey|selam|merhaba|alo|hi|ey|ya|lütfen|lutfen|agent|sm[iıİI]th|ajan)(?=$|[\s,!.?;:])/gi,
            " "
        );
        stripped = stripped.replace(/[,.!?;:]+/g, " ");
        stripped = stripped.replace(/\s+/g, " ").trim();
        return {
            isBareCall: Array.from(stripped).length < 2,
            remainder: stripped,
        };
    }

    function ensureEfendimPrefix(reply) {
        const clean = String(reply).replace(/\s+/g, " ").trim();
        if (!clean) {
            return "Efendim!";
        }
        if (/^efendim(?=$|[^\p{L}\p{N}_])/u.test(trLower(clean))) {
            return clean;
        }
        return "Efendim! " + clean;
    }

    function sanitizeResponse(raw) {
        if (raw === null || typeof raw !== "object" || Array.isArray(raw)) {
            return null;
        }
        const rawReply = raw.reply === undefined ? "" : String(raw.reply);
        const reply = Array.from(rawReply.replace(/\s+/g, " ").trim()).slice(0, 260).join("");
        if (!reply) {
            return null;
        }
        const outfit = raw.outfitId;
        const emote = raw.emote;
        const action = raw.action;
        const scene = raw.targetScene;
        return {
            reply: reply,
            outfitId: typeof outfit === "string" && Object.prototype.hasOwnProperty.call(OUTFIT_CATALOG, outfit) ? outfit : null,
            emote: typeof emote === "string" && VALID_EMOTES.has(emote) ? emote : null,
            action: typeof action === "string" && VALID_ACTIONS.has(action) ? action : null,
            targetScene: typeof scene === "string" && Object.prototype.hasOwnProperty.call(SCENE_CATALOG, scene) ? scene : null,
        };
    }

    function buildLocalAgentSmithReply(
        rawMessage,
        scene = "lobby",
        currentOutfitId = "classic",
        playerName = "Gezgin",
        isActivating = false
    ) {
        const lower = trLower(rawMessage);
        const parsed = parseSmithCall(rawMessage);
        const wrap = isActivating ? ensureEfendimPrefix : function (text) { return text; };

        if (isActivating && parsed.isBareCall) {
            return {
                reply: "Efendim! Seni dinliyorum, ne yapmamı istersin?",
                outfitId: null,
                emote: "👋",
                action: "wave",
                targetScene: null,
            };
        }

        let outfitId = null;
        let action = null;
        let targetScene = null;
        let emote = "😄";
        const parts = [];

        if (/(rockç[uı]|rock)/.test(lower) && !/(odasına|kulübüne|gidelim|git)/.test(lower)) {
            outfitId = "rock";
            emote = "🎸";
            parts.push("Hemen Rock Yıldızı tarzına geçtim!");
        } else if (/(hip\s*hop|rap)/.test(lower) && !/(odasına|kulübüne|gidelim|git)/.test(lower)) {
            outfitId = "hiphop";
            emote = "🎤";
            parts.push("Hip Hop Sokak tarzı hazır!");
        } else if (/(smokin|gala|defile|ş[ıi]k|tak[ıi]m)/.test(lower)) {
            outfitId = "gala";
            emote = "⭐";
            parts.push("Defile Smokinimi giydim, nasıl olmuş?");
        } else if (/(pembe|tatl[ıi]|pastel|prenses)/.test(lower)) {
            outfitId = "pastel";
            emote = "❤️";
            parts.push("Pembe Stil kombinim üstümde!");
        } else if (/(yazl[ıi]k|g[uü]neş|deniz|dondurma|yaz)/.test(lower)) {
            outfitId = "summer";
            emote = "😄";
            parts.push("Yazlık kombini kaptım, çok ferah!");
        } else if (/(k[ıi]şl[ıi]k|bere|atk[ıi]|so[gğ]uk|kar|k[ıi]ş)/.test(lower)) {
            outfitId = "winter";
            emote = "🎉";
            parts.push("Kışlık beremi ve atkımı taktım!");
        } else if (/(s[uü]per|kahraman|pelerin|hero)/.test(lower)) {
            outfitId = "hero";
            emote = "🔥";
            parts.push("Süper Ajan pelerinim hazır!");
        } else if (/(rahat|g[uü]nl[uü]k|kahve|sade)/.test(lower)) {
            outfitId = "casual";
            emote = "😄";
            parts.push("Günlük rahat kombini giydim.");
        } else if (/(oyun|arcade|gamer|spor)/.test(lower) && !/(salonu|çarşı|git)/.test(lower)) {
            outfitId = "arcade";
            emote = "🔥";
            parts.push("Oyun Salonu tarzıma geçtim!");
        } else if (/(klasik|normal|eski|ajan\s*giy)/.test(lower)) {
            outfitId = "classic";
            emote = "😎";
            parts.push("Klasik Ajan takımıma döndüm!");
        }

        if (/(gidelim|git|g[oö]t[uü]r|gezelim|odasına|kulübüne)/.test(lower)) {
            const roomRules = [
                [/rock/, "rock", "Rock Dans Kulübü’ne geçiyorum!"],
                [/hip\s*hop|rap/, "hiphop", "Hip Hop Dans Kulübü’ne geçiyorum!"],
                [/çarşı|carsi|oyun/, "carsi", "Çarşı Oyun Salonu’na gidiyorum!"],
                [/podyum|defile/, "podyum", "Defile Salonu’na geçiyorum!"],
                [/g[uü]zellik|salon|spa/, "salon", "Güzellik Salonu’na gidiyorum!"],
                [/s[uü]t\s*işlet|çiftlik|ciftlik|inek/, "sutisletmesi", "Süt İşletmesi’ne gidiyorum!"],
                [/kafe|cafe|s[uü]t/, "sutcafe", "Süt Cafe’ye geçiyorum!"],
                [/lobi|resepsiyon|ana/, "lobby", "Ana Lobi’ye geçiyorum!"],
                [/haber|dergi|edit[oö]r|kat/, "editorial", "Haber Merkezi’ne çıkıyorum!"],
                [/şehir|sehir|merkez/, "city", "Şehir Merkezi’ne gidiyorum!"],
                [/meydan|d[ıi]ş|dis|avlu/, "exterior", "Dış Meydan’a çıkıyorum!"],
            ];
            for (const [pattern, roomId, message] of roomRules) {
                if (pattern.test(lower)) {
                    targetScene = roomId;
                    parts.push(message);
                    break;
                }
            }
        }

        if (/(dans|oyna|m[uü]zik|parti|kop)/.test(lower)) {
            action = "dance";
            emote = "🕺";
            parts.push("Ritim başladı, hemen dans ediyorum!");
        } else if (/(el\s*salla|salla|selam\s*ver)/.test(lower)) {
            action = "wave";
            emote = "👋";
            parts.push("Sana kocaman el sallıyorum!");
        } else if (/(yan[ıi]ma\s*gel|buraya\s*gel|gel)/.test(lower) && !targetScene) {
            action = "come_here";
            emote = "👋";
            parts.push("Hemen yanına geliyorum!");
        } else if (/(takip|peşimden|pesimden|benimle)/.test(lower)) {
            action = "follow";
            emote = "😎";
            parts.push("Tamamdır, peşindeyim!");
        } else if (/(dolaş|dolas|gez|serbest)/.test(lower) && !targetScene) {
            action = "wander";
            emote = "😄";
            parts.push("Biraz etrafta dolaşıyorum.");
        } else if (/(dur|bekle|otur|sabit)/.test(lower)) {
            action = "stay";
            emote = "⭐";
            parts.push("Olduğum yerde bekliyorum.");
        }

        if (parts.length > 0) {
            return {
                reply: wrap(parts.join(" ")),
                outfitId: outfitId,
                emote: emote,
                action: action,
                targetScene: targetScene,
            };
        }

        if (/(nas[ıi]ls[ıi]n|naber|ne\s*haber|keyfin)/.test(lower)) {
            return {
                reply: wrap(`Harikayım ${playerName}! ${getCatalogLabel(SCENE_CATALOG, scene)} çok eğlenceli, sen nasılsın?`),
                outfitId: null,
                emote: "😄",
                action: "wave",
                targetScene: null,
            };
        }
        if (/(merhaba|selam|g[uü]nayd[ıi]n|iyi\s*akşam|iyi\s*g[uü]n|hey|slm)/.test(lower)) {
            return {
                reply: wrap(`Selam ${playerName}! Hoş geldin, nasıl yardımcı olayım?`),
                outfitId: null,
                emote: "👋",
                action: "wave",
                targetScene: null,
            };
        }
        if (/(ad[ıi]n\s*ne|kimsin|sen\s*kim)/.test(lower)) {
            return {
                reply: wrap('Ben Agent Smith! İşim bittiğinde "tamam" yazarsan dinlenmeye geçerim.'),
                outfitId: null,
                emote: "😎",
                action: null,
                targetScene: null,
            };
        }
        if (/(şaka|saka|espri|f[ıi]kra|g[uü]ld[uü]r)/.test(lower)) {
            return {
                reply: wrap("Neden ajanlar güneş gözlüğünü hiç çıkarmaz? Çünkü görevler hep çok parlak!"),
                outfitId: null,
                emote: "😄",
                action: null,
                targetScene: null,
            };
        }
        if (/(k[ıi]yafet|giysi|elbise|ne\s*giy|tarz)/.test(lower)) {
            const label = getCatalogLabel(OUTFIT_CATALOG, currentOutfitId);
            return {
                reply: wrap(`Şu an ${label} giyiyorum. İstersen "rockçı ol" ya da "smokin giy" diyebilirsin!`),
                outfitId: null,
                emote: "⭐",
                action: null,
                targetScene: null,
            };
        }
        if (/saat/.test(lower)) {
            const now = new Date();
            const clock = String(now.getHours()).padStart(2, "0") + ":" + String(now.getMinutes()).padStart(2, "0");
            return {
                reply: wrap(`Şu an saat ${clock}.`),
                outfitId: null,
                emote: "⭐",
                action: null,
                targetScene: null,
            };
        }
        if (/(neredeyiz|buras[ıi]\s*neresi|hangi\s*oda)/.test(lower)) {
            return {
                reply: wrap(`Şu an ${getCatalogLabel(SCENE_CATALOG, scene)} içindeyiz!`),
                outfitId: null,
                emote: "⭐",
                action: null,
                targetScene: null,
            };
        }
        if (/(teşekk[uü]r|sağol|sagol|eyvallah|harika|s[uü]persin|aferin)/.test(lower)) {
            return {
                reply: wrap(`Rica ederim ${playerName}! Her zaman buradayım.`),
                outfitId: null,
                emote: "❤️",
                action: null,
                targetScene: null,
            };
        }

        const snippet = Array.from(parsed.remainder).slice(0, 48).join("");
        const fallback = snippet
            ? `"${snippet}" dedin, seni dinliyorum! Başka bir şey ister misin?`
            : "Seni dinliyorum, ne yapmamı istersin?";
        return {
            reply: wrap(fallback),
            outfitId: null,
            emote: "😎",
            action: null,
            targetScene: null,
        };
    }

    class AgentSmith {
        constructor(options = {}) {
            this.scene = options.scene === undefined ? "lobby" : options.scene;
            this.outfitId = options.outfitId === undefined ? "classic" : options.outfitId;
            this.behavior = options.behavior === undefined ? "follow" : options.behavior;
            this.playerName = options.playerName === undefined ? "Gezgin" : options.playerName;
            this.stars = options.stars === undefined ? 25 : options.stars;
            this.isAwake = false;
            this.history = [];
            this.lastEngine = "local";
        }

        _applyEffects(result) {
            if (result.outfitId) {
                this.outfitId = result.outfitId;
            }
            if (result.targetScene) {
                this.scene = result.targetScene;
            }
            if (["follow", "wander", "dance", "stay"].includes(result.action)) {
                this.behavior = result.action;
            } else if (result.action === "come_here") {
                this.behavior = "follow";
            }
        }

        handleChat(message) {
            const text = String(message);
            const trigger = classifySmithChatTrigger(text, this.isAwake);
            if (trigger === "ignore") {
                return null;
            }
            if (trigger === "deactivate") {
                this.isAwake = false;
                this.lastEngine = "system";
                const farewell = "Tamam, ihtiyacın olunca 'Smith', 'Agent' veya 'Ajan' diye seslen!";
                this.history.push({ role: "user", text: text });
                this.history.push({ role: "assistant", text: farewell });
                return {
                    reply: farewell,
                    outfitId: null,
                    emote: "😎",
                    action: null,
                    targetScene: null,
                };
            }

            const isActivating = trigger === "activate";
            this.isAwake = true;
            const isBareCall = parseSmithCall(text).isBareCall;
            let result;

            if (isActivating && isBareCall) {
                result = buildLocalAgentSmithReply(text, this.scene, this.outfitId, this.playerName, true);
                this.lastEngine = "local";
            } else {
                this.lastEngine = "local";
                result = buildLocalAgentSmithReply(text, this.scene, this.outfitId, this.playerName, isActivating);
            }

            this._applyEffects(result);
            this.history.push({ role: "user", text: text });
            this.history.push({ role: "assistant", text: result.reply });
            this.history = this.history.slice(-20);
            return result;
        }
    }

    return {
        SCENE_CATALOG: SCENE_CATALOG,
        OUTFIT_CATALOG: OUTFIT_CATALOG,
        VALID_ACTIONS: VALID_ACTIONS,
        VALID_EMOTES: VALID_EMOTES,
        trLower: trLower,
        isMessageAddressedToSmith: isMessageAddressedToSmith,
        isDeactivateSmithMessage: isDeactivateSmithMessage,
        classifySmithChatTrigger: classifySmithChatTrigger,
        parseSmithCall: parseSmithCall,
        ensureEfendimPrefix: ensureEfendimPrefix,
        sanitizeResponse: sanitizeResponse,
        buildLocalAgentSmithReply: buildLocalAgentSmithReply,
        AgentSmith: AgentSmith,
    };
});
