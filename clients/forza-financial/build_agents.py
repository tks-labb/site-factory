#!/usr/bin/env python3
"""Builds sites/forza-financial/agents.html, reusing the header and footer from index.html
so both pages stay in sync.  Run:  python3 clients/forza-financial/build_agents.py"""
import re
from pathlib import Path

SITE = Path(__file__).resolve().parents[2] / "sites" / "forza-financial"
home = (SITE / "index.html").read_text()

def cut(start, end):
    a = home.index(start); b = home.index(end, a) + len(end)
    return home[a:b]

def relink(html):
    # in-page anchors on the home page become links back to it
    html = html.replace('href="#home"', 'href="index.html"')
    return re.sub(r'href="#([\w-]+)"', r'href="index.html#\1"', html)

header = relink(cut('<header class="top"', '</header>'))
header = header.replace('<a href="agents.html">Agents</a>', '<a href="agents.html" aria-current="page">Agents</a>')
footer = relink(cut('<footer>', '</footer>'))

STATES = ["Alabama","Alaska","Arizona","Arkansas","California","Colorado","Connecticut","Delaware","District of Columbia","Florida","Georgia","Hawaii","Idaho","Illinois","Indiana","Iowa","Kansas","Kentucky","Louisiana","Maine","Maryland","Massachusetts","Michigan","Minnesota","Mississippi","Missouri","Montana","Nebraska","Nevada","New Hampshire","New Jersey","New Mexico","New York","North Carolina","North Dakota","Ohio","Oklahoma","Oregon","Pennsylvania","Rhode Island","South Carolina","South Dakota","Tennessee","Texas","Utah","Vermont","Virginia","Washington","West Virginia","Wisconsin","Wyoming"]
states = "".join(f"<option>{s}</option>" for s in STATES)

