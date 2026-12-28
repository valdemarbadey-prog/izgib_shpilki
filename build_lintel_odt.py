#!/usr/bin/env python3
from zipfile import ZipFile, ZIP_DEFLATED
from pathlib import Path
from xml.etree import ElementTree as ET
from html import escape
import re

SRC = Path("Расчет_шпильки_подмости.odt")
OUT = Path("Расчет_рядовой_кирпичной_перемычки.odt")
NS = {
 "office":"urn:oasis:names:tc:opendocument:xmlns:office:1.0",
 "text":"urn:oasis:names:tc:opendocument:xmlns:text:1.0",
 "draw":"urn:oasis:names:tc:opendocument:xmlns:drawing:1.0",
}
for p,u in NS.items(): ET.register_namespace(p,u)
T = "{%s}" % NS["text"]

items = [
("h","ИСХОДНЫЕ ДАННЫЕ"),
("p","Расчётный пролёт перемычки l = [l] м; толщина стены b = [b] м; высота кладки перемычки hk = [hk] м (не менее четырёх рядов)."),
("p","Кладка: полнотелый керамический кирпич условной марки М100 на растворе М50. Объёмный вес γ = [gamma] кН/м³. Расчётное сопротивление кладки R = [R] МПа; коэффициент φ₁ = [phi1]. Коэффициент d/c = [kd]."),
("p","Учитывается только собственный вес кладки перемычки. Нагрузки от перекрытий, балок, прогонов и вышележащей кладки не приложены. Простенки достаточной ширины предполагаются; проверка углового простенка и среза у пят в этот расчёт не входит."),
("h","1. НОРМАТИВНЫЕ И КОНСТРУКТИВНЫЕ УСЛОВИЯ"),
("p","Расчётная схема — рядовая кирпичная перемычка, работающая как арка без затяжки. Методика: Пособие по проектированию каменных и армокаменных конструкций к СНиП II-22-81 (ЦНИИСК, 1989), пп. 7.188–7.195; проверка сжатой части сечения — по формулам п. 4.7 СНиП II-22-81*. Методические положения необходимо сопоставить с действующей редакцией СП 15.13330.2020."),
("p","По табл. 20 Пособия для кирпича марки 75 и выше на растворе М50–М100 предельный пролёт рядовой перемычки составляет 2,0 м. Минимальная высота по п. 7.190 — не менее 0,25l и не менее четырёх рядов кладки."),
("eq","l = [l] м ≤ 2,00 м; hk = [hk] м."),
("p","Пункт 7.191 предусматривает растворную постель толщиной 20–30 мм под нижним рядом и не менее 0,2 см² арматуры на каждые 13 см толщины стены. Принятие раствора М50 как раствора требуемой повышенной прочности подлежит отдельному подтверждению проектом."),
("h","2. ОПРЕДЕЛЕНИЕ УСИЛИЙ В ПЕРЕМЫЧКЕ"),
("p","При отсутствии нагрузки от перекрытий и иных конструкций, кроме собственного веса, по примечанию 2 к табл. 22 принимается c = l/3."),
("eq","c = l / 3 = [l] / 3 = [c] м."),
("p","Для раствора М50 по табл. 22 принимается d = 0,12c. В общем случае коэффициент d/c выбирается по фактической марке раствора."),
("eq","d = kd · c = [kd] · [c] = [d] м."),
("eq","e₀ = c / 2 − d = [e0] м."),
("p","Погонная нагрузка от собственного веса кладки перемычки:"),
("eq","q = γ · b · hk = [gamma] · [b] · [hk] = [q] кН/м."),
("p","Максимальный изгибающий момент определён как для свободно опёртой балки под равномерно распределённой нагрузкой:"),
("eq","M = q · l² / 8 = [M] кН·м."),
("p","Горизонтальный распор перемычки без затяжки по п. 7.193:"),
("eq","H = M / (c − 2d) = [H] кН."),
("h","3. ПРОВЕРКА ПРОЧНОСТИ КЛАДКИ В ЗАМКЕ И У ПЯТ"),
("p","Для проверки принято расчётное сечение шириной b и высотой c. Площадь сечения:"),
("eq","A = b · c = [A] м²."),
("p","Площадь сжатой части сечения по формуле (14):"),
("eq","Ac = A · (1 − 2e₀/c) = [Ac] м²."),
("eq","hc = c − 2e₀ = [hc] м;   ω = 1 + e₀/c = [omega]."),
("p","Несущая способность сжатой части по п. 4.7 СНиП II-22-81*:"),
("eq","Nрд = mg · φ₁ · R · Ac · ω = [Nrd] кН (mg = 1,0)."),
("eq","H = [H] кН ≤ Nрд = [Nrd] кН — [check]."),
("p","Коэффициент использования по горизонтальному распору: η = H/Nрд = [eta]. Коэффициент φ₁ должен быть определён по фактическому виду кирпича, способу прессования, гибкости и табличным значениям φ и φc; в диалоге задаётся расчётное значение."),
("h","4. КОНСТРУКТИВНОЕ АРМИРОВАНИЕ"),
("p","Минимальная площадь арматуры по п. 7.191 Пособия:"),
("eq","As,min = 0,2 · (100b) / 13 = [Asmin] см²."),
("p","Количество стержней определено из условия не менее одного стержня на каждые 130 мм толщины стены: n = [nbar]. Принимается [nbar]Ø6, As = [As6] см² ≥ As,min. Арматуру уложить в растворную постель толщиной 20–30 мм под нижним рядом кладки. Она является конструктивной и не рассматривается как затяжка, воспринимающая распор."),
("h","5. ЗАКЛЮЧЕНИЕ"),
("p","При введённых исходных данных расчётная проверка кирпичной перемычки по принятой арочной схеме: [check]. Расчёт применим только при отсутствии нагрузок от перекрытий, балок и других конструкций, а также при подтверждении принятых характеристик кладки."),
("note","Расчётный пример не заменяет проверку по действующей нормативной документации. Значения R и φ₁ являются вводимыми параметрами и должны быть назначены по фактическим маркам кирпича и раствора, способу прессования и применимым таблицам норм."),
("note","Для перемычки у угла здания дополнительно проверить угловой простенок на совместное действие вертикальной силы и распора H, а также срез у пят по п. 7.195 Пособия. Без размеров простенка эта проверка не выполнена."),
("note","При наличии нагрузок от перекрытий, балок, прогонов, вышележащей кладки или сосредоточенных воздействий требуется отдельный расчёт с учётом этих нагрузок. Расчётная высота c и распор H в таком случае изменятся."),
]

