# A future with purpose: SPUI website redesign

## Project aim

Make St. Paul University Iloilo's public website easier for prospective students, current students, and families to navigate while preserving its Catholic and Paulinian identity. This is an independent HCI concept, not an official university release.

## Review scope

Reviewed the homepage and 57 unique pages directly linked from it, including institutional information, Christian formation, colleges, admission requirements, student support, and featured news. The source snapshot is recorded in `research/site-audit.json`. Archived posts, external Google Sites, downloaded PDFs, and authenticated student systems were not exhaustively audited.

## Observations and design responses

| Observed structure in the original | Redesign response | HCI rationale |
| --- | --- | --- |
| Many destinations sit in nested navigation menus. | Five primary navigation entries, a searchable site directory, and grouped footer resources. | Reduce navigation effort and favor recognition over recall. |
| Application preparation and submission span different destinations. | A four-step admissions guide, a progress checklist, and explicit links to official application services. | Make the process visible and clarify what happens next. |
| Program offerings are presented as a long list. | Searchable, filterable catalog with level and college selectors. | Let users narrow options using their own goals. |
| News stories appear in more than one homepage section. | One curated news section with dated article summaries. | Reduce repetition and competing information. |
| Student portals are nested under Academics. | A persistent portal entry and a service chooser. | Shorten the path for frequent returning visitors. |
| University values are available on a separate page. | Introduce the five core values on the homepage and explain them in the university section. | Keep institutional identity visible during exploration. |

These are design observations, not measured findings from user testing.

## Translating SKlauncher into a university experience

| Reference pattern | University adaptation |
| --- | --- |
| Large centered headline and dark gradient hero | A deep green introduction, gold emphasis, and a real campus photograph. |
| Two prominent action buttons | “Explore our programs” and “Become a Paulinian.” |
| Tabbed feature discovery | Undergraduate, Basic Education, and Graduate & TESDA pathways. |
| Spacious sections and progressive detail | A sequence from identity and programs to community stories and admissions. |
| Clear closing call to action | A direct invitation to begin the admissions journey. |

The visual vocabulary is adapted; gaming illustrations, Minecraft assets, SKlauncher branding, and product copy are not used.

## Visual system

- Deep green `#123F2D`: identity, navigation, major section backgrounds.
- Gold `#E9C96D`: primary actions and heading emphasis.
- Warm neutral `#F6F7F2`: reading backgrounds.
- White surfaces and restrained borders: group information without overwhelming it.
- Manrope headings and DM Sans body text, with local system fallbacks.
- Real university seal and campus/news photos from the official website.

## Demonstration script — about 5 minutes

1. **Homepage:** explain the two main calls to action and four quick links.
2. **Academic tabs:** switch to Basic Education, then return to Undergraduate.
3. **Program discovery:** open Academics, search “nursing,” open a program detail, then follow the application guide.
4. **Admissions:** select two checklist items and refresh to show local persistence. Explain the boundary between planning and official submission.
5. **Student access:** open the portal chooser and explain the clearly labeled external services.
6. **Search:** search for “scholarships” and navigate to educational support.
7. **Mobile:** demonstrate the compact navigation, stacked cards, and readable program filters.
8. **Identity:** finish on the university values section and summarize the intended usability benefits.

## Evaluation plan

Test with classmates who have not seen the design. Ask them to find a nursing program, identify admission documents, locate a scholarship resource, and find the LMS. Record completion, time, wrong turns, and comments; compare the same tasks on the original site with task order rotated across participants. Ask participants to rate ease after each task and explain where they hesitated.

No user study has been conducted and no usability improvement is claimed as measured. Do not present the proposed evaluation as completed research.

## Accessibility and prototype boundaries

Implemented semantic landmarks, accessible input labels, visible keyboard focus, keyboard-operable tabs, native modal dialogs, polite result updates, responsive layouts, and reduced-motion preferences. These are implementation measures, not a certification of WCAG conformance. A formal accessibility audit is still appropriate before institutional use.

The checklist is stored only on the current browser/device. No student credentials, application records, payment information, or messages are collected. News is a dated editorial selection. Program descriptions summarize learning areas and are not official curriculum specifications. Fees, schedules, scholarships, and availability should be confirmed with SPUI.

## Primary references

- [University homepage](https://spuiloilo.edu.ph/)
- [Program offerings](https://spuiloilo.edu.ph/?page_id=5280)
- [Admission requirements](https://spuiloilo.edu.ph/?page_id=5250)
- [Core values](https://spuiloilo.edu.ph/?page_id=5273)
- [Vision and mission](https://spuiloilo.edu.ph/?page_id=94)
- [Scholarships](https://spuiloilo.edu.ph/?page_id=3755)
- [SKlauncher visual reference](https://skmedix.pl/)
