/* Optional settings for the GitHub Pages site.
   The download API defaults to the Railway server. Uncomment the next line
   to send jobs somewhere else (no trailing slash). A visitor can also open
   the page as /?api=https://your-server
*/
// window.BMD_API = 'https://bulk-media-downloader-production.up.railway.app';

/* FastSpring Store Builder. Both values are public. Leave them empty until
   the store is approved: the pricing buttons then stay "Coming soon".
   store: the popup storefront path, for example
   "yourstore.onfastspring.com/popup-yourstore"
   monthly / yearly: the product paths, for example "premium-monthly"
   The webhook secret does not go here. */
window.BMD_FASTSPRING = {
  store: "",
  monthly: "",
  yearly: ""
};
