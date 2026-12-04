import subprocess,time,uno,sys,os
from com.sun.star.beans import PropertyValue
files=[os.path.abspath(f) for f in sys.argv[1:]]
p=subprocess.Popen(['soffice','--headless','--accept=socket,host=localhost,port=2002;urp;','--norestore'])
time.sleep(6)
ctx=uno.getComponentContext()
res=ctx.ServiceManager.createInstanceWithContext('com.sun.star.bridge.UnoUrlResolver',ctx)
for i in range(30):
    try: c=res.resolve('uno:socket,host=localhost,port=2002;urp;StarOffice.ComponentContext');break
    except Exception: time.sleep(1)
desk=c.ServiceManager.createInstanceWithContext('com.sun.star.frame.Desktop',c)
def pv(n,v):
    x=PropertyValue();x.Name=n;x.Value=v;return x
for src in files:
    dst=src[:-5]+'.pdf'
    doc=desk.loadComponentFromURL('file://'+src,'_blank',0,(pv('Hidden',True),))
    idx=doc.getDocumentIndexes()
    for i in range(idx.getCount()): idx.getByIndex(i).update()
    doc.storeToURL('file://'+dst,(pv('FilterName','writer_pdf_Export'),))
    doc.close(True)
try: desk.terminate()
except Exception: pass
p.wait(timeout=30)
