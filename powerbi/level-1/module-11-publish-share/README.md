# Module 11: Publishing and sharing

**Course:** Power BI · Level 1 · Module 11 of 12
**Previous:** Module 10, Report design and storytelling (`Meridian-L1-M10.pbix`) · **Next:** Module 12, Level 1 capstone

For ten modules the Meridian report has lived in a single `.pbix` file on your own computer. This module moves it to the Power BI Service (the cloud half of Power BI, now part of Microsoft Fabric) and covers everything that happens after you click **Publish**: workspaces and roles, the semantic model / report split, dashboards, apps, sharing, licensing, scheduled refresh, gateways, and the governance and consumption features (endorsement, sensitivity labels, subscriptions, alerts, mobile, export, usage metrics).

## Learning objectives

By the end of this module you can:

1. **Navigate** the Fabric portal (navigation pane, workspaces, OneLake catalog) and **distinguish** My workspace from a shared workspace.
2. **Assign** the correct workspace role (Admin, Member, Contributor, Viewer) for a given person and justify the choice.
3. **Publish** a `.pbix` from Desktop and **explain** what is created (semantic model and report), how they relate, and how a new report can be built on an existing semantic model.
4. **Build** a dashboard by pinning visual tiles and a live page, and **configure** a data alert on a card tile.
5. **Choose** among sharing options (share link, direct access, workspace role, app, SharePoint/Teams embed, publish to web) and **state** the licensing rule for consumers (Pro unless the workspace is on an F64+/Premium capacity).
6. **Configure** scheduled refresh and **diagnose** why a file-based source needs an on-premises data gateway (personal vs standard mode), or **re-point** the data to OneDrive/SharePoint to avoid one.

## Prerequisites

- Modules 1–10 complete; `Meridian-L1-M10.pbix` saved (a themed, designed report with Overview, Products, Executive and Executive critique pages, the hidden Store detail and Product tooltip pages, bookmarks, a mobile layout, and the `DataFolder` parameter from Module 4 on every file source).
- **A Power BI account** (Microsoft Fabric trial or Power BI Pro) for the Service parts of the lab. Start the trial *before* class: in the Service, open the account manager (your initials, top-right) and choose **Start trial**. Students who cannot get an account do the **Offline alternative** at the end of the lab.
- Optional: OneDrive for Business or a SharePoint Online site (for the gateway-free refresh path); a phone with the Power BI Mobile app.

## Estimated time

| Part | Time |
|---|---|
| Lecture (deck, 37 spec slides / 42 rendered) | ~60 min |
| Lab 11 (Parts A–F, or Offline alternative) | 60–75 min |
| Quiz (12 questions) | ~15 min |

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec; render with `node tools/build_deck.js powerbi/level-1/module-11-publish-share/deck.json` |
| `lab.md` | Hands-on lab: publish, dashboard, refresh/gateway, app, share, endorse; offline alternative |
| `quiz.md` | 12-question knowledge check, 3 marked [PL-300] |

## How it fits the Meridian story

Dana Whitfield (CEO) has only ever seen the Meridian report over your shoulder. She wants an executive view she can open on her phone, a single screen with the headline KPIs, and an email when total revenue crosses $50M. Sam Kowalczyk (IT / Data Platform lead) insists that nothing is shared from My workspace, that development happens in a **Meridian Analytics (Dev)** workspace, and that the refresh story is sorted out before anything goes to production. In the lab you publish, build the **Meridian Executive** dashboard with a data alert (Total Revenue is $50,613,219.96, so an "above $50,000,000" alert fires), hit the gateway wall when the Service tries to refresh from a local folder, choose between a personal-mode gateway and moving the data to OneDrive/SharePoint, package an app for an **Executives** audience, share, subscribe and endorse. Module 12 (capstone) publishes into the same workspace.

## Honesty notes for instructors

- The Fabric portal's left navigation pane is renamed a few times a year. The deck describes positions and functions ("the navigation pane", "the item's More options (...) menu", "Settings → Data source credentials") and uses 2025–2026 names (OneLake catalog, semantic model). Verify labels against your tenant before class.
- Refresh limits (8/day shared, 48/day capacity), trial length (60 days) and the F64 threshold for Free viewers are current as written but change; the Microsoft Learn pages in the Resources slide are authoritative.
- Sensitivity labels require Microsoft Purview licensing and admin enablement; publish to web and self-service trials are often disabled by tenant admins. The lab marks those steps optional.
