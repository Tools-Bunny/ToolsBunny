"""Regenerates icons and the social-share image. Run: python3 build/make_assets.py"""
import re,asyncio,os
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
logo=open(f'{R}/build/src/logo.svg').read()
mark=logo[logo.find('<rect'):logo.find('<g transform="translate(140 84)">')]
mark_svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120">{mark}</svg>'
open(f'{R}/assets/favicon.svg','w').write(mark_svg)
og=f'''<html><body style="margin:0;width:1200px;height:630px;background:#fff8f0;font-family:system-ui,sans-serif;color:#2b2540;position:relative;overflow:hidden">
<div style="position:absolute;right:-120px;top:-120px;width:520px;height:520px;border-radius:50%;background:#d9ccff"></div>
<div style="position:absolute;right:140px;bottom:-90px;width:300px;height:300px;border-radius:50%;background:#c4f0dc"></div>
<div style="position:absolute;left:72px;top:64px;width:460px">{logo.replace('<svg ','<svg style="width:100%;height:auto" ',1)}</div>
<div style="position:absolute;left:72px;top:230px;width:760px;font-weight:800;font-size:84px;line-height:1.02;letter-spacing:-1px">Miss the call.<br>Still win the job.</div>
<div style="position:absolute;left:72px;top:470px;width:760px;font-size:32px;font-weight:600">Lead follow-up for US home-service businesses</div>
<div style="position:absolute;left:72px;top:540px;background:#ff7a59;border:4px solid #2b2540;border-radius:99px;padding:10px 28px;font-size:28px;font-weight:700">30-Day Free Trial</div>
<div style="position:absolute;right:72px;bottom:48px;font-size:28px;font-weight:700">toolsbunny.com</div></body></html>'''
msvg=mark_svg.replace("<svg ",'<svg style="width:100%;height:100%" ',1)
mk='<html><body style="margin:0;background:#fff8f0"><div style="width:100vw;height:100vh">'+msvg+'</div></body></html>'
with sync_playwright() as p:
    b=p.chromium.launch()
    def shot(html,path,w,h,dsf=1,transparent=False):
        pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=dsf);pg.set_content(html);pg.screenshot(path=path,omit_background=transparent);pg.close()
    shot(og,f'{R}/assets/og.png',1200,630)
    shot(mk,f'{R}/assets/apple-touch-icon.png',180,180)
    shot(mk,f'{R}/assets/icon-192.png',192,192)
    shot(mk,f'{R}/assets/icon-512.png',512,512)
    shot(mk,f'{R}/assets/logo.png',512,512)
    b.close()
open(f'{R}/assets/manifest.webmanifest','w').write('{"name":"ToolsBunny","short_name":"ToolsBunny","start_url":"/","display":"browser","background_color":"#fff8f0","theme_color":"#2b2540","icons":[{"src":"/assets/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"/assets/icon-512.png","sizes":"512x512","type":"image/png"}]}\n')
print('assets ok')