def para(kind, value):
    style = {"h":"P7","p":"P6","eq":"P8","note":"P6"}[kind]
    e = ET.Element(T+"p", {T+"style-name":style})
    e.text = value
    return e

def replace_text_recursive(node, old, new):
    if node.text and old in node.text: node.text=node.text.replace(old,new)
    if node.tail and old in node.tail: node.tail=node.tail.replace(old,new)
    for c in list(node): replace_text_recursive(c,old,new)

with ZipFile(SRC,"r") as zin:
    files={n:zin.read(n) for n in zin.namelist()}

root=ET.fromstring(files["content.xml"])
ot=root.find(".//office:text",NS)
children=list(ot)
if len(children)<33: raise RuntimeError("Unexpected source template structure")
# Preserve original graphical title block, its embedded button and page frame.
replace_text_recursive(children[3],"РАСЧЁТ ШПИЛЬКИ НА ИЗГИБ","РАСЧЁТ РЯДОВОЙ КИРПИЧНОЙ ПЕРЕМЫЧКИ")
replace_text_recursive(children[4],"И МЕСТНОЕ СМЯТИЕ БЕТОНА","")
# Replace only the old calculation body. Keep forms, declarations, graphical title,
# footer/stamp, page styles, configuration, dialogs and embedded library.
for e in children[5:31]: ot.remove(e)
insert_at=list(ot).index(children[31]) if children[31] in list(ot) else len(list(ot))
for offset,(k,v) in enumerate(items): ot.insert(insert_at+offset,para(k,v))
files["content.xml"]=ET.tostring(root,encoding="utf-8",xml_declaration=True)

