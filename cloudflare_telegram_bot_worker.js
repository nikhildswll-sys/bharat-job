/**
 * RozgarOne Official Telegram Interactive Chatbot
 * Hosted 24/7 on Cloudflare Workers (100% Free)
 * Powered by Live RozgarOne API & Data
 */

const BOT_TOKEN = "8436024834:AAEcIv31LaCxAPEqAMRHxMKQ6gSiF0ZhfY4";
const TELEGRAM_API = `https://api.telegram.org/bot${BOT_TOKEN}`;
const WEBSITE_URL = "https://rozgarone.online";

export default {
  async fetch(request, env, ctx) {
    if (request.method !== "POST") {
      return new Response("RozgarOne Telegram Bot Worker is Running Active 24/7!", { status: 200 });
    }

    try {
      const update = await request.json();

      // Handle button clicks (callback queries)
      if (update.callback_query) {
        await handleCallbackQuery(update.callback_query);
        return new Response("OK", { status: 200 });
      }

      // Handle incoming text messages
      if (update.message && update.message.text) {
        await handleMessage(update.message);
        return new Response("OK", { status: 200 });
      }

      return new Response("OK", { status: 200 });
    } catch (err) {
      console.error("Error processing update:", err);
      return new Response("OK", { status: 200 });
    }
  }
};

/**
 * Fetch live jobs from RozgarOne
 */
async function getLiveJobs() {
  try {
    const res = await fetch(`${WEBSITE_URL}/home_data.js?v=${Date.now()}`);
    const text = await res.text();
    const match = text.match(/window\.BHARAT_HOME_JOBS\s*=\s*(\[.*?\]);/s);
    if (match && match[1]) {
      return JSON.parse(match[1]);
    }
  } catch (e) {
    console.error("Error fetching live jobs:", e);
  }
  return [];
}

/**
 * Handle incoming user chat messages
 */
async function handleMessage(message) {
  const chatId = message.chat.id;
  const text = message.text.trim();
  const userName = message.from.first_name || "Aspirant";

  if (text.startsWith("/start") || text.toLowerCase() === "hi" || text.toLowerCase() === "hello") {
    const welcomeText = `👋 *Namaste ${userName}!*\n\n` +
      `🎯 *Welcome to RozgarOne Official Bot*\n` +
      `Bharat ki sabhi Latest Sarkari Naukri, Admit Cards aur Results ki sabse tez aur asali jankari.\n\n` +
      `👇 *Niche diye gaye buttons se direct dekhein:*`;

    const keyboard = {
      inline_keyboard: [
        [
          { text: "💼 Latest Jobs (Nayi Bharti)", callback_data: "cmd_jobs" },
          { text: "🎫 Admit Cards", callback_data: "cmd_admit" }
        ],
        [
          { text: "🏆 Exam Results", callback_data: "cmd_results" },
          { text: "🛠️ Form Filling Tools", callback_data: "cmd_tools" }
        ],
        [
          { text: "🌐 Open RozgarOne.online", url: WEBSITE_URL },
          { text: "📢 Join Updates Channel", url: "https://t.me/rozgarone" }
        ]
      ]
    };

    await sendTelegram("sendMessage", {
      chat_id: chatId,
      text: welcomeText,
      parse_mode: "Markdown",
      reply_markup: keyboard
    });
    return;
  }

  if (text.startsWith("/jobs") || text.toLowerCase() === "jobs") {
    await sendCategoryList(chatId, "latest_jobs", "💼 *Top Latest Government Jobs*");
    return;
  }

  if (text.startsWith("/admit") || text.toLowerCase() === "admit") {
    await sendCategoryList(chatId, "admit_cards", "🎫 *Active Exam Admit Cards & City Details*");
    return;
  }

  if (text.startsWith("/results") || text.toLowerCase() === "results") {
    await sendCategoryList(chatId, "results", "🏆 *Recently Declared Results & Scorecards*");
    return;
  }

  // Smart Search for any query (e.g. "SSC", "Railway", "Police", "BPSC", "Teacher")
  await handleSearch(chatId, text);
}

/**
 * Handle button clicks
 */
async function handleCallbackQuery(cb) {
  const chatId = cb.message.chat.id;
  const data = cb.data;

  // Answer callback immediately to remove loading clock
  await sendTelegram("answerCallbackQuery", { callback_query_id: cb.id });

  if (data === "cmd_jobs") {
    await sendCategoryList(chatId, "latest_jobs", "💼 *Top Latest Government Jobs*");
  } else if (data === "cmd_admit") {
    await sendCategoryList(chatId, "admit_cards", "🎫 *Active Exam Admit Cards & City Details*");
  } else if (data === "cmd_results") {
    await sendCategoryList(chatId, "results", "🏆 *Recently Declared Results & Scorecards*");
  } else if (data === "cmd_tools") {
    const toolsText = `🛠️ *RozgarOne Free Exam Utilities & Tools*\n\n` +
      `1️⃣ *Passport Photo Resizer* (20KB - 50KB Strictly for SSC, UPSC & RRB)\n` +
      `2️⃣ *Name & Date on Photo Maker* (Free Govt Exam Format)\n` +
      `3️⃣ *Signature Resizer* (10KB - 20KB)\n` +
      `4️⃣ *Govt Exam Age Calculator*\n\n` +
      `👉 *Free tools use karne ke liye website open karein:*`;

    const keyboard = {
      inline_keyboard: [
        [{ text: "🚀 Open Photo & Signature Tools", url: `${WEBSITE_URL}/tools.html` }],
        [{ text: "🔙 Main Menu", callback_data: "cmd_menu" }]
      ]
    };

    await sendTelegram("sendMessage", {
      chat_id: chatId,
      text: toolsText,
      parse_mode: "Markdown",
      reply_markup: keyboard
    });
  } else if (data === "cmd_menu") {
    const menuText = `👇 *Apna option select karein ya kisi bhi exam ka naam type karke bhejein (jaise SSC, Railway, Police):*`;
    const keyboard = {
      inline_keyboard: [
        [
          { text: "💼 Latest Jobs", callback_data: "cmd_jobs" },
          { text: "🎫 Admit Cards", callback_data: "cmd_admit" }
        ],
        [
          { text: "🏆 Exam Results", callback_data: "cmd_results" },
          { text: "🛠️ Form Filling Tools", callback_data: "cmd_tools" }
        ],
        [
          { text: "🌐 Open RozgarOne.online", url: WEBSITE_URL }
        ]
      ]
    };
    await sendTelegram("sendMessage", {
      chat_id: chatId,
      text: menuText,
      parse_mode: "Markdown",
      reply_markup: keyboard
    });
  }
}

