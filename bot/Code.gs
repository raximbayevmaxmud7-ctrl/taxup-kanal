/**
 * TaxUp yordam boti (@Taxupuz_bot) — Google Apps Script, bepul.
 *
 * Nima qiladi:
 *  - Botga kimdir yozsa, unga avtomatik javob yuboradi.
 *  - Xabarni (matn, rasm, fayl, ovozli xabar) adminga yetkazadi.
 *  - Admin o'sha xabarga "Javob berish" (reply) qilsa, javob mijozga boradi.
 *
 * Sozlash (Loyiha sozlamalari → Skript xususiyatlari):
 *  BOT_TOKEN  — @BotFather bergan token
 *  ADMIN_CODE — o'zingiz o'ylab topgan maxfiy so'z (masalan: taxup2026)
 */

var AUTO_REPLY =
  "Assalomu alaykum! 👋\n\n" +
  "Xabaringiz qabul qilindi. Mutaxassisimiz tez orada javob beradi.\n\n" +
  "Shoshilinch bo'lsa: 📞 +998 94 116 16 17, +998 99 967 55 77\n" +
  "📌 Kanal: @TaxUp_uz";

var REPO_RAW = "https://raw.githubusercontent.com/raximbayevmaxmud7-ctrl/taxup-kanal/main/posts/";

