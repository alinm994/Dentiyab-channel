"""One-off channel video (owner 2026-12-07: «همین را در اینستا و تلگرام منتشر کن»): the «فاکتورت را بده» tutorial
video with video.txt as its caption. Run only by hand (workflow video.yml).
Other videos: input «item» = file name without .mp4 (owner 2026-12-10: the Denfil reel, item reel-denfil)."""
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
    item = os.environ.get('VIDEO_ITEM') or 'invoice-tutorial'      # <item>.mp4, <item>-thumb.jpg, <item>.txt
    caption = 'video.txt' if item == 'invoice-tutorial' else item + '.txt'
    duration = {'invoice-tutorial': '39'}.get(item, os.environ.get('VIDEO_SECONDS', '30'))
    text = open(caption, encoding='utf-8').read().strip()
    sent = call(base, 'sendVideo', {'chat_id': chat, 'caption': text, 'parse_mode': 'HTML', 'width': '1080',
                                    'height': '1920', 'duration': duration, 'supports_streaming': 'true'},
                {'video': (item + '.mp4', open(item + '.mp4', 'rb').read()),
                 'thumbnail': ('thumb.jpg', open(item + '-thumb.jpg', 'rb').read())})
    if not sent.get('ok'):
        sys.exit('NOT sent: ' + str(sent.get('error') or sent.get('description')))
    print('sent, message', sent['result']['message_id'])


if __name__ == '__main__':
    main()
