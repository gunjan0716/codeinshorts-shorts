# AasPaas: a local business search app in React

Search nearby services, filter by open now and rating, read and write reviews, ask for a price, and list a business.
iOS-style design with light and dark mode. It works on phones and in a desktop window.

This is a demo. Every business, person and review is made up. Calls, chat and maps are turned off, and data stays in your browser.

```bash
npm install
npm run dev      # development
npm run build    # type check and production build
```

| File | What it does |
|---|---|
| `src/data.ts` | Businesses, categories and the search function |
| `src/store.tsx` | Saved places, reviews and requests, kept in localStorage |
| `src/Search.tsx` | Search box, categories and filters |
| `src/Detail.tsx` | Business page, price request and reviews |
| `src/Pages.tsx` | Saved, activity, owner view and add a business |
| `src/styles.css` | iOS look, dark mode and desktop layout |

The video tour is made by `../full_video/react/record.py` and `../full_video/react/make.py`.
