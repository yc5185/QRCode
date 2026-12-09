# Tao of Chef – menu (view-only)

The page guests see when they scan the QR code: https://yc5185.github.io/QRCode/

- `index.html` – shows the menu pages as images, in order, with logo and a ☰ table of contents (edit the list there if pages change)
- `logo.jpg` – restaurant logo
- `pages/page-01.jpg` … `page-12.jpg` – the menu pages (1–12 rendered from the original menu PDF). To change a page, replace its image; to add one, add the image and a line in `index.html`.
- `vendor/page-flip.browser.js` – book page-turn effect (StPageFlip, MIT licence)
- `menu-qr.png`, `qr-card.html` – the QR code and a printable table card.
