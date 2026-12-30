"""Put the template, pictures, videos, fonts and KJV verses into one HTML file. Run by build.sh."""
import json,base64,re,sys
from PIL import Image
H,R,W=[p.rstrip('/')+'/' for p in sys.argv[1:4]]
def cover(p,o,w=1920,h=1080,cy=.5,q=82):
    m=Image.open(p).convert('RGB');s=max(w/m.width,h/m.height);m=m.resize((round(m.width*s),round(m.height*s)),Image.LANCZOS)
    y=int((m.height-h)*cy);x=(m.width-w)//2;m.crop((x,y,x+w,y+h)).save(W+'a/'+o,quality=q,progressive=True)
for f in('hills','stream','room'):cover(W+f'raw/{f}.png',f+'.jpg',q=78)
cover(W+'stages/05_canoe.png','autumn.jpg',q=78)   # before the falling leaves, which cross the words
B=R+'backgrounds/'
cover(B+'calvary_land.jpg','calvary.jpg',1600,900);cover(B+'tomb_land.jpg','tomb.jpg',1600,900,.45);cover(B+'morning_land.jpg','morning.jpg',1600,900);cover(B+'mountain.jpg','mist.jpg',720,1080)
Image.open(B+'meadow.jpg').convert('RGB').save(W+'a/meadow.jpg',quality=80)
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
def v(book,c,a,z=None):
    d=json.load(open(R+'bible/'+book.replace(' ','')+'.json'));vs=d['chapters'][c-1]['verses']
    assert int(vs[a-1]['verse'])==a
    return ' '.join(x['text'].strip() for x in vs[a-1:(z or a)])
name=lambda k:'Psalm' if k=='Psalms' else k
src=open(R+'index.html').read();blk=src[src.index('const VOD=['):];blk=blk[:blk.index('];')]
vod=[(m[0],int(m[1]),int(m[2])) for m in re.findall(r"\{b:'([^']+)',c:(\d+),v:(\d+)\}",blk)];assert len(vod)==blk.count('{b:'),(len(vod),blk.count('{b:'))
VOD=[[f'{name(k)} {c}:{n}',v(k,c,n)] for k,c,n in vod]
def card(k,c,a,z,pic,side):return dict(r=f'{name(k)} {c}:{a}'+(f'-{z}' if z else ''),t=v(k,c,a,z),pic=pic,side=side)
VS=[card('Psalms',121,1,2,'hills','sky'),card('Romans',5,8,None,'calvary','left'),card('Ecclesiastes',3,1,None,'autumn','gap'),card('Matthew',28,6,None,'tomb','left'),card('Psalms',23,1,3,'stream','bottom')]
A={k:f'data:image/jpeg;base64,'+b(W+f'a/{k}.jpg') for k in 'autumn calvary hills meadow mist morning room stream tomb'.split()}
A['logo']='data:image/png;base64,'+b(H+'logo.png')
for k in('paint','walk'):A[k]='data:video/webm;base64,'+b(W+f'a/{k}.webm')
F=''.join(f'@font-face{{font-family:"{n}";font-weight:{w};src:url(data:font/woff2;base64,{b(W+"f/"+p)}) format("woff2")}}\n' for n,w,p in [('IM Fell English',400,'im-fell-english/package/files/im-fell-english-latin-400-normal.woff2'),('Crimson Pro',400,'crimson-pro/package/files/crimson-pro-latin-400-normal.woff2'),('Crimson Pro',500,'crimson-pro/package/files/crimson-pro-latin-500-normal.woff2'),('Crimson Pro',600,'crimson-pro/package/files/crimson-pro-latin-600-normal.woff2'),('Inter',500,'inter/package/files/inter-latin-500-normal.woff2'),('Inter',600,'inter/package/files/inter-latin-600-normal.woff2')])
h=open(H+'template.html').read().replace("img('calm'","img('morning'")
for k,x in(('/*FONTS*/',F),('/*ASSETS*/',json.dumps(A)),('/*VOD*/',json.dumps(VOD,ensure_ascii=False)),('/*VERSES*/',json.dumps(VS,ensure_ascii=False))):
    assert h.count(k)==1,k;h=h.replace(k,x)
open(W+'church-tv-preview.html','w').write(h);print(len(h)//1024,'KB',len(VOD),'daily verses');[print(x['r'],x['t']) for x in VS]
