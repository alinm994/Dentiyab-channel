"""One-off channel announcement (owner 2026-12-05: pinned post for «فاکتورت را بده»). Sends announce.txt with
tutorial.jpg as one photo post and pins it. Run only by hand (workflow announce.yml)."""
import json
import os
import sys
import time
import urllib.parse
import urllib.request


def call(base, method, data, files=None):
    if files:
        boundary = 'dentiyab' + str(int(time.time() * 1000))
        body = b''
        for k, v in data.items():
            body += f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
        for k, (name, raw) in files.items():
            body += (f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"; filename="{name}"\r\n'
                     f'Content-Type: {"video/mp4" if name.endswith(".mp4") else "image/jpeg"}\r\n\r\n').encode() + raw + b'\r\n'
        body += f'--{boundary}--\r\n'.encode()
        req = urllib.request.Request(f'{base}/{method}', data=body,
                                     headers={'Content-Type': f'multipart/form-data; boundary={boundary}'})
    else:
        req = urllib.request.Request(f'{base}/{method}', data=urllib.parse.urlencode(data).encode())
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            return json.loads(r.read() or b'{}')
    except Exception as exc:                      # never print the token
        return {'ok': False, 'error': f'{type(exc).__name__} ' + getattr(exc, 'read', lambda: b'')()[:300].decode('utf-8', 'replace')}


def main():
    token, chat = os.environ.get('TELEGRAM_BOT_TOKEN', ''), os.environ.get('TELEGRAM_CHANNEL', '')
    if not token or not chat:
        sys.exit('secrets missing')
    if not (chat.startswith(('@', '-')) or chat.lstrip('-').isdigit()):
        chat = '@' + chat
    base = f'https://api.telegram.org/bot{token}'
    text = open('announce.txt', encoding='utf-8').read().strip()
    sent = call(base, 'sendPhoto', {'chat_id': chat, 'caption': text, 'parse_mode': 'HTML'},
                {'photo': ('invoice.jpg', open('invoice-promo.jpg', 'rb').read())})
    if not sent.get('ok'):
        sys.exit('NOT sent: ' + str(sent.get('error') or sent.get('description')))
    mid = sent['result']['message_id']
    print('sent, message', mid)
    pin = call(base, 'pinChatMessage', {'chat_id': chat, 'message_id': mid, 'disable_notification': 'true'})
    print('pinned' if pin.get('ok') else 'NOT pinned: ' + str(pin.get('error') or pin.get('description')))


if __name__ == '__main__':
    main()
