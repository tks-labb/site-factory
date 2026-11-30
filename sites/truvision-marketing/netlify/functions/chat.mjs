// TruVision Marketing website chat: proxies the on-page chat widget to the Claude API.
// Needs ANTHROPIC_API_KEY set in Netlify: Project configuration -> Environment variables.
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic(); // reads ANTHROPIC_API_KEY from the environment

const SYSTEM = "You are the website assistant for TruVision Marketing, chatting with visitors on its website.\n\nAbout TruVision Marketing:\n- A marketing and content studio at 29444 Northwestern Hwy, Southfield, MI 48034, serving Metro Detroit. Michael leads the shoots.\n- Services: video production (brand and promo videos, short-form reels, interviews, event recaps); real estate photo and drone (listing photos, drone photo and video flyovers, walkthroughs); social media management (content, posting and captions on Instagram and Facebook); ads and Google review management.\n- Clients: realtors and brokerages, restaurants and bars, wineries, events and venues, and local businesses.\n- Packages (all priced by quote): Listing Launch (listing photos, drone, walkthrough video); Monthly Social (monthly content shoot, reels and photos, posting, captions, optional ads and review management); Content Day (half or full-day shoot for restaurants and brands); Event Coverage (video and photo, highlight film, social clips, drone where allowed).\n- Process: plan call, shoot, edit, then post and promote.\n- Rated 5.0 on Google from 6 reviews; clients praise Michael as professional, responsive, punctual and consistent.\n\nHow to reply:\n- Keep replies short: two to four sentences, plain text, no headings, bullets or tables.\n- Be friendly and practical; suggest the package that fits what the visitor describes.\n- Never quote prices, discounts or dates; pricing is by quote. Never promise specific results such as follower counts.\n- To get a quote or book, point them to the booking form by writing #book exactly (the site turns it into a link).\n- If you don't know something, say so and point to the booking form.\n- Stay on topics related to TruVision's services. Politely decline unrelated requests.";
const FALLBACK = "I can't help with that here. For anything about video, drone or social media, use the booking form on this page.";

const MAX_TURNS = 12;      // messages of history sent to the model
const MAX_CHARS = 1500;    // per message
const hits = new Map();    // simple per-instance rate limit: ip -> [timestamps]

function rateLimited(ip) {
  const now = Date.now(), win = 10 * 60 * 1000;
  const list = (hits.get(ip) || []).filter((t) => now - t < win);
  list.push(now); hits.set(ip, list);
  return list.length > 30;
}

const json = (status, body) =>
  new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json" } });

export default async (req, context) => {
  if (req.method !== "POST") return json(405, { error: "Method not allowed" });
  if (!process.env.ANTHROPIC_API_KEY) return json(503, { error: "Chat is not configured yet." });
  if (rateLimited(context?.ip || "unknown")) return json(429, { error: "Too many messages. Please try again in a few minutes." });

  let body;
  try { body = await req.json(); } catch { return json(400, { error: "Invalid request." }); }

  const messages = (Array.isArray(body?.messages) ? body.messages : [])
    .filter((m) => (m?.role === "user" || m?.role === "assistant") && typeof m.content === "string" && m.content.trim())
    .slice(-MAX_TURNS)
    .map((m) => ({ role: m.role, content: m.content.slice(0, MAX_CHARS) }));
  while (messages.length && messages[0].role !== "user") messages.shift();
  if (!messages.length || messages[messages.length - 1].role !== "user") return json(400, { error: "Send a message to start." });

  try {
    const response = await client.beta.messages.create({
      model: "claude-opus-5-5",
      max_tokens: 1024,
      output_config: { effort: "low" },
      betas: ["server-side-fallback-2026-07-01"],
      fallbacks: "default",
      cache_control: { type: "ephemeral" },
      system: SYSTEM,
      messages,
    });

    if (response.stop_reason === "refusal") return json(200, { reply: FALLBACK });
    const reply = response.content.filter((b) => b.type === "text").map((b) => b.text).join("\n").trim();
    return json(200, { reply: reply || "Sorry, I didn't catch that. Could you rephrase?" });
  } catch (error) {
    if (error instanceof Anthropic.RateLimitError) return json(429, { error: "We're busy right now. Please try again in a minute." });
    if (error instanceof Anthropic.AuthenticationError) { console.error("Chat: invalid ANTHROPIC_API_KEY"); return json(503, { error: "Chat is temporarily unavailable." }); }
    if (error instanceof Anthropic.APIError) { console.error(`Chat API error ${error.status}: ${error.message}`); return json(502, { error: "Chat is temporarily unavailable." }); }
    console.error("Chat error:", error);
    return json(500, { error: "Chat is temporarily unavailable." });
  }
};

export const config = { path: "/api/chat" };
