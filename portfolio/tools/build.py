#!/usr/bin/env python3
"""Generates js/data.js and projects/*.html from the data below.
Run from the portfolio folder:  python3 tools/build.py
Edit the PROJECTS list to change copy, then re-run."""
import subprocess, json, html, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PROJECTS = [
  dict(
    slug="picnic-foods", n="01", name="Picnic Foods",
    title="Malaysia Market Entry and Promotion Strategy",
    kicker="International Marketing Plan",
    duration="3 months", type="Team project · RMIT WIL", sector="F&B · Dairy",
    client="A premier Australian F&B brand launching Sahara yogurt and dairy products in Malaysia.",
    short="Taking Sahara yogurt to Malaysia: segments, pricing, promotion and a six-activity rollout.",
    colors=dict(bg="#E3C3B0", ink="#16171A", accent="#F2E4DA", alt="#16171A", paper="#FFFFFF"),
    stats=[("2", "target audiences"), ("6", "brands benchmarked"), ("6", "promo activities"), ("Mar–Aug", "campaign rollout")],
    tags=["Porter's Five Forces", "Perceptual map", "Personas", "Pricing strategy", "Influencer campaigns", "Distribution"],
    quote="#MySaharaSnack",
    points=[
      "Segmented the Malaysian market into two audiences, Active City Millennials and Multicultural Family Shoppers, with personas, a six-brand competitor analysis, Porter's Five Forces, and a perceptual map to position Sahara against Chobani and Bright Cow.",
      "Recommended the product range and compliance plan: lactose-free, low-sugar, and high-protein variants, pack formats by segment, a limited-edition Rose Milk flavour for Ramadan, halal certification, bilingual labelling, and eco-friendly packaging.",
      "Developed a hybrid pricing strategy (skimming on family tubs, penetration on single-serve packs) with recommended retail prices tested against each segment's affordability.",
      "Designed segment-specific promotion: influencer-led social campaigns (including the #MySaharaSnack hashtag with a discount code), recipe-app creator collaborations, in-app fitness ads, and sampling at Ramadan bazaars, gyms, and marathons, with mockups for each.",
      "Built a March–August campaign rollout timeline coordinating six promotional activities, and planned distribution through cold-chain logistics, modern retail, and e-commerce (Shopee, Lazada, GrabMart).",
    ],
  ),
  dict(
    slug="seafolly", n="02", name="Seafolly",
    title="Sustainability-led Marketing Pitch and Content Strategy",
    kicker="Ocean to Outfit",
    duration="3 weeks", type="Team project · RMIT WIL", sector="Fashion · Swimwear",
    client="A leading Australian swimwear brand looking to use sustainability to strengthen its brand marketing.",
    short="“Ocean to Outfit”: a storytelling campaign and circular-fashion hub for a swimwear brand.",
    colors=dict(bg="#C4D3E0", ink="#16171A", accent="#E4ECF3", alt="#16171A", paper="#FFFFFF"),
    stats=[("$16.2B", "market by 2032"), ("20+", "consumers surveyed"), ("3x", "projected UGC"), ("+40%", "repeat purchases")],
    tags=["Consumer research", "Storytelling", "TikTok & Instagram", "Circular fashion", "CSR", "Persona"],
    quote="Track My Suit",
    points=[
      "Researched market trends (a $7.8 billion market in 2022, projected to reach $16.2 billion by 2032) and surveyed 20+ consumers to build a consumer persona and identify purchase drivers.",
      "Developed the “Ocean to Outfit” storytelling campaign, including “The Ocean Diaries”, a monthly TikTok and Instagram video series (first-person diver clips, designer interviews, customer stories), plus an eco-reveal unboxing story card and a “Track My Suit” QR product journey.",
      "Designed “The Conscious Closet”, a digital circular-fashion hub with gamified rewards and a take-back program, along with CSR initiatives to build trust and loyalty.",
      "Projected outcomes including 3x user-generated content, 30–50% higher social engagement, and a 40% increase in repeat purchases.",
    ],
  ),
  dict(
    slug="subko-coffee", n="03", name="Subko Coffee",
    title="B2B Marketing and Growth Strategy",
    kicker="Co-created Coffee Experiences",
    duration="3 weeks", type="Team project · RMIT WIL", sector="Specialty coffee · B2B",
    client="Subko Coffee (India), a specialty coffee roaster targeting boutique hotels and fine-dining restaurants.",
    short="Repositioning a specialty roaster for boutique hospitality, with a AUD 97k one-year plan.",
    colors=dict(bg="#D8C2A4", ink="#16171A", accent="#EFE4D3", alt="#16171A", paper="#FFFFFF"),
    stats=[("10", "hospitality contracts"), ("+25%", "B2B revenue goal"), ("AUD 97k", "one-year budget"), ("30%", "awareness lift goal")],
    tags=["SWOT", "Ansoff Matrix", "Porter's Generic Strategies", "Balanced scorecard", "B2B pricing", "IMC"],
    quote="Subko Signature Series",
    points=[
      "Analysed Subko's communications across awareness, sales, and delivery stages (website, social media, newsletters, events, LinkedIn) and benchmarked them against Café Coffee Day and Third Wave Coffee Roasters, recommending an integrated marketing communications model with unified messaging.",
      "Conducted SWOT analysis and applied Porter's Generic Strategies, Kanter's Competitiveness Model, the Ansoff Matrix, and the product lifecycle and value chain models to a real-life business case.",
      "Targeted the hotels, restaurants, and cafes (HoReCa) segment and repositioned the value proposition as “Co-created Coffee Experiences for Boutique Hospitality”.",
      "Set SMART objectives: 10 long-term hospitality contracts (+25% B2B revenue), 20% faster order fulfilment, and 30% higher brand awareness among hospitality decision-makers.",
      "Planned content-led awareness: LinkedIn storytelling campaigns, design-driven social content, monthly partner newsletters and success stories, and co-branded “Subko Signature Series” products.",
      "Built a balanced scorecard strategy map, tiered B2B pricing, and a one-year implementation plan with a budget of AUD 97,000 (including AUD 12,000 for digital marketing and PR) and a Gantt timeline.",
    ],
  ),
  dict(
    slug="carebotics-hios", n="04", name="CareBotics",
    title="HIOS Product Innovation and Go-to-Market Strategy",
    kicker="Meet HIOS: Where Care Meets Companionship",
    duration="3 months", type="Team project of 4 · RMIT, Oct 2025", sector="Assistive robotics",
    client="A conceptual Melbourne-based assistive-robotics startup; HIOS is a home companion robot for older Australians.",
    short="HIOS, a home companion robot for older Australians: from ideation to launch plan.",
    colors=dict(bg="#C5D4C4", ink="#16171A", accent="#E3EBE2", alt="#16171A", paper="#FFFFFF"),
    stats=[("40+", "SCAMPER ideas"), ("AUD 7M", "revenue target"), ("NPS +60", "customer goal"), ("9 mo", "to break-even")],
    tags=["PESTLE", "SCAMPER on Miro", "Positioning", "Financial case", "Launch planning", "Risk matrix"],
    quote="New Age Friend",
    points=[
      "Scoped the opportunity through PESTLE and Porter's Five Forces analysis, a consumer persona, and competitor mapping against PARO, ElliQ, temi, and Abi.",
      "Ran SCAMPER ideation on Miro (40+ ideas), then screened concepts through dot voting and 1–5 attribute scoring to select obstacle scanning as the core feature.",
      "Defined the final product and brand: two tiers (Essential AUD 4,999, Enhanced AUD 5,999), the “New Age Friend” tagline, and a “Guardian Companion” positioning statement.",
      "Set SMART objectives (1,300 units, AUD 7M revenue, NPS +60) and built a financial case with a Year 1 forecast of 1,330 units, about 52% gross margin, and nine-month break-even.",
      "Planned a three-phase launch and an integrated marketing communications strategy: Facebook and Instagram storytelling videos, caregiver testimonial videos, LinkedIn thought leadership, a microsite, email onboarding, events, and the “HIOS Alliance” online community.",
      "Created campaign concepts and AI-generated mockups, including the “Meet HIOS: Where Care Meets Companionship” teaser campaign, digital and newspaper ads, a website, and an experiential store.",
      "Addressed adoption, pricing, privacy, and competition risks through a risk-response matrix and an IP protection strategy.",
    ],
  ),
  dict(
    slug="billie-jean", n="", name="Billie Jean",
    title="Marketing Plan: Timeless Style. Sustainable Choice.",
    kicker="Premium sustainable denim · Oct 2024",
    duration="3 months", type="Team project of 5 · RMIT", sector="Fashion · Sustainable denim",
    client="Billie Jean, a premium sustainable jeans brand (marketing-simulation case) targeting \u201cAchievers\u201d and \u201cRockafellas\u201d in South Australia.",
    short="A full marketing plan for a premium eco-denim brand: product, price, place, IMC and KPIs.",
    colors=dict(bg="#C9CDDF", ink="#16171A", accent="#E5E7F1", alt="#16171A", paper="#FFFFFF"),
    stats=[("\u20ac240", "hero product price"), ("+20%", "brand recall goal"), ("60%", "target reach goal"), ("4x", "exposure frequency")],
    tags=["Positioning", "Ansoff Matrix", "Perceived-value pricing", "Selective distribution", "IMC", "Service blueprint"],
    quote="Timeless Style. Sustainable Choice.",
    points=[
      "Positioned Billie Jean as a premium sustainable jeans brand under \u201cTimeless Style. Sustainable Choice\u201d, with consumer-centric and competitor-centric positioning statements and a perceptual map (customisation vs durability) against Jeanie, Coreblues and OneFit.",
      "Applied the Ansoff Matrix and built the product mix: a Core Collection led by the Soul Fit hero product (\u20ac240), Limited-Edition designer pieces (Art of Nature \u20ac350, Rewind \u20ac300) and Eco-Friendly Basics, mapped to product life-cycle stages.",
      "Set a product-quality leadership pricing objective and moved from markup to perceived-value pricing (unit cost \u20ac188.96) after finding demand inelastic among the target segments, with tiered prices across product lines.",
      "Chose selective distribution: a D2C online store, a high-end boutique and premium one-level retailers, with a channel-conflict plan and a reverse flow covering returns, lifetime repair, take-back and upcycling.",
      "Built the IMC plan: a 20% brand-recall goal over six months, +15% store visits and +25% online inquiries over three months, 60% reach at 4 exposures, OOH in fashion media and Instagram ads in burst schedules, plus a push and pull strategy.",
      "Presented the people, process and environment section including the service blueprint, and defined KPIs (operating profit, market share for men and women) with a reflection on where premium pricing worked and where it cost market leadership.",
    ],
  ),
  dict(
    slug="alumable", n="", name="Alumable",
    title="\u201cWork Your Way\u201d Marketing Communication Campaign",
    kicker="Formerly Alumly · Skills-first platform for Gen Z · Sept 2024 sem",
    duration="3-month campaign plan", type="Team project of 3 · RMIT", sector="Career tech · Education",
    client="Alumable (formerly Alumly), a skills-first platform connecting Gen Z college students with small and medium businesses that need flexible, project-based talent.",
    short="A $10,000, three-month content-first campaign to put skills ahead of resumes for Gen Z.",
    colors=dict(bg="#D1C6DC", ink="#16171A", accent="#E9E3EF", alt="#16171A", paper="#FFFFFF"),
    stats=[("$10k", "campaign budget"), ("10,000", "active user goal"), ("60%", "brand recognition goal"), ("2M", "impressions goal")],
    tags=["SWOT / TOWS", "SMART objectives", "Gen Z audience", "Content-first strategy", "Campus ambassadors", "Budgeting"],
    quote="Skills Speak Louder",
    points=[
      "Ran SWOT and TOWS analyses to frame Alumable\u2019s strategy: university partnerships and SMB micro-internships to grow, a skills-not-resumes USP against job boards, and Gen Z consultants and campus ambassadors to close the marketing-expertise gap.",
      "Set five SMART objectives: 60% brand recognition, 10,000 active users (+40% quarter on quarter), 5 skills showcases per profile, 50 campus ambassadors with 20 referrals each, and 100,000 monthly content interactions.",
      "Defined three audiences with personas and needs: university students aged 18\u201325, SMBs seeking cost-effective flexible talent, and university stakeholders and alumni networks.",
      "Developed the \u201cWork Your Way\u201d key message, the 60-second \u201cSkills Speak Louder\u201d video series, the #CareersUncharted stories, a #ShowYourSkills UGC challenge with custom AR filters, and the Campus Catalysts ambassador programme.",
      "Planned TikTok, Instagram and LinkedIn distribution with paid amplification and a 12-week, three-phase timeline: foundation, growth, optimisation.",
      "Allocated the $10,000 budget (60% content creation, 20% paid social, 15% Google Ads, 5% tools) and built an evaluation framework covering reach, completion rate, profile growth and sentiment.",
    ],
  ),
  dict(
    slug="nomorebutts", n="", name="NoMoreButts",
    title="Interactive Marketing Pitch: \u201cButt Beats\u201d",
    kicker="Behaviour-change pitch · Feb 2025 sem",
    duration="3 months", type="Team project of 4 · RMIT", sector="Social marketing · Sustainability",
    client="No More Butts, an Australian initiative that tackles cigarette-butt litter.",
    short="Behaviour-led pitch: sound-activated \u201cButt Beats\u201d bins that make disposing of butts fun.",
    colors=dict(bg="#D2D8B5", ink="#16171A", accent="#E8EBD6", alt="#16171A", paper="#FFFFFF"),
    stats=[("Butt Beats", "hero strategy"), ("3", "interactive tactics"), ("4", "team members"), ("2", "ladders: why and how")],
    tags=["Laddering", "Behaviour change", "Consumer journey map", "Gamification", "Social marketing", "Action\u2013reaction chain"],
    quote="Make it fun to bin it",
    points=[
      "Used a why-ladder and how-ladder to build the pitch around one behaviour: a business owner pledging to finance and install \u201cButt Beats\u201d sound-activated cigarette bins in public places as part of the No More Butts initiative.",
      "Set the motivation at the top of the ladder: incentivise smokers to dispose of butts responsibly by making the act enjoyable, rewarding and interactive.",
      "Mapped the hero strategy with an action\u2013reaction chain and a consumer journey map.",
      "Developed supporting tactics: the \u201cButt Puzzle Bin\u201d for visual collective participation and \u201cWhere Does Your Butt End Up?\u201d, a story-based quiz and game.",
      "Grounded the work in behavioural science and social marketing, including Fogg\u2019s behaviour model, MINDSPACE, self-determination theory, Cialdini\u2019s normative messaging and community-based social marketing.",
    ],
  ),
  dict(
    slug="foreo", n="", name="FOREO",
    title="Brand Strategy: \u201cLive Bright, The Smart Way\u201d",
    kicker="Brand repositioning for ANZ · Sept 2025 sem",
    duration="3 months", type="Individual project · RMIT", sector="Beauty tech",
    client="FOREO, a Swedish luxury beauty-tech brand, repositioned for the Australia and New Zealand market.",
    short="Repositioning FOREO for ANZ: new slogan, 4Ps, secondary associations and a CBBE impact plan.",
    colors=dict(bg="#E4C9CE", ink="#16171A", accent="#F2E4E7", alt="#16171A", paper="#FFFFFF"),
    stats=[("20\u201340", "target age group"), ("3", "cities: Syd, Mel, Akl"), ("6", "CBBE dimensions"), ("2", "brand personality traits")],
    tags=["Brand inventory", "CBBE (Keller)", "Positioning", "Brand personality", "Secondary associations", "Slogan and identity"],
    quote="Live Bright, The Smart Way",
    points=[
      "Distilled the brand inventory: strong beauty, technology and wellness fusion, but a gap between the \u201cFor Everyone\u201d promise and premium pricing in price-sensitive ANZ, plus weak local resonance and salience among non-users.",
      "Defined the target market (digitally native urban consumers aged 20\u201340 in Sydney, Melbourne and Auckland) with psychographics, media habits and category behaviours.",
      "Built the new positioning with points of parity and difference, and two brand personality traits: Futurist and Innovator, and Minimalist.",
      "Integrated the positioning into the 4Ps: multi-functional products, tiered pricing, a D2C ANZ site alongside Sephora and MECCA, and app-led personalisation and education.",
      "Refreshed brand elements with the slogan \u201cLive Bright, The Smart Way\u201d and a pastel lavender, coral and blush palette that keeps the logo for recognition.",
      "Proposed secondary associations including Headspace or Calm partnerships, dermatologist-led content and \u201cSmart Evenings\u201d events, and mapped short and long-term impact across all six CBBE dimensions.",
    ],
  ),
  dict(
    slug="universal-store", n="", name="Universal Store",
    title="Strategic Marketing: Focused Differentiation for Youth Fashion",
    kicker="Strategic analysis and 5-year plan · Sept 2025 sem",
    duration="3 months", type="Individual project · 2 assignments · RMIT", sector="Fashion retail · Australia",
    client="Universal Store Holdings (ASX-listed), an Australian youth fashion retailer with 111 stores and in-house labels Perfect Stranger, THRILLS and Common Need.",
    short="From PESTLE, VRIO and SWOT to a five-year focused-differentiation plan and balanced scorecard.",
    colors=dict(bg="#BBD3CF", ink="#16171A", accent="#DDEAE8", alt="#16171A", paper="#FFFFFF"),
    stats=[("111", "stores today"), ("61.1%", "gross margin, FY25"), ("16\u201335", "target age group"), ("70%+", "owned-brand target")],
    tags=["PESTLE", "Value chain", "VRIO", "AIDA", "SWOT ranking", "TOWS", "Balanced scorecard"],
    quote="Focused differentiation",
    points=[
      "Mapped the company\u2019s history from its 1999 Brisbane founding to the 2020 ASX listing and the portfolio expansion into THRILLS and Perfect Stranger, then ran a PESTLE analysis for the global and Australian markets.",
      "Benchmarked competitors (General Pants, Cotton On, H&M and Zara, Uniqlo) and analysed the value chain, VRIO capabilities, category and customer behaviour.",
      "Assessed the value proposition with the AIDA framework and ranked a SWOT by significance and probability, with the hybrid sourcing model and price perception among youth scoring highest.",
      "Recommended continuing and deepening a focused differentiation strategy for 16\u201335 year olds, justified against cost leadership and broad differentiation, with implications for R&D, HR, supply chain and marketing.",
      "Built a TOWS matrix and a phased roadmap: limited drops and sustainable capsules, click-and-collect, micro-influencer storytelling and a loyalty app in years 1\u20132; co-created collections, repair and resale, and New Zealand and Southeast Asia entry in years 2\u20134; a lifestyle ecosystem and closed-loop resale in years 4\u20135.",
      "Translated the plan into a five-year balanced scorecard with KPIs across financial, customer, internal process and learning and growth perspectives.",
    ],
  ),
  dict(
    slug="joygaon", n="05", name="Joygaon",
    title="Marketing Intern, Hotel and Waterpark",
    kicker="Jan – Oct 2026 · Jhajjar, Haryana",
    duration="Jan – Oct 2026", type="Internship", sector="Hospitality · Social media",
    client="Joygaon Hotel and Waterpark, Jhajjar, Haryana.",
    short="Instagram from 15k to 50k followers and a 2x lift in B2C sales.",
    colors=dict(bg="#E6D19B", ink="#16171A", accent="#F3E8C8", alt="#16171A", paper="#FFFFFF"),
    stats=[("50k", "Instagram followers"), ("15k", "starting point"), ("50%+", "organic growth"), ("2x", "B2C sales")],
    tags=["Content pipeline", "Instagram growth", "Organic reach", "Publicity", "Content framework", "Social media"],
    quote="15k → 50k",
    points=[
      "Built public awareness and publicity for the destination, contributing to a 2x increase in B2C sales during the internship, alongside already strong B2B performance.",
      "Scaled Instagram followers from 15k to 50k, with more than 50% organic, by building a separate content pipeline to consistently produce content for the social accounts.",
      "Set up a content framework to sustain consistent posting across the property's social media handles, growing reach and followers.",
    ],
  ),
]

