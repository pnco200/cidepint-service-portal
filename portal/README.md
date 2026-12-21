# Vue portal

[CIDEPINT Service Portal](../README.md) · [Flask setup](../admin/README.md)

Start Flask first. From `portal/`, use Node.js 24 and npm. The chart libraries declare conflicting peer dependencies, so install the locked versions with `--legacy-peer-deps`.

```sh
npm ci --legacy-peer-deps
npm run dev -- --host 127.0.0.1 --port 5173 --strictPort
```

Open [the portal](http://127.0.0.1:5173) and [try a request](../README.md#try-a-request).

To use a different backend, set `VITE_ADMIN_URL` in `.env.local` before starting Vite. If the portal origin changes, update `PORTAL_URL` in Flask.

## Checks

```sh
npm run test:unit -- --run
npx eslint . --ext .vue,.js,.jsx,.cjs,.mjs --ignore-path .gitignore
npm run build
```
