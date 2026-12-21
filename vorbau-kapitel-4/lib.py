"""Hilfen zum Erzeugen der Seiten (JSON ist gültiges YAML). Texte als "Deutsch ‖ English"."""
import json,os,re
SEP=' ‖ '
def b(s):
    if isinstance(s,dict): return s
    if SEP not in s and re.fullmatch(r'[\d\s/.,–-]+',s): return {'de':s,'en':s}
    if SEP not in s: raise ValueError('kein ‖: '+s[:60])
    d,e=s.split(SEP,1); return {'de':d.strip(),'en':e.strip()}
def text(s): return {'type':'text','text':b(s)}
def sec(i,title,blocks): return {'type':'section','id':i,'title':b(title),'blocks':blocks}
def note(title,blocks): return {'type':'note','title':b(title),'blocks':blocks if isinstance(blocks,list) else [text(blocks)]}
def example(title,blocks): return {'type':'example','title':b(title),'blocks':blocks if isinstance(blocks,list) else [text(blocks)]}
def defn(term,expl): return {'type':'definition','term':b(term),'explanation':b(expl)}
def table(caption,header,rows,rh=True):
    t={'type':'table','caption':b(caption),'rows':[[b(c) for c in r] for r in rows]}
    if header: t['header']=[b(c) for c in header]
    if rh: t['rowHeaders']=True
    return t
def card(rows):
    return table('Quellenkärtchen ‖ Source card',['Frage ‖ Question','Antwort ‖ Answer'],rows)
def fig(image,alt,cap,source,licence='CC0-1.0',**k):
    if isinstance(k.get('author'),str) and SEP in k['author']: k['author']=b(k['author'])
    return {'type':'figure','image':image,'alt':b(alt),'caption':b(cap),'source':b(source) if SEP in source else source,'licence':licence,**k}
def lfig(image,alt,cap,labels,source='eigene Zeichnung ‖ own drawing',licence='CC0-1.0',legend=True):
    return {'type':'labelled-figure','image':image,'alt':b(alt),'caption':b(cap),'legend':legend,'source':b(source),'licence':licence,
      'labels':[{'marker':m,'x':x,'y':y,'text':b(t)} for m,x,y,t in labels]}
def quote(t,author,work,year,source,licence='gemeinfrei'):
    return {'type':'quote','text':b(t),'origin':{'author':b(author),'work':b(work),'year':year},'source':b(source),'licence':licence}
def opts(lst): return [{'text':b(t),'correct':c,'info':b(i)} for t,c,i in lst]
OVR={}
def _q(t,i,q,expl,hint,material,**k):
    if i in OVR: return OVR[i]
    d={'type':t,'id':i,'text':b(q),**k,'explanation':b(expl)}
    if hint: d['hint']=b(hint)
    if material: d['material']=material
    return d
def _e(o,expl):
    if expl: return expl
    ps=[b(i) for _,c,i in o if c]
    return {'de':' '.join(p['de'] for p in ps),'en':' '.join(p['en'] for p in ps)}
def sc(i,q,o,expl=None,hint=None,material=None): expl=_e(o,expl); return _q('single-choice',i,q,expl,hint,material,options=opts(o))
def mc(i,q,o,expl=None,hint=None,material=None): expl=_e(o,expl); return _q('multiple-choice',i,q,expl,hint,material,options=opts(o))
def tf(i,q,a,expl,hint=None,material=None): return _q('true-false',i,q,expl,hint,material,answer=a)
def num(i,q,a,expl,tol=0,unit=None,hint=None,material=None,mistakes=None):
    k={'answer':a,'tolerance':tol}
    if unit: k['unit']=b(unit)
    if mistakes: k['mistakes']=[{'answer':x,'message':b(m)} for x,m in mistakes]
    return _q('number',i,q,expl,hint,material,**k)
def order(i,q,items,expl,hint=None,material=None):
    assert not any(re.search(r'\d',x) for x in items),'Ziffer in ordering: '+i
    return _q('ordering',i,q,expl,hint,material,items=[b(x) for x in items])
def match(i,q,pairs,expl,distr=None,hint=None,material=None):
    k={'pairs':[{'left':b(l),'right':b(r)} for l,r in pairs]}
    if distr: k['distractors']=[b(x) for x in distr]
    return _q('matching',i,q,expl,hint,material,**k)
ZT=dict(ur='Ur­ge­schich­te ‖ Pre­his­tory',antike='Antike ‖ Ancient times',mittelalter='Mittel­alter ‖ Middle Ages',neuzeit='Neuzeit ‖ Modern times',
 schrift='ca. 3000 v. Chr. ‖ about 3000 BC',christi='Christi Geburt ‖ Birth of Christ',heute='heute ‖ today',vChr='v. Chr. ‖ BC',
 ereignisse='Eingetragen: ‖ Marked:',davor='Davor schon eingetragen: ‖ Already marked before:',
 massstab='Maßstab: große Zeitleiste ‖ Scale: big timeline',kaestchen='Ein Kästchen ist ein Jahrzehnt. ‖ One box is one decade.')
def zeit(von,bis,name,ev,frueher,satz,nojs):
    return {'type':'vue-component','component':'ZeitstrahlAnzeige','props':{'massstab':'gross',
     'abschnitt':{'von':von,'bis':bis,'name':b(name)},
     'frueher':[{'name':b(n),'jahr':j} for n,j in frueher],
     'ereignisse':[{'name':b(n),'jahr':j} for n,j in ev],
     'texte':{**{k:b(v) for k,v in ZT.items()},'satz':b(satz)}},'nojs':b(nojs)}
KT=dict(staende='Stand der Karte ‖ Stage of the map',gebiete='Gebiete: ‖ Areas:',orte='Orte: ‖ Places:',neu='neu ‖ new',neuLegende='Neu: ‖ New:',
 schmal='Die Kürzel stehen in der Karte, die Namen in der Liste. ‖ The letters are in the map, the names in the list.',
 karte='Karte von Deutschland (vereinfacht). ‖ Map of Germany (simplified).')
def karte(staende,start,nojs):
    return {'type':'vue-component','component':'KarteAnzeige','props':{'grundkarte':{'data':'deutschland-grundkarte'},'gebiete':{'data':'deutschland-gebiete'},
     'orte':{'data':'deutschland-orte'},'start':start,
     'staende':[{'id':i,'name':b(n),'gebiete':g,'orte':o,'satz':b(s)} for i,n,g,o,s in staende],
     'texte':{k:b(v) for k,v in KT.items()}},'nojs':b(nojs)}
def write(path,title,desc,blocks,comps=None,recap=None):
    d={'title':b(title),'description':b(desc)}
    if recap: d['recap']=recap
    else: d['competencies']=comps
    d['blocks']=blocks
    os.makedirs(os.path.dirname(path),exist_ok=True)
    open(path,'w').write('# yaml-language-server: $schema=../../node_modules/@lernapps/app-templates/runtime/explainer/explainer.v2.schema.json\n'+json.dumps(d,ensure_ascii=False,indent=2)+'\n')