e = html.escape

# company logo + brand colour used on each project's tile
BRAND = {
    "picnic-foods": dict(logo="sahara.png", bg="#ffffff"),
    "seafolly": dict(logo="seafolly.svg", bg="#f3ede3"),
    "subko-coffee": dict(logo="subko.png", bg="#f1ebdd"),
    "carebotics-hios": dict(logo="carebotics.png", bg="#000000"),
    "billie-jean": dict(logo="billie-jean.jpg", bg="#152a52", full=True),
    "alumable": dict(logo="alumable.svg", bg="#fbf6ec"),
    "nomorebutts": dict(logo="nomorebutts.png", bg="#161616"),
    "foreo": dict(logo="foreo.svg", bg="#fbe3ea"),
    "universal-store": dict(logo="universal.png", bg="#000000", invert=True),
}

def mark(p):
    br = p["brand"]
    if not br:
        return ""
    cls = "mark" + (" full" if br.get("full") else "") + (" invert" if br.get("invert") else "")
    return f'<div class="{cls}" style="background:{br["bg"]}"><img src="../assets/brand/{br["logo"]}" alt="{e(p["name"])} logo"></div>'

def shot(p, k, cls=""):
    if k < len(p["images"]):
        return f'<img class="{cls}" src="../assets/work/{p["images"][k][0]}" alt="{e(p["name"])} project visual {k+1}">'
    return ""

