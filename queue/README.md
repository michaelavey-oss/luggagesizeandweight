# Article posting queue

Articles waiting to go live on luggagesizeandweight.com. A scheduled task runs Tuesday and Friday mornings and posts the first article in order.txt whose two pictures are in this folder.

To post an article it:
1. Moves the page and its two pictures into "site-files 2".
2. Adds a Travel help button for it in index.html, just before the "My favorite travel essentials" button.
3. Removes its line from order.txt, commits and pushes to main (Cloudflare Pages deploys automatically).
4. Checks the live page.

Pictures are wide 16:9, saved as JPG about 1400 px wide. Pinterest pins go in "site-files 2/pins/".

## Pins (added Dec 23, 2026)
Name pins after picture 1: pin-cruise-luggage-1.jpg / -2.jpg and pin-mexico-packing-1.jpg / -2.jpg. Tall photos without text go in as pinphoto-NAME-1.jpg / -2.jpg.
Headlines: cruise 1 "What Luggage to Bring on a Cruise", cruise 2 "Your Cruise Boarding Day Bag"; Mexico 1 "Packing for Mexico", Mexico 2 "Don't Pack a Vape for Mexico".

## Paired articles (Mike, Dec 24, 2026)
A topic gets one article on each site, each with its own angle and words, sharing the same photos, posted the same day. Keep the pair at the same position in both queues. Each links to the other. Pins: luggage board for this site, money board for globalmoneytool.
