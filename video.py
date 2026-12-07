"""One-off channel video (owner 2026-12-07: «همین را در اینستا و تلگرام منتشر کن»): the «فاکتورت را بده» tutorial
video with video.txt as its caption. Run only by hand (workflow video.yml)."""
import os
import sys

from announce import call


def main():
    token, chat = os.environ.get('TELEGRAM_BOT_TOKEN', ''), os.environ.get('TELEGRAM_CHANNEL', '')
    if not token or not chat:
        sys.exit('secrets missing')
    if not (chat.startswith(('@', '-')) or chat.lstrip('-').isdigit()):
        chat = '@' + chat
    base = f'https://api.telegram.org/bot{token}'
    text = open('video.txt', encoding='utf-8').read().strip()
    sent = call(base, 'sendVideo', {'chat_id': chat, 'caption': text, 'parse_mode': 'HTML', 'width': '1080',
                                    'height': '1920', 'duration': '39', 'supports_streaming': 'true'},
                {'video': ('invoice-tutorial.mp4', open('invoice-tutorial.mp4', 'rb').read()),
                 'thumbnail': ('thumb.jpg', open('invoice-tutorial-thumb.jpg', 'rb').read())})
    if not sent.get('ok'):
        sys.exit('NOT sent: ' + str(sent.get('error') or sent.get('description')))
    print('sent, message', sent['result']['message_id'])


if __name__ == '__main__':
    main()