def page(i, p):
    prev_p = PROJECTS[(i - 1) % len(PROJECTS)]
    next_p = PROJECTS[(i + 1) % len(PROJECTS)]
    stats = "".join(f'<div><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in p["stats"])
    pts = "".join(f'<li><span>{j+1:02d}</span><p>{e(t)}</p></li>' for j, t in enumerate(p["points"]))
    tags = "".join(f'<li>{e(t)}</li>' for t in p["tags"])
    shots = "".join(f'<figure>{shot(p, k)}</figure>' for k in range(len(p["images"])))
    gallery = f'<section class="gallery">{shots}</section>' if shots else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p['name'])} · Prateek Bansal</title>
<meta name="description" content="{e(p['short'])}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../css/base.css?v=20261225h">
<link rel="stylesheet" href="../css/project.css?v=20261225h">
<script>try{{if(localStorage.getItem('theme')==='dark')document.documentElement.classList.add('dark')}}catch(e){{}}</script>
</head>
<body>
<nav class="dock" id="dock" aria-label="Primary">
  <div class="bar"><div class="main"><button type="button" id="menuBtn" aria-expanded="false">⠿ Menu</button><button type="button" id="theme" aria-label="Switch light or dark theme">☾</button><time id="clock"></time></div></div>
  <div class="menu">
    <small>Menu</small>
    <div class="big"><a href="../index.html#home">Home</a><a href="../index.html#about">About</a><a href="../index.html#story">Story</a><a href="../index.html#works">Selected Works</a></div>
    <hr><small>Other</small><a href="../index.html#contact">Contact</a><a href="../assets/Prateek_Bansal_Resume.pdf" target="_blank" rel="noopener">Resume</a>
    <hr><small>Social</small><a href="https://linkedin.com/in/prateek-bansal-9900921ab" target="_blank" rel="noopener">LinkedIn</a><a href="mailto:beprateek18@gmail.com">Email</a>
  </div>
