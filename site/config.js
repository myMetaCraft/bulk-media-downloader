window.BMD_ADS_ENABLED = false;
/* The download API is on the same site as the pages, so the sign-in cookie is sent.
   A visitor can override it with /?api=https://your-server
   If this host cannot be reached, the page falls back to the Railway URL. */
window.BMD_API = 'https://api.bulkmediadownloader.com';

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
