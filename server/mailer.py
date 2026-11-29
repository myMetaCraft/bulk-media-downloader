"""Send the sign-in email. Resend is used when RESEND_API_KEY is set.
Cloudflare Email Sending is used only when Resend is unset and both Cloudflare
variables are set. When neither provider is configured, the server logs an error.
In local development the link is also printed to the server log.
"""
import json
import os
import urllib.request


def configured():
    if os.environ.get('RESEND_API_KEY', '').strip():
        return 'resend'
    if os.environ.get('CLOUDFLARE_ACCOUNT_ID', '').strip() and os.environ.get('CLOUDFLARE_EMAIL_API_TOKEN', '').strip():
        return 'cloudflare'
    return ''


def production():
    if os.environ.get('ENV', '').strip().lower() == 'production':
        return True
    return bool(os.environ.get('RAILWAY_ENVIRONMENT') or os.environ.get('RAILWAY_PROJECT_ID'))


def from_address():
    return os.environ.get('EMAIL_FROM', '').strip() or 'no-reply@bulkmediadownloader.com'


def message(email, link):
    text = (
        'Sign in to Bulk Media Downloader\n\n'
        'Use this link to sign in. It expires in 15 minutes and works only once.\n\n'
        f'{link}\n\n'
        'If you did not ask for this email, you can ignore it.\n'
    )
    html = (
        '<p>Sign in to Bulk Media Downloader.</p>'
        '<p>This link expires in 15 minutes and works only once.</p>'
        f'<p><a href="{link}">{link}</a></p>'
        '<p>If you did not ask for this email, you can ignore it.</p>'
    )
    return {
        'to': email,
        'from': from_address(),
        'subject': 'Sign in to Bulk Media Downloader',
        'text': text,
        'html': html,
    }


def _post(url, payload, token, opener):
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode(),
        headers={'Authorization': 'Bearer ' + token, 'Content-Type': 'application/json'})
    open_fn = opener or urllib.request.urlopen
    with open_fn(req, timeout=20) as resp:
        resp.read()


def send(email, link, opener=None):
    """Return 'sent', 'logged', or 'unconfigured'."""
    body = message(email, link)
    which = configured()
    if which == 'cloudflare':
        account = os.environ['CLOUDFLARE_ACCOUNT_ID'].strip()
        _post(
            f'https://api.cloudflare.com/client/v4/accounts/{account}/email/sending/send',
            {'to': body['to'], 'from': body['from'], 'subject': body['subject'], 'text': body['text'], 'html': body['html']},
            os.environ['CLOUDFLARE_EMAIL_API_TOKEN'].strip(), opener)
        return 'sent'
    if which == 'resend':
        _post(
            'https://api.resend.com/emails',
            body, os.environ['RESEND_API_KEY'].strip(), opener)
        return 'sent'
    print('email sending is not configured: set RESEND_API_KEY', flush=True)
    if production():
        return 'unconfigured'
    print(f'magic link for {email}: {link}', flush=True)
    return 'logged'
