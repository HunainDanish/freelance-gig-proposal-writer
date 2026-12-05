---
name: freelance-gig-proposal-writer
description: Win more freelance work on Fiverr and Upwork - write gigs that rank and get clicked (title, tags, packages, description, FAQ, thumbnail brief), fix low impressions/click-through/conversion using the seller's own analytics, and write short custom proposals for Upwork jobs that get replies. Use when a freelancer wants a new gig or profile, asks why a gig gets no orders or clicks, or pastes a job post to reply to.
---

# Freelance gig & proposal writer (Fiverr / Upwork)

Freelance platforms reward three things in order: **being found** (search keywords), **being clicked**
(thumbnail + title + price + rating), and **being chosen** (description, packages, reply speed). Find
which of the three is broken before rewriting anything.

**Never invent reviews, clients, years of experience or results.** Use only what the seller gives you.
Never suggest taking clients off-platform, fake reviews, or keyword stuffing; these get accounts banned.

## Mode A - new gig (Fiverr)

1. Ask: the service, the buyer (who pays, which country), proof (portfolio links, past results), delivery
   time, and price range. Search the platform for the service and note what the top 5 gigs show.
2. Pick **one narrow niche** ("Next.js landing page for SaaS" beats "I will do web development").
3. Write:
   - **Title** (≤ 80 chars, starts with "I will"): the exact phrase buyers search + outcome.
   - **Category / subcategory** and **5 search tags** (buyer phrases, not skills jargon).
   - **3 packages** (Basic/Standard/Premium): clear deliverables, revisions, delivery days; Standard is
     the one you want sold (best value), Premium anchors the price.
   - **Description** (≤ 1,200 chars): first line = the buyer's problem; what they get (bullets); why you
     (proof); process; call to action ("Message me before ordering with ...").
   - **FAQ**: 4-6 real buyer objections (revisions, source files, hosting, timeline, what you need).
   - **Requirements** questions the buyer answers after ordering.
   - **Thumbnail brief**: one big result screenshot or mock, ≤ 4 words, a face if the seller wants trust,
     readable at 300 px wide, unlike the top 5 competitors' colours.
4. Run `python scripts/check_gig.py gig.json` to confirm limits (title 80, description 1,200, 5 tags,
   short tags, FAQ count).

## Mode B - gig is not getting orders (diagnose with numbers)

Ask for the gig's **impressions, clicks, orders** for the last 30 days, then:

| Symptom | Problem | Fix |
|---|---|---|
| Impressions low | not found | title/tags don't match buyer searches; narrow the niche; check category |
| Impressions fine, CTR < ~1% | not clicked | thumbnail and title first, then starting price, then add a video |
| Clicks fine, orders low | not chosen | packages unclear, price vs. competitors, description doesn't show proof, slow replies |

Change **one thing at a time** and compare 7-14 days later. Write the change log for the seller.

## Mode C - Upwork proposal (or Fiverr buyer request / direct message)

1. Read the job post. Pull out: the real problem, the deliverable, the deadline, red flags (unpaid tests,
   off-platform payment, vague scope).
2. Write ≤ 120 words:
   - Line 1: restate their problem in their words + the result you'll deliver (no "Dear Sir", no "I am
     interested in your job").
   - 2-3 lines: the most relevant proof (one link) and how you'd approach it, specific to this job.
   - One smart question that shows you read the post.
   - Close with availability and next step.
3. Suggest a bid (fixed or hourly) from the scope and the client's history, and screening-question answers.

## Hand over

Give everything ready to paste in the platform's field order, and save it to `gig-<name>.md` or
`proposal-<client>.md`.
