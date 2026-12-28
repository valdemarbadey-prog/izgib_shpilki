from zipfile import ZipFile
from xml.etree import ElementTree as ET
with ZipFile("Расчет_шпильки_подмости.odt") as z:
 root=ET.fromstring(z.read("content.xml"))
 ns={"office":"urn:oasis:names:tc:opendocument:xmlns:office:1.0","text":"urn:oasis:names:tc:opendocument:xmlns:text:1.0"}
 ot=root.find(".//office:text",ns)
 for i in [3,4,5,6,7,10,12,31,32]:
  e=list(ot)[i]
  print("IDX",i,"ATTR",e.attrib,"XML",ET.tostring(e,encoding="unicode")[:2500])
