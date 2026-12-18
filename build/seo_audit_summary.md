# ToolsBunny website content and SEO repair — 18 Dec 2026

## Scope completed

- Reviewed the uploaded static website source and its page-generation files.
- Expanded the main commercial and SEO landing pages to at least 2,000 words of main-page content. Utility pages (calculator, reminder writer, interactive walkthrough), Contact, Privacy and Terms remain concise by design.
- Added trade-specific operating guidance, customer-intake considerations, hand-off rules, follow-up processes, FAQs and useful internal links.
- Gave the homepage and contractor missed-call service page distinct titles and descriptions.
- Updated the walkthrough wording so it is clearly an illustrative sample, not a live connection to a contractor account.
- Removed location-based pricing language and the old per-booked-appointment pricing model from the generated site source.
- Standardized published pricing references to Solo $199/month + $299 setup, Growth $249/month + $349 setup, and Pro $399/month + $499 setup, nationwide.
- Replaced the old “pilot” terminology with “30-Day Free Trial” language.
- Qualified absolute response-time, calendar booking and integration claims so they depend on supported setup, carrier delivery and human confirmation where appropriate.
- Updated the Terms page to remove the unsupported per-booked-appointment charge and require additional charges to be stated in the written order.
- Added a reproducible post-build enrichment workflow and a static QA script.

## Main-page content coverage

15 core SEO pages are at least 2,000 words. Exact counts are in `seo_word_counts.txt`.

Utility and legal pages are intentionally not padded to 2,000 words:
- Contact
- Missed-call revenue calculator
- Interactive walkthrough
- Reminder writer
- Privacy Policy
- Terms of Service

## Static QA results

`python3 build/static_test.py` passes:
- 28 page files checked
- Unique titles and required meta descriptions
- Canonical tags
- JSON-LD parses
- One H1 per page
- Local links resolve
- Sitemap URLs resolve
- Nationwide plan prices present
- No location-based pricing controls
- 15/15 core SEO pages exceed 2,000 main-content words
- No visible “pilot” terminology or absolute 60-second promise

HTTP checks returned 200 for the homepage, pricing page, missed-call service page, JS bundle and sitemap.

## Items requiring business-owner approval before treating the site as final

1. Confirm the exact feature allocation across Solo, Growth and Pro. The comparison matrix is a proposed operating structure and should be checked against the actual service delivery.
2. Confirm supported phone, CRM, calendar and messaging integrations individually. The copy now avoids promising universal compatibility.
3. Confirm whether any setup, SMS, carrier-registration, software or usage fees apply during the 30-day trial and after it. The Terms page now says any additional charge must be stated in the written order.
4. Confirm the exact trial-to-paid billing date, payment method requirements and cancellation procedure against the actual service agreement.
5. Confirm the operational hand-off process for urgent customer messages and who monitors alerts.

## Deployment note

This ZIP contains the repaired static site. The live domain has not been changed by this work. Upload the reviewed ZIP to the existing hosting provider after the business-owner approvals above.

The browser-based Playwright smoke test could not be run in this execution environment because browser navigation to the local test server is blocked by the environment. Static QA and HTTP checks passed.
