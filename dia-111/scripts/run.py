import sys,base64,json,subprocess,os,time
from playwright.sync_api import sync_playwright
b6=lambda f:base64.b64encode(open(f,'rb').read()).decode()
def page(p,fmt):
    b=p.chromium.launch(args=['--allow-file-access-from-files','--no-sandbox']);pg=b.new_page()
    pg.on('pageerror',lambda e:print('ERR',e));pg.on('console',lambda m:print('LOG',m.text))
    I={'logo':'logo-color.png','pulgar':'mascota-pulgar.png','frontal':'mascota-frontal.png'}
    html="<style>@font-face{font-family:B;font-weight:800;src:url(data:font/woff2;base64,%s)}@font-face{font-family:E;src:local('Noto Color Emoji')}body{margin:0}</style><body><script>window.FMT='%s';const TLD=%s;const IMGS=%s;\n%s</script>"%(b6('baloo-2-latin-800-normal.woff2'),fmt,open('tl.json').read(),json.dumps({k:'data:image/png;base64,'+b6(v) for k,v in I.items()}),open('main.js').read())
    pg.set_content(html);pg.evaluate('window.ready');return b,pg
if __name__=='__main__':
    with sync_playwright() as p:
        if sys.argv[1]=='stills':
            fmt=sys.argv[2];b,pg=page(p,fmt);os.makedirs('st',exist_ok=True)
            for t in sys.argv[3].split(','):
                open(f'st/{fmt}_{float(t):05.1f}.jpg','wb').write(base64.b64decode(pg.evaluate('t=>shot(t)',float(t))))
        elif sys.argv[1]=='portada':
            for fmt in('movil','pc'):
                b,pg=page(p,fmt);open(f'portada_{fmt}.jpg','wb').write(base64.b64decode(pg.evaluate('portada()')))
                if fmt=='movil':b.close()
        else:
            fmt,a,z=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);b,pg=page(p,fmt);o=f'{fmt}_{a:04d}'
            f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o+'.tmp.mp4'],stdin=subprocess.PIPE)
            t0=time.time()
            for n in range(a,z): f.stdin.write(base64.b64decode(pg.evaluate('t=>shot(t)',n/30)))
            f.stdin.close();assert f.wait()==0;os.rename(o+'.tmp.mp4',o+'.mp4');print(o,time.time()-t0)
        b.close()
