"""Replaces the photo and caption of an already sent channel post (workflow edit.yml, by hand)."""
import json, os, sys, time, urllib.request
from announce import call


def main(mid, image):
    token, chat = os.environ['TELEGRAM_BOT_TOKEN'], os.environ['TELEGRAM_CHANNEL']
    if not (chat.startswith(('@', '-')) or chat.lstrip('-').isdigit()):
        chat = '@' + chat
    base = f'https://api.telegram.org/bot{token}'
    text = open('announce.txt', encoding='utf-8').read().strip()
    media = json.dumps({'type': 'photo', 'media': 'attach://pic', 'caption': text, 'parse_mode': 'HTML'})
    r = call(base, 'editMessageMedia', {'chat_id': chat, 'message_id': mid, 'media': media},
             {'pic': ('pic.jpg', open(image, 'rb').read())})
    print('edited' if r.get('ok') else 'NOT edited: ' + str(r.get('error') or r.get('description')))
    if not r.get('ok'):
        sys.exit(1)
    if os.environ.get('REPIN') == '1':   # only this post pinned
        print('unpin all', call(base, 'unpinAllChatMessages', {'chat_id': chat}).get('ok'))
        print('pin', call(base, 'pinChatMessage', {'chat_id': chat, 'message_id': mid,
                                                   'disable_notification': 'true'}).get('ok'))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