def ic(path): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{path}</svg>'
PERKS = [
    (ic('<path d="M12 21s-7-4.4-9.3-9A5.3 5.3 0 0 1 12 6a5.3 5.3 0 0 1 9.3 6c-2.3 4.6-9.3 9-9.3 9z"/>'), "Work that matters", "Every policy you write protects a family when they need it most."),
    (ic('<path d="M4 19V5M4 19h16M8 15l4-4 3 3 5-6"/>'), "Focused product line", "Final expense, term life and IUL. Master three products instead of juggling twenty."),
    (ic('<path d="M3 7l9-4 9 4-9 4-9-4z"/><path d="M7 9v5c0 1.7 2.2 3 5 3s5-1.3 5-3V9"/>'), "Training & mentorship", "Learn the products, the process and the conversations from people who do it every day."),
    (ic('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'), "Flexible schedule", "Build your business around your life, full-time or part-time."),
    (ic('<path d="M12 2l3 6 6.5 1-4.7 4.6 1.1 6.4L12 17l-5.9 3 1.1-6.4L2.5 9 9 8z"/>'), "Room to grow", "A clear path from new agent to team leader as your book grows."),
    (ic('<rect x="3" y="4" width="18" height="14" rx="2"/><path d="M8 21h8M12 18v3"/>'), "Tools & support", "Your own agent portal, plus a team behind you when you need answers."),
]
perks = "".join(f'<div class="perk rv"><div class="perk-ic">{i}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in PERKS)

body = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Agents | Forza Financial</title>
<meta property="og:title" content="Get Contracted with Forza Financial">
<meta property="og:site_name" content="Forza Financial">
<meta name="description" content="Build a career protecting families with Forza Financial. We're looking for licensed life insurance agents and motivated people ready to get licensed.">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#0b0b0c">
<link rel="icon" href="assets/favicon.png" type="image/png"><link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700;800&family=Oswald:wght@700&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700&display=swap">
<link rel="stylesheet" href="assets/site.css">
<script>document.documentElement.classList.add('js');document.documentElement.dataset.theme='dark';</script>
</head>
<body class="agents-page">

{header}

<main>
<section class="hero phero" id="top-hero">
  <div class="mesh" aria-hidden="true"><i class="m1"></i><i class="m2"></i></div>
  <div class="hero-grain" aria-hidden="true"></div>
  <div class="wrap phero-in">
    <p class="eyebrow rv"><span class="dot"></span>Agents at Forza Financial</p>
    <h1 class="rv">Build a career that <span class="metal">protects families.</span></h1>
    <p class="lede rv">We're looking for driven people who want to help families get the life insurance they need, and build a business they're proud of along the way.</p>
    <div class="ctas rv">
      <a class="btn btn-red btn-lg mag" href="#apply">Get Contracted <span class="arr">→</span></a>
      <a class="btn btn-ghost btn-lg" href="compensation.html">See compensation</a>
    </div>
  </div>
</section>

<div class="marquee" aria-hidden="true"><div class="mq-track">
  <span>Now hiring</span><i>✦</i><span>Licensed agents</span><i>✦</i><span>Agents in training</span><i>✦</i><span>Final Expense · Term · IUL</span><i>✦</i><span>Flexible schedule</span><i>✦</i>
  <span>Now hiring</span><i>✦</i><span>Licensed agents</span><i>✦</i><span>Agents in training</span><i>✦</i><span>Final Expense · Term · IUL</span><i>✦</i><span>Flexible schedule</span><i>✦</i>
</div></div>

<section class="coverage">
  <div class="wrap">
    <div class="sec-head center"><p class="kicker rv">Why Forza</p><h2 class="rv">Why agents choose Forza.</h2><p class="rv">Strength is in our name. We give our agents the focus, training and support to build something lasting.</p></div>
    <div class="perks">{perks}</div>
  </div>
</section>

<section class="compare" id="roles">
  <div class="wrap">
    <div class="sec-head center"><p class="kicker rv">Open roles</p><h2 class="rv">Find your place on the team.</h2></div>
    <div class="roles">
      <article class="role rv">
        <div class="role-top"><span class="pill">Now hiring</span><span class="pill ghost">Remote / Field</span></div>
        <h3>Agent in Training</h3>
        <p>Not licensed yet? If you're driven and ready to learn, talk to us about the path to getting licensed and starting your career.</p>
        <ul><li>Willing to get your life insurance license</li><li>Eager to learn and take on a challenge</li><li>People person with a strong work ethic</li></ul>
        <div class="earn-pill"><small>Potential earnings</small><b>$4.2K–$7K</b><span>/ month</span></div>
        <a class="card-cta" href="#apply" data-role="Agent in Training (not yet licensed)">Get Contracted <span>→</span></a>
      </article>
      <article class="role rv">
        <div class="role-top"><span class="pill">Now hiring</span><span class="pill ghost">Remote / Field</span></div>
        <h3>Licensed Life Insurance Agent</h3>
        <p>Already licensed? Help families find the right final expense, term life and IUL coverage, with Forza's support behind you.</p>
        <ul><li>Active life insurance license</li><li>Strong communication and follow-through</li><li>Self-motivated and coachable</li></ul>
        <div class="earn-pill"><small>Potential earnings</small><b>$7K–$12.6K</b><span>/ month</span></div>
        <a class="card-cta" href="#apply" data-role="Licensed Life Insurance Agent">Get Contracted <span>→</span></a>
      </article>
      <article class="role rv">
        <div class="role-top"><span class="pill">Experienced</span><span class="pill ghost">Leadership</span></div>
        <h3>Team Leader</h3>
        <p>Experienced in life insurance and ready to lead? Recruit, train and grow your own team of agents with Forza.</p>
        <ul><li>Proven life insurance sales experience</li><li>Experience coaching or leading others</li><li>Active life insurance license</li></ul>
        <div class="earn-pill"><small>Potential earnings</small><b>$14K–$42K</b><span>/ month</span></div>
        <a class="card-cta" href="#apply" data-role="Team Leader">Get Contracted <span>→</span></a>
      </article>
      <article class="role feat rv">
        <div class="role-top"><span class="pill">Top tier</span><span class="pill ghost">Ownership</span></div>
        <h3>Agency Owner</h3>
        <p>Ready to build something of your own? Grow and run your own agency with the Forza Financial name, products and support behind you.</p>
        <ul><li>Proven production and leadership record</li><li>Experience building and managing a team</li><li>Active life insurance license</li></ul>
        <div class="earn-pill"><small>Potential earnings</small><b>$42K+</b><span>/ month</span></div>
        <a class="card-cta" href="#apply" data-role="Agency Owner">Get Contracted <span>→</span></a>
      </article>
    </div>
    <p class="fine-note rv">Potential earnings are examples of what agents at each level can earn and are not a guarantee. Income depends on individual effort, production, contract level and other factors.</p>
  </div>
</section>

<section class="how">
  <div class="wrap">
    <div class="sec-head center"><p class="kicker rv">Your path</p><h2 class="rv">From application to your first policy.</h2></div>
    <div class="steps four" id="steps">
      <div class="track"><i id="track-fill"></i></div>
      <div class="step rv"><span class="num">01</span><h3>Apply</h3><p>Fill out the short application below. It takes about two minutes.</p></div>
      <div class="step rv"><span class="num">02</span><h3>Interview</h3><p>Meet with our team to see if Forza is the right fit for you.</p></div>
      <div class="step rv"><span class="num">03</span><h3>Onboard &amp; train</h3><p>Get set up, get trained on our products and learn the process.</p></div>
      <div class="step rv"><span class="num">04</span><h3>Start helping families</h3><p>Begin writing policies with support from the team.</p></div>
    </div>
  </div>
</section>

<section class="faq" id="agent-faq">
  <div class="wrap faq-grid">
    <div><p class="kicker rv">Agent FAQ</p><h2 class="rv">Before you apply.</h2><p class="rv">Have another question? Mention it in your application and we'll cover it in your interview.</p><a class="btn btn-red rv" href="#apply">Get Contracted</a></div>
    <div class="acc">
      <details class="rv"><summary>Do I need a life insurance license to apply?</summary><p>No. Licensed agents can apply for our agent role, and if you're not licensed yet you can apply as an agent in training. We'll talk through the licensing path with you.</p></details>
      <details class="rv"><summary>Can I work remotely?</summary><p>Many of our agents work remotely or in the field. We'll go over how our team works during your interview.</p></details>
      <details class="rv"><summary>How are agents paid?</summary><p>Compensation details are shared during the interview process, so we can walk you through everything clearly.</p></details>
      <details class="rv"><summary>What products will I sell?</summary><p>Forza Financial focuses on life insurance only: final expense, term life and indexed universal life (IUL).</p></details>
      <details class="rv"><summary>Is this full-time or part-time?</summary><p>Both can work. Tell us what you're looking for in your application.</p></details>
    </div>
  </div>
</section>

<section class="offices" id="offices">
  <div class="wrap">
    <div class="sec-head"><p class="kicker rv">Our offices</p><h2 class="rv">Find a Forza office near you.</h2><p class="rv">Pick the office closest to you when you get contracted and the local team will reach out.</p></div>
    <ul class="office-grid rv"><li><svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>Bloomfield Hills, MI</li><li><svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>Southfield, MI</li><li><svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>Troy, MI</li><li><svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>Sterling Heights, MI</li><li><svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>Dearborn, MI</li><li><svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>Los Angeles, CA</li><li><svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>San Diego, CA</li><li><svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>New York City, NY</li><li><svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>Great Neck, NY</li><li><svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>Miami, FL</li><li><svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>Fort Lauderdale, FL</li><li><svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>Dallas, TX</li><li><svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>Scottsdale, AZ</li><li><svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>Chapel Hill, NC</li><li><svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>Chicago, IL</li><li><svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>Minneapolis, MN</li></ul>
  </div>
</section>

<section class="quote" id="apply">
  <div class="mesh" aria-hidden="true"><i class="m1"></i><i class="m3"></i></div>
  <div class="wrap quote-grid">
    <div class="quote-copy">
      <p class="kicker light rv">Get Contracted</p>
      <h2 class="rv">Ready to join Forza Financial?</h2>
      <p class="rv">Tell us about yourself and someone from our team will reach out to set up an interview.</p>
      <ul class="hero-points rv" style="flex-direction:column;gap:12px;margin-top:26px">
        <li><svg viewBox="0 0 24 24"><path d="M5 12l4.5 4.5L19 7"/></svg>Takes about two minutes</li>
        <li><svg viewBox="0 0 24 24"><path d="M5 12l4.5 4.5L19 7"/></svg>Licensed or not, we want to hear from you</li>
        <li><svg viewBox="0 0 24 24"><path d="M5 12l4.5 4.5L19 7"/></svg>16 offices across the country</li>
      </ul>
    </div>
    <form class="qform rv" id="cform" name="agent-application" method="POST" data-netlify="true" netlify-honeypot="website" novalidate>
      <input type="hidden" name="form-name" value="agent-application">
      <p hidden><label>Leave empty <input name="website"></label></p>
      <div class="cf-body">
        <p class="cf-title">Get Contracted with Us!</p>
        <label class="f"><span>Full name</span><input name="name" autocomplete="name" required></label>
        <div class="row"><label class="f"><span>Email</span><input name="email" type="email" autocomplete="email" required></label>
        <label class="f"><span>Phone</span><input name="phone" type="tel" autocomplete="tel" required></label></div>
        <div class="row"><label class="f"><span>State</span><select name="state"><option value="">Select your state</option>{states}</select></label>
        <label class="f"><span>Licensed?</span><select name="licensed"><option>Yes, I have an active life license</option><option>In progress</option><option>Not yet</option></select></label></div>
        <div class="row"><label class="f"><span>Role</span><select name="role"><option>Agent in Training (not yet licensed)</option><option>Licensed Life Insurance Agent</option><option>Team Leader</option><option>Agency Owner</option><option>Not sure</option></select></label>
        <label class="f"><span>Monthly production</span><select name="monthly-production"><option>$0–$50K</option><option>$50K–$150K</option><option>$150K–$300K</option><option>$300K–$750K</option><option>$750K–$1M</option><option>$1M+</option></select></label></div>
        <label class="f"><span>Closest office</span><select name="office" required><option value="">Choose the office closest to you</option><option>Bloomfield Hills, MI</option><option>Southfield, MI</option><option>Troy, MI</option><option>Sterling Heights, MI</option><option>Dearborn, MI</option><option>Los Angeles, CA</option><option>San Diego, CA</option><option>New York City, NY</option><option>Great Neck, NY</option><option>Miami, FL</option><option>Fort Lauderdale, FL</option><option>Dallas, TX</option><option>Scottsdale, AZ</option><option>Chapel Hill, NC</option><option>Chicago, IL</option><option>Minneapolis, MN</option></select></label>
        <label class="f"><span>Why are you interested in Forza?</span><textarea name="message" rows="3" placeholder="Tell us a little about yourself"></textarea></label>
        <label class="consent"><input type="checkbox" name="consent" value="yes"><span>I agree to be contacted by Forza Financial about this application.</span></label>
        <p class="err" id="cerr" hidden></p>
        <button class="btn btn-red btn-block" type="submit">Get Contracted</button>
      </div>
      <div class="qdone" id="cdone" hidden tabindex="-1">
        <div class="check"><svg viewBox="0 0 52 52"><circle cx="26" cy="26" r="24"/><path d="M15 27l7 7 15-15"/></svg></div>
        <h3>Application received!</h3><p>Thanks for your interest in Forza Financial. Our team will reach out soon to set up an interview.</p>
      </div>
    </form>
  </div>
</section>
</main>

{footer}

<a class="m-cta" href="#apply">Get Contracted</a>

<script src="assets/site.js" defer></script>
</body>
</html>
'''
(SITE / "agents.html").write_text(body)
print("wrote agents.html")

# ---------------------------------------------------------------- compensation.html
# Same head/header/footer as the agents page.
comp_header = relink(cut('<header class="top"', '</header>')).replace(
    '<a href="compensation.html">Compensation</a>', '<a href="compensation.html" aria-current="page">Compensation</a>')
head = body[:body.index('</head>')].replace('<title>Agents | Forza Financial</title>', '<title>Compensation | Forza Financial</title>').replace(
    'content="Get Contracted with Forza Financial"', 'content="Commissions up to 150% across all 50 carriers"').replace(
    re.search(r'<meta name="description" content="[^"]*">', body).group(0),
    '<meta name="description" content="Forza Financial agents earn commissions up to 150% across all 50 of our carriers, with 75% of first-year commission paid upfront.">')

HIGHLIGHTS = [
    (ic('<path d="M4 19V5M4 19h16M8 15l4-4 3 3 5-6"/>'), "Up to 150% commission", "Contract levels that reach up to 150%, so more of every deal ends up in your pocket."),
    (ic('<path d="M3 21h18M5 21V9l7-5 7 5v12M9 21v-6h6v6"/>'), "All 50 carriers", "That top level applies across all 50 carriers we work with, so you can put every client with the right company."),
    (ic('<rect x="2" y="6" width="20" height="13" rx="2"/><circle cx="12" cy="12.5" r="2.5"/><path d="M6 10v5M18 10v5"/>'), "Paid upfront", "75% of the first year's commission is advanced right away, with the rest paid in months 10, 11 and 12."),
]
highlights = "".join(f'<div class="perk rv"><div class="perk-ic">{i}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in HIGHLIGHTS)

comp = f'''{head}</head>
<body class="agents-page comp-page">

{comp_header}

<main>
<section class="hero phero">
  <div class="mesh" aria-hidden="true"><i class="m1"></i><i class="m2"></i></div>
  <div class="hero-grain" aria-hidden="true"></div>
  <div class="wrap phero-in">
    <p class="eyebrow rv"><span class="dot"></span>Compensation at Forza Financial</p>
    <h1 class="rv">Commissions up to <span class="metal">150%</span> across all 50 carriers.</h1>
    <p class="lede rv">Top contract levels, money upfront and a full lineup of final expense, term life and IUL carriers behind you.</p>
    <div class="ctas rv">
      <a class="btn btn-red btn-lg mag" href="agents.html#apply">Get Contracted <span class="arr">→</span></a>
      <a class="btn btn-ghost btn-lg" href="carriers.html">See our carriers</a>
    </div>
    <div class="comp-stats rv">
      <div><b>150%</b><span>Commission, up to</span></div>
      <div><b>50</b><span>Carriers</span></div>
      <div><b>75%</b><span>Advanced upfront</span></div>
    </div>
  </div>
</section>

<div class="marquee" aria-hidden="true"><div class="mq-track">
  <span>Up to 150% commission</span><i>✦</i><span>All 50 carriers</span><i>✦</i><span>75% advanced upfront</span><i>✦</i><span>Final Expense · Term · IUL</span><i>✦</i>
  <span>Up to 150% commission</span><i>✦</i><span>All 50 carriers</span><i>✦</i><span>75% advanced upfront</span><i>✦</i><span>Final Expense · Term · IUL</span><i>✦</i>
</div></div>

<section class="coverage">
  <div class="wrap">
    <div class="sec-head center"><p class="kicker rv">How you get paid</p><h2 class="rv">Get paid what you're worth.</h2><p class="rv">One simple promise: commissions up to 150%, on every carrier we offer.</p></div>
    <div class="perks three">{highlights}</div>
  </div>
</section>


<section class="comp-cta">
  <div class="wrap">
    <div class="comp-cta-in rv">
      <h2>Ready for up to 150%?</h2>
      <p>Get contracted with Forza Financial and start writing with all 50 carriers.</p>
      <a class="btn btn-red btn-lg mag" href="agents.html#apply">Get Contracted <span class="arr">→</span></a>
    </div>
    <p class="fine-note rv">Commission levels vary by carrier, product, state and contract level. "Up to 150%" is the highest contract level available and is not guaranteed for every agent. Advances are subject to chargeback if a policy lapses or is cancelled.</p>
  </div>
</section>
</main>

{footer}

<a class="m-cta" href="agents.html#apply">Get Contracted</a>

<script src="assets/site.js" defer></script>
</body>
</html>
'''
(SITE / "compensation.html").write_text(comp)
print("wrote compensation.html")

# ---------------------------------------------------------------- carriers.html (+ home logo strip)
CARRIERS = [("aetna","Aetna"),("aflac","Aflac"),("american-amicable","American Amicable Group"),("americo","Americo"),("athene","Athene"),
    ("corebridge","Corebridge Financial"),("ethos","Ethos"),("fg","F&amp;G Annuities &amp; Life"),("foresters","Foresters Financial"),("global-atlantic","Global Atlantic Financial Group"),
    ("liberty-bankers","Liberty Bankers Insurance Group"),("lincoln","Lincoln Financial Group"),("mutual-of-omaha","Mutual of Omaha"),("royal-neighbors","Royal Neighbors of America"),("north-american","North American Company"),
    ("transamerica","Transamerica"),("united-home-life","United Home Life Insurance Company"),("american-national","American National"),("national-life","National Life Group"),("nassau","Nassau"),("columbus-life","Columbus Life Insurance Company")]
logo = lambda f, n: f'<img src="assets/carriers/{f}.webp" alt="{n}" decoding="async">'
cards = "".join(f'<li class="carrier rv">{logo(f, n)}</li>' for f, n in CARRIERS)
car_header = relink(cut('<header class="top"', '</header>')).replace(
    '<a href="carriers.html">Carriers</a>', '<a href="carriers.html" aria-current="page">Carriers</a>')
car_head = body[:body.index('</head>')].replace('<title>Agents | Forza Financial</title>', '<title>Carriers | Forza Financial</title>').replace(
    'content="Get Contracted with Forza Financial"', 'content="Our Carriers | Forza Financial"').replace(
    re.search(r'<meta name="description" content="[^"]*">', body).group(0),
    '<meta name="description" content="Forza Financial works with top-rated life insurance carriers including Mutual of Omaha, Aetna, Americo, Transamerica, Lincoln Financial and more.">')
carriers_page = f'''{car_head}</head>
<body class="agents-page carriers-page">

{car_header}

<main>
<section class="hero phero">
  <div class="mesh" aria-hidden="true"><i class="m1"></i><i class="m2"></i></div>
  <div class="hero-grain" aria-hidden="true"></div>
  <div class="wrap phero-in">
    <p class="eyebrow rv"><span class="dot"></span>Our carriers</p>
    <h1 class="rv">Backed by <span class="metal">top-rated</span> carriers.</h1>
    <p class="lede rv">We shop the companies families already trust to find the right final expense, term life and IUL coverage, and our agents get to write with all of them.</p>
    <div class="ctas rv">
      <a class="btn btn-red btn-lg mag" href="index.html#quote">Get My Free Quote <span class="arr">→</span></a>
      <a class="btn btn-ghost btn-lg" href="agents.html#apply">Get Contracted</a>
    </div>
  </div>
</section>

<section class="carriers-sec">
  <div class="wrap">
    <div class="sec-head center"><p class="kicker rv">Carrier partners</p><h2 class="rv">The companies behind your coverage.</h2></div>
    <ul class="carrier-grid">{cards}</ul>
    <p class="fine-note rv">Products, rates and availability vary by carrier and state. Logos are trademarks of their respective owners and do not imply endorsement.</p>
  </div>
</section>

<section class="comp-cta">
  <div class="wrap">
    <div class="comp-cta-in rv">
      <h2>Write with all of them.</h2>
      <p>Forza agents earn commissions up to 150% across our carriers.</p>
      <a class="btn btn-red btn-lg mag" href="compensation.html">See compensation <span class="arr">→</span></a>
    </div>
  </div>
</section>
</main>

{footer}

<a class="m-cta" href="index.html#quote">Get My Free Quote</a>

<script src="assets/site.js" defer></script>
</body>
</html>
'''
(SITE / "carriers.html").write_text(carriers_page)
print("wrote carriers.html")

# Home page: logo strip after the "Who we are" section (between the markers below)
strip_logos = "".join(logo(f, n) for f, n in CARRIERS)
strip = f'''<!-- carriers-strip -->
<section class="carrier-strip" aria-label="Our carriers">
  <div class="wrap cs-head"><p class="kicker rv">Our carriers</p><a class="cs-link rv" href="carriers.html">See all carriers <span>→</span></a></div>
  <div class="cs-marquee"><div class="cs-track">{strip_logos}<span aria-hidden="true" class="cs-dup">{strip_logos.replace('alt="', 'alt="" data-n="')}</span></div></div>
</section>
<!-- /carriers-strip -->'''
home_now = (SITE / "index.html").read_text()
if '<!-- carriers-strip -->' in home_now:
    home_now = re.sub(r'<!-- carriers-strip -->.*?<!-- /carriers-strip -->', lambda m: strip, home_now, flags=re.S)
else:
    m = re.search(r'(<section[^>]*id="about".*?</section>\n)', home_now, re.S)
    home_now = home_now[:m.end()] + '\n' + strip + '\n' + home_now[m.end():]
(SITE / "index.html").write_text(home_now)
print("updated home carrier strip")