</nav>
<a class="corner tl" href="../index.html#works">← All work</a>
<span class="corner tr">{p['n']} / {len(PROJECTS):02d}</span>

<main>
  <section class="head">
    {mark(p)}
    <p>{e(p['kicker'])}</p>
    <h1>{e(p['name'])}</h1>
    <h2>{e(p['title'])}</h2>
  </section>

  <section class="meta">
    <div><span>Client</span><p>{e(p['client'])}</p></div>
    <div><span>Duration</span><p>{e(p['duration'])}</p></div>
    <div><span>Type</span><p>{e(p['type'])}</p></div>
    <div><span>Sector</span><p>{e(p['sector'])}</p></div>
  </section>

  <section class="stats">{stats}</section>
  {gallery}

  <section class="split">
    <h3>What I did</h3>
    <ol>{pts}</ol>
  </section>

  <section class="split">
    <h3>Frameworks &amp; focus</h3>
    <ul>{tags}</ul>
  </section>

  <section class="pager">
    <a href="{prev_p['slug']}.html"><span>← Previous</span><b>{e(prev_p['name'])}</b></a>
    <a href="{next_p['slug']}.html" class="r"><span>Next →</span><b>{e(next_p['name'])}</b></a>
  </section>
  <p class="legal">Brand names, logos and images belong to their owners. Project work is by Prateek Bansal and is not endorsed by these brands.</p>
