# Websites and web apps

Checked in December 2026: Next.js 16, React 19, Vite 8, Tailwind 4, Playwright 1.66. Read the versions in the project first, and look up current ones for something new. Search terms with `"@web-development"` and `"@databases-data"`. For the thinking behind screens, data and speed see `references/topics/`.

## One choice for each part

| Part | Use | Note |
|---|---|---|
| A page to read: portfolio, shop window, docs, blog | Astro, or plain HTML and CSS | Sends almost no script, so it opens at once |
| An app behind a login | Vite with React, and a small server for data | No need for pages rendered on a server |
| Content that must be found and is also an app: shop, marketplace, community | Next.js, or React Router or TanStack Start if you want less that happens by itself | Decide for each page: built ahead, on request, or in the browser |
| Look | CSS variables for colour, type, space and radius first, then Tailwind or plain CSS. Accessible base parts such as Radix or Base UI, restyled | The default look of a component library is recognised at once |
| Data | PostgreSQL. SQLite for one server or one person | Changes to tables as numbered files from the first day |
| Sign-in | A maintained service or library | Never write it yourself. For a few people who hate passwords, a personal link sent once that signs in this one device for a long time is enough: long and random, stored only as a hash, exchanged for a cookie, and easy to cancel |
| Payment | The provider's own checkout page | Believe only the signed message from the provider, never the page the buyer returns to |
| Forms | The same schema checks in browser and server | The server's check is the one that counts |
| Files | Object storage with links that expire | |
| Live updates | Server-sent events for one direction, WebSocket for two | |
| Movement | CSS transitions and the View Transitions API, a library only for gestures | Respect reduced motion |

**Where it runs.** For something small, hosts such as Cloudflare, Netlify or Vercel have free plans, with limits that change. Look up the current ones, count this product's requests and storage against them, and say what happens when they are passed.

**Old phones** get a small build: few scripts, a stated oldest browser, tested in that version. Android often keeps updating its browser for years after the system stopped, so look at the browser's version and not at the phone's age.

## Who can work side by side

Data and rules, then one screen flow per helper, and one owner for the look of everything. First agree on the shape of the data and make a server with example data, so that screens and rules start at the same time. The first finished thing is one real task from first click to saved result, not a dashboard.

**Effort:** highest for data, sign-in, money and the main task's screen. High for the opening page and the whole look. Medium for settings and lists. Low for texts moved into files and for upgrades.

## How an agent sees and controls it

- **Playwright** for clicking through as a person does, with pictures at 390, 768 and 1440 pixels wide. **Chrome DevTools for agents** (`chrome-devtools-mcp`, also a command line) for the inside: console, network, Lighthouse, memory, slow network and slow processor.
- Look at the finished build, not only at the development server.
- Every screen in every state: empty, loading, one entry, a thousand entries, a 90-character name, an error, no connection, no permission.
- Keyboard only, 200 percent zoom, and an automatic accessibility check. It finds only a part of the faults, so also go through one task with a screen reader if you can.
- Measure on a slow phone profile: largest content under 2.5 seconds, reaction to a tap under 200 ms, layout shift under 0.1.

## A look of its own

Pick the look from two or three moving drafts of the real opening screen, as in `references/look-and-models.md`, section 1. Decide type, one strong colour, density, and how things move. Then use real content: real names, real pictures, real numbers. What gives a generated page away: a purple gradient, three equal cards with icons, a centred headline above two buttons, everything in rounded boxes, praise without a fact.

## Traps

- Keys and rules in the browser. Everything sent to the browser is public, and every request can be forged. Check on the server **whose** record it is, not only whether somebody is signed in.
- A database service whose tables anybody can read with the public key. Turn on the row rules, and test them with a second account.
- State kept twice, in the address and in the app. Filters, tabs and open items belong in the address, so that reload and back work.
- Double click, two tabs, lost connection in the middle of saving.
- **Going live** needs the owner's account at a host, a domain, a privacy page where the law asks for one, a way to go back to the last version, and a backup that was restored once.
