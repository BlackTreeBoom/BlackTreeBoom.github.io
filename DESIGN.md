# Wei Shan academic homepage

Updated 2026-12-06. English on every fresh page load; EN / 中文 controls switch all bilingual content. The current site preserves academic facts, publications, links and the complete video. CV download links were removed on 2026-12-06.

## Direction

A contemporary research profile with a distinctive typographic opening, a calm portrait, an expansive project film, and carefully typeset publication records. The reading path is person → latest embodied-AI work → research interests → publications → academic journey → contact.

Use the existing self-hosted Manrope for Latin and PingFang / Microsoft YaHei fallbacks for Chinese. The bold name is the one expressive moment. Avoid decorative illustrations, serial numbers, generic marketing cards, and simulated research graphics. Serif recommendations from the search library are optional; keeping one strong geometric family connects the human profile with robotics without loading additional fonts.

Palette: paper #ffffff; cloud #f2f5f9; ink #172f4b; muted #526477; cobalt #2856ce; bronze #946025. Spacing scale: 4, 8, 12, 16, 24, 32, 48, 64, 96 px. Display max 96 px; body 16–18 px; secondary metadata 14 px. Primary text contrast ≥4.5:1. No autoplay, scroll effects, or decorative motion.

## Composition

Desktop: generous left-aligned identity and introduction with a portrait to the right. The featured project uses a full-width pale surface rather than another floating card. The film is larger than the copy. Research introduces a personal narrative and three unboxed interests. Publications have a quiet sidebar and a readable bibliography column. Education and experience sit side by side. Contact closes with a dark navy surface.

Mobile: identity and portrait stay in meaningful reading order; feature copy and video stack; bibliography and timelines collapse to one column. Keep all navigation, language controls, citations and video actions available with at least 44 px touch targets. At small widths the name and photograph share the first composition without squeezing body copy.

## Three design references applied

- Anthropic Frontend Design: one memorable typographic moment, specific real content, deliberate composition and restraint.
- UI UX Pro Max: academic portfolio research query; responsive layout, readable typography, contrast, keyboard focus and touch size. Generic conversion-funnel recommendations were rejected for this academic context.
- Impeccable: visual hierarchy, proximity before containers, varied spacing rhythm, actual rendered checks, refined hover and focus states.

## Publication

Continue the existing GitHub Pages site and repository. Publish only reviewed website files. Originals and skill data stay outside the public repository. Verify English default, the full Chinese switch, filtering, citation copy, video playback, and narrow/wide layout before release.

## 2026-12-04 layout revision

The owner asked for a first-page layout inspired by Wenhao Li's academic homepage and for education to lead the detailed sections. The opening is now a profile rail (portrait, name, role, contact links) paired with an introduction and three verified news items. This is followed by a separate education section before the project film. The three university emblems are unaltered official images displayed at modest size; source links are recorded beside the assets. The prior large-name hero and side-by-side education/experience layout are superseded.

The page keeps its white/navy/cobalt system and self-hosted Manrope, but gives the portrait and institutional progression more weight. The news list is short because only confirmed milestones belong there. Mobile stacks the profile above the introduction and keeps the top navigation reachable. English remains the default; Chinese is selected explicitly.

## Separate Homepage, 2026-12-04

The root URL is an independent opening page. It uses the same verified profile and news source as the full profile, with the left portrait/contact rail and right introduction/news column from the owner's reference. Its introduction begins without a redundant heading, leaving the profile name as the main visual anchor. The prior page stays intact at `profile.html`; only a Homepage entry is added before its existing navigation. Existing section URLs redirect to the full profile. The shared stylesheet keeps both pages visually consistent while the landing page uses a small, dedicated language script.

## Publication news and profile details, 2026-12-04

The owner asked for the reference's research focus and icon-led contact rail, plus visible news about their own papers. The rail now spells out the actual embodied-AI focus and uses compact inline SVGs for location, institutional email, GitHub and the public CV. Seven news lines include the two December 2026 project milestones, four verified journal papers and the start of doctoral study. Journal links go directly to the corresponding DOI. The Google Scholar icon appears only when a personal profile URL is verified.

## Portrait refinement, 2026-12-06

The original portrait image contains a rectangular white margin. Scale the image within the round container so that margin is cropped, then use a quiet single ring and soft shadow. This preserves the person's unedited face while removing the awkward square edge. The left rail now ends with Email and GitHub; the contact area also omits CV / PDF. The PDF itself is excluded from the public build.