</main>
<script src="../js/ui.js?v=20261225h"></script>
</body>
</html>
"""

def main():
    for i, p in enumerate(PROJECTS):
        p['n'] = f'{i+1:02d}'
    with open(os.path.join(ROOT, "tools", "images.json")) as f:
        images = json.load(f)
    for p in PROJECTS:
        p["brand"] = BRAND.get(p["slug"])
        p["images"] = []
        for name in images.get(p["slug"], []):
            path = os.path.join(ROOT, "assets", "work", name)
            out = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", path], capture_output=True, text=True, check=True).stdout.split()
            p["images"].append([name, round(int(out[-3]) / int(out[-1]), 3)])
    os.makedirs(os.path.join(ROOT, "projects"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "js"), exist_ok=True)
    for i, p in enumerate(PROJECTS):
        with open(os.path.join(ROOT, "projects", p["slug"] + ".html"), "w") as f:
            f.write(page(i, p))
    pub = [{k: p[k] for k in ("slug", "n", "name", "title", "kicker", "duration", "short", "stats", "tags", "sector", "images", "brand")} for p in PROJECTS]
    with open(os.path.join(ROOT, "js", "data.js"), "w") as f:
        f.write("// generated by tools/build.py\nwindow.PROJECTS = " + json.dumps(pub, indent=1, ensure_ascii=False) + ";\n")
    print("built", len(PROJECTS), "project pages")

main()
