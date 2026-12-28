from zipfile import ZipFile
from xml.etree import ElementTree as ET
p="Расчет_шпильки_подмости.odt"
with ZipFile(p) as z:
 print("ZIP MEMBERS", z.namelist())
 root=ET.fromstring(z.read("content.xml"))
 ns={"office":"urn:oasis:names:tc:opendocument:xmlns:office:1.0","text":"urn:oasis:names:tc:opendocument:xmlns:text:1.0"}
 ot=root.find(".//office:text",ns)
 for i,ch in enumerate(list(ot)):
  s=" ".join("".join(ch.itertext()).split())
  print("PARA",i,ch.tag.split("}")[-1],repr(s[:350]))
 for n in z.namelist():
  if n.startswith("Dialogs/") or n.startswith("Basic/"):
   print("\\n---",n,"---\\n",z.read(n).decode("utf-8","replace")[:16000])