# Reconfigure the existing seven numeric controls; preserve their IDs' control types,
# OK/Cancel buttons, dialog library and original geometry.
dialog=files["Dialogs/Standard/Dialog1.xml"].decode("utf-8")
dialog=dialog.replace('dlg:title="Исходные данные — расчёт шпильки"','dlg:title="Исходные данные — кирпичная перемычка"')
for old,new in [('dlg:id="N"','dlg:id="l"'),('dlg:id="a"','dlg:id="b"'),('dlg:id="ds"','dlg:id="hk"'),('dlg:id="Rs"','dlg:id="gamma"'),('dlg:id="Nb"','dlg:id="R"'),('dlg:id="b"','dlg:id="phi1"'),('dlg:id="Rb"','dlg:id="kd"')]:
    dialog=dialog.replace(old,new,1)
# Replace labels and defaults by exact original strings.
for old,new in [
 ('Нагрузка на шпильку N, тс','Пролёт перемычки l, м'),
 ('Плечо a, мм','Толщина стены b, м'),
 ('Диаметр по впадинам резьбы ds, мм','Высота перемычки hk, м'),
 ('Сопротивление стали Rs, МПа','Объёмный вес кладки γ, кН/м³'),
 ('Усилие местного смятия Nb, кН','Сопротивление кладки R, МПа'),
 ('Сторона площадки контакта b, мм','Коэффициент φ₁'),
 ('Сопротивление бетона Rb, МПа','Коэффициент d/c (М50 = 0,12)'),
 ('dlg:value="1" dlg:value-min="0"','dlg:value="0.600" dlg:value-min="0"'),
 ('dlg:value="100" dlg:value-min="0"','dlg:value="0.530" dlg:value-min="0"'),
 ('dlg:value="13.5" dlg:value-min="0"','dlg:value="0.300" dlg:value-min="0"'),
 ('dlg:value="210" dlg:value-min="0"','dlg:value="18" dlg:value-min="0"'),
 ('dlg:value="1.98" dlg:value-min="0"','dlg:value="1.50" dlg:value-min="0"'),
 ('dlg:value="16" dlg:value-min="0"','dlg:value="0.9775" dlg:value-min="0"'),
 ('dlg:value="14.5" dlg:value-min="0"','dlg:value="0.12" dlg:value-min="0"'),
]: dialog=dialog.replace(old,new,1)
files["Dialogs/Standard/Dialog1.xml"]=dialog.encode("utf-8")