/** Post raqami (masalan 2026-12-01-8) bo'yicha mavzu sarlavhasini topadi. */
function topicFor_(postId) {
  try {
    if (!/^\d{4}-\d{2}-\d{2}-\d+$/.test(postId)) return "";
    var res = UrlFetchApp.fetch(REPO_RAW + postId.slice(0, 10) + ".json", { muteHttpExceptions: true });
    if (res.getResponseCode() !== 200) return "";
    var posts = JSON.parse(res.getContentText());
    for (var i = 0; i < posts.length; i++) {
      if (posts[i].id === postId) {
        var t = posts[i].text || posts[i].question || "";
        var m = t.match(/\*\*(.+?)\*\*/);
        return (m ? m[1] : t.split("\n")[0]).replace(/^[^A-Za-z0-9'ʻʼ]+/, "").trim();
      }
    }
  } catch (e) { console.error(e); }
  return "";
}

function props_() {
  return PropertiesService.getScriptProperties();
}

function tg_(method, payload) {
  var token = props_().getProperty("BOT_TOKEN");
  var res = UrlFetchApp.fetch("https://api.telegram.org/bot" + token + "/" + method, {
    method: "post",
    contentType: "application/json",
    payload: JSON.stringify(payload),
    muteHttpExceptions: true
  });
  return JSON.parse(res.getContentText());
}

function ok_() {
  // HtmlService 200 qaytaradi (ContentService 302 qaytarib, Telegram qayta yuborishi mumkin).
  return HtmlService.createHtmlOutput("ok");
}

function doPost(e) {
  try {
    var update = JSON.parse(e.postData.contents);

    // Telegram bir xil yangilanishni qayta yuborsa, ikki marta ishlamaslik uchun.
    var cache = CacheService.getScriptCache();
    var key = "u" + update.update_id;
    if (cache.get(key)) return ok_();
    cache.put(key, "1", 21600);

    var msg = update.message;
    if (!msg || !msg.chat || msg.chat.type !== "private") return ok_();

    var p = props_();
    var adminId = p.getProperty("ADMIN_CHAT_ID");
    var text = msg.text || "";
    var chatId = msg.chat.id;

    // 1) Adminni ro'yxatga olish: /admin <maxfiy so'z>
    if (text.indexOf("/admin") === 0) {
      var code = text.replace("/admin", "").trim();
      if (code && code === p.getProperty("ADMIN_CODE")) {
        p.setProperty("ADMIN_CHAT_ID", String(chatId));
        tg_("sendMessage", { chat_id: chatId, text: "✅ Siz admin sifatida ro'yxatga olindingiz. Mijozlar xabarlari shu yerga keladi." });
      } else {
        tg_("sendMessage", { chat_id: chatId, text: "❌ Kod noto'g'ri." });
      }
      return ok_();
    }

    // 2) Admin mijoz xabariga javob (reply) qildi → javobni mijozga yuborish
    if (adminId && String(chatId) === adminId) {
      var r = msg.reply_to_message;
      var src = r ? (r.text || r.caption || "") : "";
      var m = src.match(/#id(\d+)/);
      if (!m) {
        tg_("sendMessage", { chat_id: chatId, text: "ℹ️ Mijozga javob berish uchun uning xabari ustidagi sarlavhaga (👤 ... #id...) \"Javob berish\" (reply) qiling." });
        return ok_();
      }
      var sent = tg_("copyMessage", { chat_id: Number(m[1]), from_chat_id: chatId, message_id: msg.message_id });
      tg_("sendMessage", {
        chat_id: chatId,
        reply_to_message_id: msg.message_id,
        text: sent.ok ? "✅ Javob yuborildi." : "❌ Yuborilmadi: " + (sent.description || "")
      });
      return ok_();
    }

    // 3) Mijoz yozdi → avtomatik javob + adminga yetkazish
    var u = msg.from || {};
    var who = [u.first_name, u.last_name].filter(Boolean).join(" ") + (u.username ? " (@" + u.username + ")" : "");
    var topicKey = "topic" + chatId;

    if (text.indexOf("/start") === 0) {
      var payload = text.replace("/start", "").trim();
      var topic = payload ? topicFor_(payload) : "";
      if (topic) cache.put(topicKey, topic, 86400);
      tg_("sendMessage", {
        chat_id: chatId,
        text: "Assalomu alaykum! 👋\n\n" +
          (topic ? "Siz «" + topic + "» mavzusi bo'yicha murojaat qilyapsiz.\n\n" : "") +
          "✍️ Savolingizni shu yerga yozing — mutaxassisimiz javob beradi.\n\n" +
          "Shoshilinch bo'lsa: 📞 +998 94 116 16 17, +998 99 967 55 77\n📌 Kanal: @TaxUp_uz"
      });
      cache.put("seen" + chatId, "1", 21600);
      if (adminId) {
        tg_("sendMessage", { chat_id: Number(adminId),
          text: "🆕 Yangi murojaat: " + who + "  #id" + chatId +
            (topic ? "\n📌 Mavzu: " + topic : "\n📌 Mavzu: ko'rsatilmagan (botni to'g'ridan-to'g'ri ochdi)") +
            "\nℹ️ Savolini yozishini kuting. Shu xabarga reply qilib o'zingiz ham yozishingiz mumkin." });
      }
      return ok_();
    }

    var firstKey = "seen" + chatId;
    if (!cache.get(firstKey)) {
      tg_("sendMessage", { chat_id: chatId, text: AUTO_REPLY });
      cache.put(firstKey, "1", 21600); // 6 soatda bir marta avtomatik javob
    }

    if (adminId) {
      var savedTopic = cache.get(topicKey);
      var header = "👤 " + who + "  #id" + chatId +
        (savedTopic ? "\n📌 Mavzu: " + savedTopic : "") +
        "\n↩️ Javob berish uchun shu xabarga reply qiling.";
      tg_("sendMessage", { chat_id: Number(adminId), text: header });
      tg_("copyMessage", { chat_id: Number(adminId), from_chat_id: chatId, message_id: msg.message_id });
    }
  } catch (err) {
    console.error(err);
  }
  return ok_();
}

function doGet() {
  return HtmlService.createHtmlOutput("TaxUp bot ishlayapti ✅");
}

/** Joylashtirish (Deploy) dan keyin BIR MARTA ishga tushiring. */
function setupWebhook() {
  // WEBAPP_URL xususiyati berilgan bo'lsa, o'sha ishlatiladi (Deploy oynasidagi ".../exec" havola).
  var url = props_().getProperty("WEBAPP_URL") || ScriptApp.getService().getUrl();
  if (url && url.indexOf("/dev") > -1) url = url.replace(/\/dev$/, "/exec");
  if (!url) throw new Error("Avval Deploy → New deployment → Web app qiling.");
  var r = tg_("setWebhook", { url: url, allowed_updates: ["message"], drop_pending_updates: true });
  console.log(r.ok ? "✅ Webhook o'rnatildi: " + url : "❌ Xato: " + JSON.stringify(r));
}

/** Holatni tekshirish uchun. */
function checkWebhook() {
  console.log(JSON.stringify(tg_("getWebhookInfo", {}), null, 2));
}
