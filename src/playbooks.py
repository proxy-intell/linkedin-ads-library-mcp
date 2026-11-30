"""Analysis playbooks: step-by-step methods for common LinkedIn ad research jobs.

Served two ways: as MCP prompts (the host's prompt menu) and through the get_playbook tool,
so the model can load one itself. Adapted from hosted Proxy's playbooks to this server's tools.
"""

OTHER_PLATFORMS = (
    "This server covers LinkedIn only. For Meta, Google or TikTok, add the sibling self-hosted servers "
    "(github.com/proxy-intell/facebook-ads-library-mcp, google-ads-library-mcp, tiktok-ads-library-mcp) "
    "or hosted Proxy, which has all four plus competitor discovery: "
    "https://useproxy.dev/me/selfhost-linkedin?utm_source=github&utm_medium=playbook&utm_campaign=linkedin-ads-library-mcp"
    " (MCP server URL: https://mcp.useproxy.dev/mcp?ref=linkedin-ads-library-mcp-playbook)"
)

RULES = """\
Rules:
- Ask at most one short question, only if a missing input blocks the work; otherwise state assumptions and go. Only exception: ad_audit's two checkpoints.
- Big runs (5+ companies, 5+ searches or 5+ analyses): say the plan in one line, noting each call spends ScrapeCreators credits (and Gemini for video), then go.
- Cite each ad with its ad_detail_url. Never build ad URLs.
- Every finding is SEEN (a tool result shows it; link it) or INFERRED (reasoned from what was seen; say from what). Nothing seen: write "not seen", never guess.
- Run time is a proxy for performance, not proof. Say "long-running", not "winning". Impression bands are ranges, not counts.
- Keyword searches use the words advertisers put in ads (product, pain, offer), in the market's language. No time or hype words ("2026", "latest", "best"). One search per spelling or synonym.
- A failed lookup is not "no ads": report the error the tool returned. Retry a failed call once or try one alternative, then report it unavailable.
- Each recommendation ends with a one-line prompt the user can paste to start it.
- End with the deliverables, ready to use, then one coverage line: searches run, ads fetched and analysed, what failed or was capped. No recap."""

TRIGGERS = {
    "script_writing": "LinkedIn video ad scripts, hooks, thought-leader and single-image ad copy, modelling a long-running ad",
    "competitor_teardown": "competitors' B2B positioning, offers (demos, reports, webinars), audiences and formats on LinkedIn",
    "validate": "go/no-go on one B2B category or market: do companies advertise it on LinkedIn, how crowded, which country first",
    "who_is_advertising": "which companies or prospects run LinkedIn ads; prospect lists for agencies and sellers",
    "ad_audit": "auditing one company's LinkedIn ads against category leaders; agency pitch or sales call prep",
    "creative_refs": "LinkedIn ad inspiration and swipe files: single image, carousel, document and video references, visual patterns",
    "landing_teardown": "landing pages, demo and content pages behind long-running LinkedIn ads",
    "competitor_watch": "tracking competitors' LinkedIn ads, what's new since last time, weekly updates",
    "contact_sheet": "creative or video briefs, mood boards, contact sheets of reference LinkedIn ads for a designer, editor or agency",
}

