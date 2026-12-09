# Tao of Chef – menu (view-only)

The page guests see when they scan the QR code: https://yc5185.github.io/QRCode/

- `index.html` – the menu page (generated, don't edit by hand)
- `menu.json` – the menu (from the printed menu photos). Edit dishes and prices here, then run `node tools/build.js menu.json index.html`.
- `menu-qr.png`, `qr-card.html` – the QR code and a printable table card.