macro = r'''option explicit
Private oDlg As Object
Private Function F(v As Double) As String
 F = Replace(Format(v, "0.###"), ",", ",")
End Function
Sub RunCalcButton
 DialogLibraries.LoadLibrary("Standard")
 oDlg = CreateUnoDialog(DialogLibraries.Standard.Dialog1)
 oDlg.getControl("l").Value = 0.6
 oDlg.getControl("b").Value = 0.53
 oDlg.getControl("hk").Value = 0.3
 oDlg.getControl("gamma").Value = 18
 oDlg.getControl("R").Value = 1.5
 oDlg.getControl("phi1").Value = 0.9775
 oDlg.getControl("kd").Value = 0.12
 If oDlg.Execute() = 1 Then
  Dim l As Double, b As Double, hk As Double, gamma As Double, R As Double, phi1 As Double, kd As Double
  Dim c As Double, d As Double, e0 As Double, q As Double, M As Double, H As Double
  Dim A As Double, Ac As Double, hc As Double, omega As Double, Nrd As Double, eta As Double
  Dim Asmin As Double, As6 As Double, nbar As Long, chk As String
  l=oDlg.getControl("l").Value : b=oDlg.getControl("b").Value : hk=oDlg.getControl("hk").Value
  gamma=oDlg.getControl("gamma").Value : R=oDlg.getControl("R").Value
  phi1=oDlg.getControl("phi1").Value : kd=oDlg.getControl("kd").Value
  If l<=0 Or b<=0 Or hk<=0 Or gamma<=0 Or R<=0 Or phi1<=0 Or kd<0 Or kd>=0.5 Then
   MsgBox "Проверьте исходные данные. Все размеры, γ, R и φ₁ должны быть положительными; 0 ≤ d/c < 0,5.",16,"Расчёт перемычки"
   Exit Sub
  End If
  c=l/3 : d=kd*c : e0=c/2-d
  q=gamma*b*hk : M=q*l*l/8
  If c-2*d<=0 Then MsgBox "Недопустимое значение c − 2d.",16,"Расчёт перемычки" : Exit Sub
  H=M/(c-2*d)
  A=b*c : Ac=A*(1-2*e0/c) : hc=c-2*e0 : omega=1+e0/c
  Nrd=phi1*R*1000*Ac*omega
  eta=H/Nrd
  Asmin=0.2*(b*1000)/130
  nbar=Int((b*1000+129.999)/130)
  As6=nbar*0.283
  If H<=Nrd Then chk="УСЛОВИЕ ВЫПОЛНЕНО" Else chk="УСЛОВИЕ НЕ ВЫПОЛНЕНО"
  ReplaceToken "[l]",F(l) : ReplaceToken "[b]",F(b) : ReplaceToken "[hk]",F(hk)
  ReplaceToken "[gamma]",F(gamma) : ReplaceToken "[R]",F(R) : ReplaceToken "[phi1]",F(phi1) : ReplaceToken "[kd]",F(kd)
  ReplaceToken "[c]",F(c) : ReplaceToken "[d]",F(d) : ReplaceToken "[e0]",F(e0)
  ReplaceToken "[q]",F(q) : ReplaceToken "[M]",F(M) : ReplaceToken "[H]",F(H)
  ReplaceToken "[A]",F(A) : ReplaceToken "[Ac]",F(Ac) : ReplaceToken "[hc]",F(hc) : ReplaceToken "[omega]",F(omega)
  ReplaceToken "[Nrd]",F(Nrd) : ReplaceToken "[eta]",F(eta) : ReplaceToken "[check]",chk
  ReplaceToken "[Asmin]",F(Asmin) : ReplaceToken "[nbar]",CStr(nbar) : ReplaceToken "[As6]",F(As6)
  MsgBox "Результат расчёта" & Chr(10) & "H = " & F(H) & " кН" & Chr(10) & _
   "Nрд = " & F(Nrd) & " кН" & Chr(10) & chk & Chr(10) & _
   "Армирование: " & CStr(nbar) & "Ø6; As = " & F(As6) & " см²",64,"Кирпичная перемычка"
 End If
End Sub
Sub ReplaceToken(token As String, value As String)
 Dim desc As Object, found As Object, bm As Object, bms As Object, bookmarkName As String
 bms=ThisComponent.getBookmarks()
 bookmarkName="Calc_" & Replace(Replace(token,"[",""),"]","")
 If bms.hasByName(bookmarkName) Then
  bm=bms.getByName(bookmarkName) : bm.getAnchor().String=value
 Else
  desc=ThisComponent.createSearchDescriptor() : desc.SearchString=token
  found=ThisComponent.findFirst(desc)
  If Not IsNull(found) Then
   bm=ThisComponent.createInstance("com.sun.star.text.Bookmark")
   bm.Name=bookmarkName
   ThisComponent.getText().insertTextContent(found,bm,True)
   bm.getAnchor().String=value
  End If
 End If
End Sub
'''
files["Basic/Standard/Module1.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE script:module PUBLIC "-//OpenOffice.org//DTD OfficeDocument 1.0//EN" "module.dtd">\n<script:module xmlns:script="http://openoffice.org/2000/script" script:name="Module1" script:language="StarBasic">' + escape(macro) + '</script:module>').encode("utf-8")

with ZipFile(OUT,"w") as zout:
    # ODF requires mimetype to be first and uncompressed.
    zout.writestr("mimetype",files.pop("mimetype"),compress_type=0)
    for name,data in files.items():
        zout.writestr(name,data,compress_type=ZIP_DEFLATED)
with ZipFile(OUT) as z:
    bad=z.testzip()
    if bad: raise RuntimeError("Corrupt ODT member: "+bad)
    assert "Basic/Standard/Module1.xml" in z.namelist()
    assert "Dialogs/Standard/Dialog1.xml" in z.namelist()
    c=z.read("content.xml").decode("utf-8")
    assert "РАСЧЁТ РЯДОВОЙ КИРПИЧНОЙ ПЕРЕМЫЧКИ" in c
    assert "РАСЧЁТ ШПИЛЬКИ НА ИЗГИБ" not in c
print(f"Built from original template: {OUT} ({OUT.stat().st_size} bytes)")
