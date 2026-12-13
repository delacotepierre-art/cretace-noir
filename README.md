# cretace-noir

POC web de capture et de combat de dinosaures.

Le prototype en cours ne contient que le combat : voir `docs/relais/00_lisez_moi.md`.

## Commandes

```bash
npm install          # installer
npm run dev          # serveur local (Vite)
npm test             # tests unitaires (Vitest)
npm run test:e2e     # tests de rendu (Playwright, aucun test avant l'interface)
npm run lint         # ESLint + Prettier
npm run build        # build statique dans dist/
```

Avant le premier test Playwright réel : `npx playwright install chromium`.