/**
 * Send top 5 items for a category
 */
async function sendCategoryList(chatId, category, heading) {
  const jobs = await getLiveJobs();
  const filtered = jobs.filter(j => {
    const cat = (j.category_id || j.cat || "").toLowerCase();
    const title = (j.title || "").toLowerCase();
    if (category === "admit_cards") {
      return cat === "admit_cards" || title.includes("admit card") || title.includes("exam city");
    } else if (category === "results") {
      return cat === "results" || title.includes("result") || title.includes("scorecard") || title.includes("marks");
    } else {
      return cat !== "admit_cards" && cat !== "results" && !title.includes("admit card") && !title.includes("result");
    }
  }).slice(0, 5);

  if (filtered.length === 0) {
    await sendTelegram("sendMessage", {
      chat_id: chatId,
      text: `${heading}\n\nAbhi naye notices refresh ho rahe hain. Direct website par check karein:`,
      parse_mode: "Markdown",
      reply_markup: {
        inline_keyboard: [[{ text: "🌐 Check on RozgarOne.online", url: WEBSITE_URL }]]
      }
    });
    return;
  }

  let text = `${heading}\n\n`;
  const buttons = [];

  filtered.forEach((item, idx) => {
    const slug = item.slug || item.id;
    const postUrl = `${WEBSITE_URL}/posts/${slug}.html`;
    text += `${idx + 1}️⃣ *${item.title}*\n` +
      `🔗 [View Details & Apply](${postUrl})\n\n`;

    buttons.push([
      { text: `👉 ${idx + 1}. ${item.title.slice(0, 32)}...`, url: postUrl }
    ]);
  });

  buttons.push([
    { text: "🌐 View All 4,500+ on Website", url: WEBSITE_URL },
    { text: "🔙 Main Menu", callback_data: "cmd_menu" }
  ]);

  await sendTelegram("sendMessage", {
    chat_id: chatId,
    text: text,
    parse_mode: "Markdown",
    disable_web_page_preview: true,
    reply_markup: { inline_keyboard: buttons }
  });
}

/**
 * Smart Search
 */
async function handleSearch(chatId, query) {
  const jobs = await getLiveJobs();
  const q = query.toLowerCase().trim();

  const matches = jobs.filter(j => {
    const title = (j.title || "").toLowerCase();
    const org = (j.organization || j.org || "").toLowerCase();
    const cat = (j.category_id || j.cat || "").toLowerCase();
    return title.includes(q) || org.includes(q) || cat.includes(q);
  }).slice(0, 5);

  if (matches.length === 0) {
    const noMatchText = `🔍 *Search:* "${query}"\n\n` +
      `Koi direct match nahi mila. Aap in popular categories mein check kar sakte hain:`;
    const keyboard = {
      inline_keyboard: [
        [
          { text: "💼 Latest Jobs", callback_data: "cmd_jobs" },
          { text: "🎫 Admit Cards", callback_data: "cmd_admit" }
        ],
        [
          { text: "🔍 Search on Website", url: `${WEBSITE_URL}/#allJobsExplorerSection` },
          { text: "🔙 Main Menu", callback_data: "cmd_menu" }
        ]
      ]
    };
    await sendTelegram("sendMessage", {
      chat_id: chatId,
      text: noMatchText,
      parse_mode: "Markdown",
      reply_markup: keyboard
    });
    return;
  }

  let text = `🔍 *Search Results for "${query}":*\n\n`;
  const buttons = [];

  matches.forEach((item, idx) => {
    const slug = item.slug || item.id;
    const postUrl = `${WEBSITE_URL}/posts/${slug}.html`;
    text += `${idx + 1}️⃣ *${item.title}*\n` +
      `🔗 [Open Link](${postUrl})\n\n`;

    buttons.push([
      { text: `👉 ${item.title.slice(0, 32)}...`, url: postUrl }
    ]);
  });

  buttons.push([
    { text: "🌐 Search All 4,500+ on Website", url: `${WEBSITE_URL}/#allJobsExplorerSection` },
    { text: "🔙 Main Menu", callback_data: "cmd_menu" }
  ]);

  await sendTelegram("sendMessage", {
    chat_id: chatId,
    text: text,
    parse_mode: "Markdown",
    disable_web_page_preview: true,
    reply_markup: { inline_keyboard: buttons }
  });
}

/**
 * Helper to call Telegram Bot API
 */
async function sendTelegram(method, payload) {
  try {
    const res = await fetch(`${TELEGRAM_API}/${method}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });
    return await res.json();
  } catch (err) {
    console.error(`Telegram API error on ${method}:`, err);
  }
}
