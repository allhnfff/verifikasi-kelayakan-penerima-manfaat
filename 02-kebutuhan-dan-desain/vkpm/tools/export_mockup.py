#!/usr/bin/env python3
"""Ekspor mockup ke HTML, PNG, dan SVG vektor (via PDF -> pdftocairo). Output: ../Wireframe/{html,png,svg}"""
import os, subprocess, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_mockup as G
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'Wireframe')
ORDER = ['umum-1-login','umum-2-beranda','umum-3-tabel','umum-4-formulir','vkpm-01-penugasan','vkpm-02-hasil-survei','vkpm-03-luring','vkpm-04-kriteria','vkpm-05-penilaian','vkpm-06-asnaf','vkpm-07-keputusan','vkpm-08-keberatan','vkpm-09-verifikasi-ulang','vkpm-10-rekap','vkpm-11-peran']
for d in ('html','png','svg'): os.makedirs(os.path.join(OUT,d),exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    for i,name in enumerate(ORDER,1):
        html,h = G.M[name]
        base='%02d-%s'%(i,name)
        open(os.path.join(OUT,'html',base+'.html'),'w').write(html)
        pg = b.new_page(viewport={'width':1100,'height':h}, device_scale_factor=2)
        pg.set_content(html); pg.wait_for_timeout(150)
        pg.screenshot(path=os.path.join(OUT,'png',base+'.png'), full_page=True)
        hh = pg.evaluate('document.documentElement.scrollHeight')
        pdf = os.path.join(OUT,'svg',base+'.pdf')
        pg.pdf(path=pdf, width='1100px', height='%dpx'%(hh+1), print_background=True, margin={'top':'0','bottom':'0','left':'0','right':'0'}, page_ranges='1')
        pg.close()
        subprocess.run(['pdftocairo','-svg',pdf,os.path.join(OUT,'svg',base+'.svg')],check=True)
        os.remove(pdf)
    b.close()
print('ok')
