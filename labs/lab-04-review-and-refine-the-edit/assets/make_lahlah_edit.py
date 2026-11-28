#!/usr/bin/env python3
"""Build lahlah-edit.json from a folder of exported shots, for LahLah Video.

Export the shots from Flova (Export > project files, or the CapCut draft ZIP),
save them in one folder named in shot order (S01-SH01.mp4, S01-SH02.mp4 ...),
then run:

  python3 make_lahlah_edit.py <folder> --title "Kopi & Coins Ep1" \
      [--platform tiktok] [--captions captions.srt] [--music music.mp3] \
      [--endcard "Start your rainy-day tin this payday. For general education only. Not financial advice."]

It writes <folder>/lahlah-edit.json. Open it in LahLah Video with
File > Open edit... (or let Claude call open_handoff). Each clip starts at
its full length: set trim_in/trim_out from the storyboard timings, or trim in
the editor. The key "higgsfield_project" is required by the lahlah-edit/1
schema and here simply names the Flova project. Needs ffprobe (FFmpeg).
"""
import argparse
import json
import re
import subprocess
from pathlib import Path


def probe(path):
    out = subprocess.run(
        ['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
         'stream=r_frame_rate:format=duration', '-of', 'json', str(path)],
        capture_output=True, text=True, check=True).stdout
    j = json.loads(out)
    num, den = j['streams'][0]['r_frame_rate'].split('/')
    return float(j['format']['duration']), round(float(num) / float(den), 3)


def srt(path):
    def t(s):
        h, m, rest = s.replace(',', '.').split(':')
        return round(int(h) * 3600 + int(m) * 60 + float(rest), 3)
    caps = []
    for block in Path(path).read_text(encoding='utf-8-sig').split('\n\n'):
        lines = [l for l in block.strip().splitlines() if l.strip()]
        if len(lines) >= 3 and '-->' in lines[1]:
            a, b = [x.strip() for x in lines[1].split('-->')]
            caps.append({'start': t(a), 'end': t(b),
                         'text': ' '.join(lines[2:])})
    return caps


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('folder')
    ap.add_argument('--title', required=True)
    ap.add_argument('--platform', default='tiktok',
                    choices=['tiktok', 'youtube', 'youtube-shorts', 'reels',
                             'microdrama'])
    ap.add_argument('--captions')
    ap.add_argument('--music')
    ap.add_argument('--endcard', default='')
    a = ap.parse_args()

    folder = Path(a.folder).resolve()
    shots = sorted(p for p in folder.glob('*.mp4')
                   if re.match(r'S\d{2}-SH\d{2}', p.stem))
    if not shots:
        raise SystemExit('No shots named like S01-SH01.mp4 in ' + str(folder))
    clips, rates = [], set()
    for i, p in enumerate(shots):
        dur, fps = probe(p)
        rates.add(fps)
        scene, shot = int(p.stem[1:3]), int(p.stem[6:8])
        clips.append({'id': p.stem[:8], 'scene': scene, 'shot': shot,
                      'src': p.name, 'duration': round(dur, 3),
                      'trim_in': 0, 'trim_out': round(dur, 3),
                      'transition_in': 'cut',
                      'caption': a.endcard if i == len(shots) - 1 else '',
                      'voiceover': ''})
    spec = {'schema': 'lahlah-edit/1', 'title': a.title,
            'platform': a.platform,
            'aspect': '16:9' if a.platform == 'youtube' else '9:16',
            'fps': max(rates),
            'higgsfield_project': {'name': a.title + ' (made in Flova)',
                                   'url': 'https://www.flova.ai/'},
            'clips': clips,
            'audio': ([{'src': a.music, 'start': 0, 'volume': 0.3,
                        'type': 'music'}] if a.music else []),
            'captions': srt(a.captions) if a.captions else []}
    out = folder / 'lahlah-edit.json'
    out.write_text(json.dumps(spec, indent=1, ensure_ascii=False))
    total = sum(c['duration'] for c in clips)
    print(f'{out}: {len(clips)} shots, {total:.1f} s, {spec["fps"]} fps'
          + (f' (mixed rates {sorted(rates)}: check in the editor)'
             if len(rates) > 1 else ''))


if __name__ == '__main__':
    main()
