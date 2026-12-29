"""Build the text-only upload from the archived revision."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo
import re


def single(z):
    if sum(n.split('/')[-1].lower() == 'skill.md' for n in z.namelist()) != 1:
        raise ValueError('Expected exactly one SKILL.md')


with ZipFile('research.zip') as full:
    single(full)
    data = full.read('fintech-equity-research/docs/copilot.md')
    Path('octagon.html').write_bytes(full.read('fintech-equity-research/docs/octagon.html'))
start, header, body = data.decode().split('---\n', 2)
if start or not body.strip() or re.search(r'https?://|\x00|```', body):
    raise ValueError('Expected standalone instructions')
for field in ('name', 'description', 'compatibility', 'allowed-tools'):
    if len(re.findall(rf'^{field}: [^\s].*$', header, re.M)) != 1:
        raise ValueError(field)
Path('SKILL.md').write_bytes(data)
with ZipFile('copilot-skill.zip', 'w') as out:
    out.writestr(ZipInfo('SKILL.md'), data)
with ZipFile('copilot-skill.zip') as upload:
    single(upload)
    if upload.namelist() != ['SKILL.md'] or upload.read('SKILL.md') != data:
        raise ValueError('Unexpected Copilot contents')