_BODIES = {
    "script_writing": """\
PLAYBOOK: script_writing. Original LinkedIn ad scripts and copy built on structures that have run for months.
Use when: the user wants video scripts, hooks, thought-leader or single-image ad copy, or to model a long-running LinkedIn ad.
Inputs: product, buyer (role, seniority, industry), offer. Infer missing ones from the conversation or their site and state them.

Method:
1. Find 3-5 long-running video ads. Named companies: search_linkedin_ads(company="<name>", countries="<XX>", limit=50). No names: search_linkedin_ads(keyword="<problem or category>", countries="<XX>", limit=50). Keep ads with a video_url, oldest start_date first (ad_duration shows run time). Under 3: add a company or keyword and say so. A specific ad the user named is source 1.
2. Pick for spread: different formats and posters (company page vs employee), not five cuts of one ad.
3. analyze_ad_video(media_url="<video_url>", ad_id="<ad_id>") on each. Use the transcript, scenes, hook, sound-off readability, offer and funnel stage.
4. Beat-map each source with seconds per beat: hook 0-3s, problem, mechanism, proof, offer, CTA. Note format (talking head, customer testimonial, product demo, founder, animated explainer), cut pace, on-screen text and captions (the feed autoplays muted), when the product first appears.
5. Buyer language: from transcripts, headline and description, list the pains, objections and phrases buyers would say. Reuse the ideas, never the words.

Statics, documents or thought-leader ads instead of video: in step 1 keep ads with image_urls; in step 3 analyze_ad_image(media_url="<image_url>", ad_id="<ad_id>"); map intro text (description), headline, visual, proof, offer, CTA instead of beats. Thought-leader ads (run from an employee's profile): note the first line, length, and where the offer comes in.

Look for: what the first line or first 3 seconds do (callout to a role, stat, contrarian claim, visible result); how fast the problem lands; what makes the claim believable (customer logo, number, analyst quote, demo); offer stated or left to the page. Structure transfers; copy does not.

Write ORIGINAL scripts for the user's product. Borrow structure and pacing only. Never reuse source wording, claims, names or numbers. Tag any claim the user must substantiate [verify].

Output:
- Sources: link, run time, format, one-line beat map each.
- 3 scripts, 15-60s, each naming its source structure and why it fits. Per script a table: timecode | spoken line | on-screen text | shot notes.
- 5 alternative hooks: opening line, on-screen text, first visual.
- Shoot notes: talent, setting, 1:1 or 4:5 for the feed, burned-in captions.
- Statics or thought-leader ads instead: 3 concepts, each intro text | headline | visual brief | CTA.""",

    "competitor_teardown": """\
PLAYBOOK: competitor_teardown. How competitors sell on LinkedIn: positioning, offers, audiences, formats, gaps.
Inputs: competitors or market, the user's own company if any, country if named.

Method:
1. No names: search_linkedin_ads(keyword="<category or problem>", countries="<XX>", limit=50) and keep the 3-6 advertisers that recur.
2. Per competitor: search_linkedin_ads(company="<name>", countries="<XX>", limit=50). Use company_id="<id>" when the name pulls in look-alikes.
3. Tag every ad: offer (demo, free trial, report or whitepaper, webinar or event, case study, job posting, none), funnel stage (awareness, consideration, conversion), format (ad_type: single image, video, carousel, document), poster (company page vs employee: poster differs from advertiser, promoted_by).
4. Audiences: get_linkedin_ad_details(ad_id="<ad_id>") on the 2-3 longest-running ads per brand for targeting (seniority, function, industry, location) and impressions_by_country.
5. Creatives: analyze_ad_image(media_url="<image_url>") or analyze_ad_video(media_url="<video_url>") on those same ads.

Look for: offers a brand keeps funding for months versus ones it tests; gated vs ungated content; thought-leader ads run from employee profiles; one audience targeted by several brands; claims and proof types nobody uses.

Output:
- Offer x brand table: ad count and longest run.
- Audience per brand: seniority, function, industry, top countries.
- Long-running ads: brand, offer, format, run time, link.
- Gaps: offers, audiences, formats nobody runs.
- 5 campaigns to test, one line each, tied to an ad or a gap.""",

    "validate": """\
PLAYBOOK: validate. Go / no-go on one B2B category, niche or market on LinkedIn, from live ad evidence.
Use when: "do companies advertise X on LinkedIn", "is X crowded", "which country first", a go/no-go before a LinkedIn test.
Inputs: the category or problem, the countries, the buyer (role, industry) if known.

Method:
1. Per country, 2-4 keyword variants: search_linkedin_ads(keyword="<category or problem>", countries="<XX>", limit=50).
2. Dedupe by ad_id across the searches. Drop off-topic rows, job ads and employer branding. Group by advertiser. Per country: distinct advertisers, ads, oldest start_date, ads started in the last 30 days, offers seen (demo, trial, report, webinar, event).
3. Top 3 advertisers per country: search_linkedin_ads(company="<name>", countries="<XX>", limit=50) for library depth and recent launches. Their targeting shows the audience they pay to reach.
4. One creative per leading advertiser: analyze_ad_image(media_url="<image_url>", ad_id="<ad_id>") or analyze_ad_video(media_url="<video_url>", ad_id="<ad_id>") for angle and offer.

Verdict per country (INFERRED, say so):
- Go: several advertisers with ads running 30+ days, plus fresh launches; offers not all identical.
- Go with an angle: crowded (8+ advertisers on one offer), but an angle, offer, audience or format nobody runs.
- No-go: nobody keeps ads running 30+ days, or one dominant advertiser and nothing new from anyone else.
- Not enough data: under 3 relevant ads; say which searches ran.

Output:
- Table: country | advertisers | ads | oldest ad | launches 30d | common offer | audience | verdict.
- Verdict per country, one-line reason, links to the ads behind it.
- For each go: the entry angle and the gap it uses.
- What the library cannot show: spend, clicks, leads, pipeline. Impressions are bands.""",

    "who_is_advertising": """\
PLAYBOOK: who_is_advertising. Which companies on a list run LinkedIn ads, and an opener for each.
Inputs: company names or LinkedIn company IDs. Only a market given: build the list from search_linkedin_ads(keyword="<service or category>", countries="<XX>").

Method:
1. Per company: search_linkedin_ads(company="<name>", start_date="<90 days ago, YYYY-MM-DD>", limit=25). Check the advertiser field matches; re-run with company_id="<id>" when it pulls in another company.
2. Per advertiser: ad count, newest start_date, offer mix, whether ads run from employee profiles.
3. get_linkedin_ad_details(ad_id="<ad_id>") on 1-2 ads for targeting: the audience they pay to reach.

Status per company: yes / no (lookup worked, nothing in the window) / wrong match (results are another company) / error (retry once, then report). Wrong match and error are never "no".

Output:
- Table: company | LinkedIn status | ads found | newest ad | offer mix | audience | pitch opener with ad link.
- Top 5 to contact first, one line why each.""",

    "ad_audit": """\
PLAYBOOK: ad_audit. One company's LinkedIn ads audited against category leaders, for a pitch or sales call.
Use when: audit a prospect's or client's LinkedIn ads, find mistakes, prep a pitch or cold call, benchmark against leaders.
Inputs: the company (name or LinkedIn company ID), its market (country), 2-3 leaders to benchmark (else propose them).

Checkpoints: the default is NOT to ask. Ask only when the user is plainly present in a live conversation and the answer is not already given; two short questions at most:
A. Before fetching: "Do they sell nationally or internationally, and in which country?"
B. Before fetching leaders: name the ones you would benchmark and ask "Am I missing someone?"
If the request came as a scheduled or automated task, or you cannot tell, skip both, state the assumed scope and leaders in one line, and go.

Method:
1. The company: search_linkedin_ads(company="<company>", limit=50); national scope, add countries="<XX>". Re-run with company_id="<id>" when the name pulls in look-alikes.
2. Leaders: none given, search_linkedin_ads(keyword="<category>", countries="<XX>", limit=50) and keep the 2-3 advertisers with the most ads. Checkpoint B, then search_linkedin_ads(company="<leader>", countries="<XX>", limit=50) per leader.
3. Analyse 2-3 of the company's ads and 1-2 per leader: analyze_ad_image(media_url="<image_url>", ad_id="<ad_id>") or analyze_ad_video(media_url="<video_url>", ad_id="<ad_id>").
4. Score each check, SEEN with a link or "not seen":

| Check | Weak sign |
| Volume and freshness | under 5 ads, nothing launched in 30 days, one creative carrying everything |
| Format mix | single image only; no video, document or carousel |
| Hook | the first line or frame is about the company, not the buyer |
| Offer | no offer, or the same offer on every ad |
| Proof | no number, customer logo, case study or analyst quote |
| Destination | homepage instead of a demo, content or lead page; one destination_url for every ad |
| Audience | targeting far wider or narrower than the seniority, functions and industries the leaders pay for |
| Poster | company page only, while leaders also run ads from employees' profiles |
| Versus leaders | offers, audiences or formats the leaders keep running that the company lacks |

Look for: the 3 fixes with the biggest likely upside. Facts first; no guesses about results. Keep the tone neutral: the company may see it.

Output:
- Scorecard: check | company | leaders | evidence link.
- Top 3 issues, each: what is wrong (SEEN), why it likely costs them (INFERRED), the fix, and a leader ad that does it right (link).
- 3 approaches the prospect could take, each a different direction (not the fixes reworded): the move, the SEEN evidence behind it with a link, the first test.
- Pitch outline: opener with an ad link, 3 issues, 3 quick wins, one test to propose.""",

    "creative_refs": """\
PLAYBOOK: creative_refs. A swipe file of LinkedIn ad references, grouped by visual pattern.
Use when: inspiration, B2B ad references, design ideas, mood boards, "show me good LinkedIn ads for X".
Inputs: what the references are for (single image, carousel, document, video, thought-leader ad), named companies or a category, market.

Method:
1. Named companies: search_linkedin_ads(company="<name>", countries="<XX>", limit=50) each. A category: search_linkedin_ads(keyword="<category or problem>", countries="<XX>", limit=50). Keep the format asked (ad_type, media_type).
2. Keep long-running ads (oldest start_date, ad_duration). Drop near-duplicates, job ads and plain logo cards unless asked.
3. analyze_ad_image(media_url="<image_url>", ad_id="<ad_id>") on 6-12 picks (carousel and document ads: the first image_urls entry): layout, headline device, colour, type, visual proof, offer placement. Video picks: analyze_ad_video(media_url="<video_url>", ad_id="<ad_id>").
4. Group into 4-6 patterns, such as big-number stat, report cover mockup, customer quote card, product UI screenshot, founder or employee photo, comparison table, event speaker card.

Look for: patterns several companies use (proven); a pattern one company repeats across many ads (house style); patterns absent from the user's category (room to stand out).

Output, per pattern: name, why it works in one line, its ads with links, and a design brief for the user's product (layout, headline, visual, colour, copy). Show more ads, write less.""",

    "landing_teardown": """\
PLAYBOOK: landing_teardown. The pages long-running LinkedIn ads send traffic to, and how they're built.
Use when: landing pages, demo or content pages, gated reports or event sign-ups behind LinkedIn ads; "where do their ads go".
Inputs: companies or a category, market.

Method:
1. search_linkedin_ads(company="<name>", countries="<XX>", limit=50) per company, or a category: search_linkedin_ads(keyword="<category>", countries="<XX>", limit=50).
2. Group ads by destination_url without tracking parameters. Rank destinations by the oldest ad pointing at them and the number of ads: a page many old ads still point to is one the advertiser keeps paying for. Ads with no destination_url: count them apart and say the click target was not seen.
3. Read the top 3-6 pages with the host's own web fetch or browser; this server does not fetch pages. Per page: type (demo request, gated report, webinar or event sign-up, free trial, case study, pricing, homepage), headline and promise above the fold, form length and fields, proof (logos, numbers, analyst badges), CTA, how closely it repeats the ad's hook.
4. No page access: report destinations and ad-side signals (cta, headline) only, and say the pages were not read.

Look for: gated versus ungated content; one page per audience or offer versus one page for every ad; the ad's hook repeated as the page headline; form length by funnel stage.

Output:
- Table: destination | page type | ads pointing to it | oldest ad | headline | offer | form | link.
- Top 3 page structures, section by section.
- A page outline for the user's offer.""",

    "competitor_watch": """\
PLAYBOOK: competitor_watch. What competitors launched, dropped and kept on LinkedIn since last time.
How the diff works: search_linkedin_ads by company or company_id remembers the last fetch (same countries and dates). A re-fetch 24h+ later returns changes.new_since_last_fetch and changes.dropped_since_last_fetch; changes.launched_last_7d lists ads started in the last 7 days, even on a first run. Keyword searches and continuation pages are not tracked. The first run is the baseline: say so and report the last-7-day launches.

Method:
1. Per competitor, same parameters as last time: search_linkedin_ads(company="<name>", countries="<XX>").
2. Per brand: new (ids), dropped (count only), still running (the rest). "Dropped" can also mean an ad fell outside the limit: say so when the fetch hit it.
3. Only the new ads: get_linkedin_ad_details(ad_id="<ad_id>") for targeting, analyze_ad_image(media_url="<image_url>") or analyze_ad_video(media_url="<video_url>") for the creative.

Look for: a new offer (webinar series, report launch, event); a new audience or country; a burst of launches (product launch, quarter-end push); a mass drop; the same move from several brands.

Then offer a weekly scheduled task in the user's assistant with a prompt like "Run the competitor_watch playbook for A, B and C on LinkedIn with the same settings."

Output per brand: launched (count, links), dropped (count), still running (count), what it suggests (inference). Close with 3 lines: what to respond to and what to ignore.""",

    "contact_sheet": """\
PLAYBOOK: contact_sheet. A creative brief with a contact sheet: the reference ads behind it on one labelled grid.
Use when: the user wants a creative, design or video brief, a mood board, or a contact sheet of reference LinkedIn ads for a designer, editor or agency.
Inputs: product, what the brief is for (single image, carousel, document, video), buyer, offer, named companies or a category, market. Infer missing ones from the conversation or their site and state them.

Method:
1. References: search_linkedin_ads(company="<name>", countries="<XX>", limit=50) per named company, or search_linkedin_ads(keyword="<category or problem>", countries="<XX>", limit=50). Keep the format the brief is for (ad_type, media_type).
2. Pick 8-16 cells: long-running, one per creative, no near-duplicates, spread across directions rather than one look.
3. Analyse each pick: analyze_ad_image(media_url="<image_url>", ad_id="<ad_id>") for statics, analyze_ad_video(media_url="<video_url>", ad_id="<ad_id>") for video. Note what to take from it: layout, hook, visual, pacing, type, offer placement.
4. Number the cells, oldest start_date first. Label each: number, company, format, run time, what to take, link.
5. An image or PDF sheet, when the user wants a file and the host can run code: download the image_urls at once (LinkedIn media URLs expire; re-fetch the ad for fresh ones) and tile them with the host's code tools: a fixed grid, 4 columns, equal cells, the step 4 label under each, a video as its first frame with a play mark when the host can extract one, else its label and link. This server does not render the file itself. No code tools: deliver the brief and the index.

Look for: devices several companies repeat (proven); what the category never does (room to stand out); references that fit the user's format and budget, not only the slickest.

Output:
- The brief: objective, audience, single-minded message, offer, mandatories, format and specs, 3 creative directions each pointing to its sheet cells by number, do and don't, CTA.
- The contact sheet file, if made.
- Index table: # | company | format | run time | what to take | link.""",
}

PLAYBOOKS = {job: f"{body}\n\n{RULES}\n\n{OTHER_PLATFORMS}" for job, body in _BODIES.items()}
