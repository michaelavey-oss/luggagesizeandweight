# Article posting queue

Articles waiting to go live on luggagesizeandweight.com. A scheduled task runs Tuesday and Friday mornings and posts the first article in order.txt whose two pictures are in this folder.

To post an article it:
1. Moves the page and its two pictures into "site-files 2".
2. Adds a Travel help button for it in index.html, just before the "My favorite travel essentials" button.
3. Removes its line from order.txt, commits and pushes to main (Cloudflare Pages deploys automatically).
4. Checks the live page.

Pictures are wide 16:9, saved as JPG about 1400 px wide. Pinterest pins go in "site-files 2/pins/".
