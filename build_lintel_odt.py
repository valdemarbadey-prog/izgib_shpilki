#!/usr/bin/env python3
from zipfile import ZipFile, ZIP_DEFLATED, ZIP_STORED
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path("Расчет_рядовой_кирпичной_перемычки.odt")

# Paragraph kinds: title, subtitle, h, p, eq, note
items = [
("title","РАСЧЁТ РЯДОВОЙ КИРПИЧНОЙ ПЕРЕМЫЧКИ"),
("subtitle","Проём 600 × 600 мм · стена толщиной 530 мм"),
("h","1. ИСХОДНЫЕ ДАННЫЕ"),
("p","Ширина проёма: l = 600 мм = 0,600 м."),
("p","Толщина стены: b = 530 мм = 0,530 м."),
("p","Высота перемычки: hk = 300 мм (4 ряда кладки)."),
("p","Кирпич: керамический полнотелый, условно принята марка М100."),
("p","Раствор: условно принят М50."),
("p","Объёмный вес кладки: γ = 18 кН/м³."),
("p","Нагрузка от балок, плит и иных конструкций на перемычку не передаётся. Учитывается собственный вес кладки перемычки."),
("p","Перемычка рассматривается без затяжки. Марки материалов и конструктивные условия являются исходными допущениями и подлежат подтверждению рабочей документацией."),
("h","2. НОРМАТИВНЫЕ ПОЛОЖЕНИЯ"),
("p","Расчёт выполнен по методике Пособия по проектированию каменных и армокаменных конструкций к СНиП II-22-81 (ЦНИИСК, 1989), раздел 7, с проверкой сжатой части сечения по положениям СНиП II-22-81*. При применении в проекте следует проверить соответствие решения действующей редакции СП 15.13330.2020."),
("p","Использованы положения пп. 7.188–7.195 Пособия: предельные пролёты, конструктивная высота, армирование нижнего ряда, расчёт перемычки как арки, определение горизонтального распора и проверка прочности в замке и у пят."),
("h","3. ПРОВЕРКА КОНСТРУКТИВНЫХ ТРЕБОВАНИЙ"),
("p","По табл. 20 Пособия для кирпича марки 75 и выше и раствора М50–М100 предельный пролёт рядовой перемычки составляет 2,0 м."),
("eq","l = 0,600 м < lдоп = 2,000 м  —  условие выполняется."),
("p","Минимальная конструктивная высота по п. 7.190: не менее 0,25l, но не менее четырёх рядов кирпича."),
("eq","hmin = max(0,25 · 600; 4 ряда) = 300 мм."),
("p","Примечание к п. 7.190 предусматривает выполнение конструктивной высоты на растворе повышенной прочности. Принятие М50 — исходное допущение; соответствие раствора этому требованию следует подтвердить спецификацией и проектом кладки."),
("h","4. ОПРЕДЕЛЕНИЕ РАСЧЁТНЫХ УСИЛИЙ"),
("p","При отсутствии нагрузки от перекрытий и других конструкций, кроме собственного веса, по примечанию 2 к табл. 22 принимаем расчётную высоту c = l/3."),
("eq","c = l / 3 = 0,600 / 3 = 0,200 м."),
("p","Для раствора М50 по табл. 22:"),
("eq","d = 0,12c = 0,12 · 0,200 = 0,024 м."),
("p","Эксцентриситет линии давления:"),
("eq","e₀ = c / 2 − d = 0,200 / 2 − 0,024 = 0,076 м."),
("p","Погонная нагрузка от собственного веса перемычки:"),
("eq","q = γ · b · hk = 18 · 0,530 · 0,300 = 2,862 кН/м."),
("p","Максимальный изгибающий момент как для свободно опёртой балки:"),
("eq","M = q · l² / 8 = 2,862 · 0,600² / 8 = 0,1288 кН·м."),
("p","Горизонтальный распор перемычки без затяжки по формуле (99):"),
("eq","H = M / (c − 2d) = 0,1288 / (0,200 − 2 · 0,024) = 0,847 кН."),
("h","5. ПРОВЕРКА ПРОЧНОСТИ КЛАДКИ В ЗАМКЕ И У ПЯТ"),
("p","Расчётное сечение принято шириной b = 0,530 м и высотой h = c = 0,200 м."),
("eq","A = b · h = 0,530 · 0,200 = 0,1060 м²."),
("p","Площадь сжатой части по формуле (14):"),
("eq","Aс = A · (1 − 2e₀ / h) = 0,1060 · (1 − 2 · 0,076 / 0,200) = 0,02544 м²."),
("p","Высота сжатой части:"),
("eq","hс = h − 2e₀ = 0,200 − 0,152 = 0,048 м."),
("p","Коэффициент учёта внецентренного сжатия:"),
("eq","ω = 1 + e₀ / h = 1 + 0,076 / 0,200 = 1,38 < 1,45."),
("p","При высоте перемычки 0,300 м гибкость λ = l₀/h = 0,300/0,200 = 1,50. Для φ принимается нижняя строка табл. 18: φ = 1,00 при α = 1000 (кирпич пластического прессования) либо φ = 0,98 при α = 500 (кирпич полусухого прессования)."),
("p","Для сжатой части λс = Hфакт/hс = 0,300/0,048 = 6,25. Интерполяцией табл. 18 получаем φс = 0,955 при α = 1000; φс = 0,9025 при α = 500."),
("eq","φ₁ = (φ + φс) / 2."),
("p","При α = 1000: φ₁ = (1,000 + 0,955)/2 = 0,9775. При α = 500: φ₁ = (0,980 + 0,9025)/2 = 0,94125."),
("p","При λh ≤ 10 принимаем mg = 1,0. Расчётное сопротивление кладки R = 1,50 МПа принято условно для сочетания М100/М50; перед использованием необходимо уточнить R по фактическим материалам и применимой таблице норм."),
("p","Несущая способность сжатой части по формуле п. 4.7:"),
("eq","Nрд = mg · φ₁ · R · Aс · ω."),
("eq","Nрд(α = 1000) = 1,0 · 0,9775 · 1,50 · 10³ · 0,02544 · 1,38 = 51,48 кН."),
("eq","Nрд(α = 500) = 1,0 · 0,94125 · 1,50 · 10³ · 0,02544 · 1,38 = 49,57 кН."),
("p","Проверка по наименьшему полученному значению:"),
("eq","H = 0,847 кН ≤ Nрд = 49,57 кН  —  условие выполняется."),
("p","Использование несущей способности составляет около 1,7%."),
("h","6. КОНСТРУКТИВНОЕ АРМИРОВАНИЕ"),
("p","По п. 7.191 Пособия под нижним рядом кладки предусматривается растворная постель толщиной 20–30 мм и не менее 0,2 см² арматуры на каждые 13 см толщины стены."),
("eq","Aѕ,min = 0,2 · 530 / 130 = 0,815 см²."),
("eq","n = ceil(530 / 130) = 5 стержней."),
("p","Принимаем 5Ø6:"),
("eq","Aѕ = 5 · 0,283 = 1,414 см² ≥ Aѕ,min = 0,815 см²."),
("p","Арматура является конструктивным армированием нижнего ряда и не рассматривается как затяжка, воспринимающая распор H."),
("h","7. ЗАКЛЮЧЕНИЕ"),
("p","При принятых исходных данных рядовая кирпичная перемычка пролётом 600 мм, толщиной стены 530 мм и высотой 300 мм, условно выполненная из полнотелого керамического кирпича М100 на растворе М50, проходит приведённую проверку без затяжки. Предусмотреть конструктивное армирование нижнего ряда 5Ø6 и растворную постель толщиной 20–30 мм."),
("note","Расчёт является условным примером. До включения в проект подтвердить марки кирпича и раствора, тип прессования кирпича, расчётное сопротивление кладки, соответствие раствора требованию о повышенной прочности, фактическую схему передачи нагрузок и геометрию простенков."),
("note","Если перемычка является крайней у угла здания, дополнительно проверить угловой простенок на вертикальную силу и распор, а также срез у пят по п. 7.195 Пособия. Без ширины простенка и расстояния до угла эта проверка не выполнена."),
("note","Не учтены нагрузки от перекрытий, балок, прогонов, вышележащей кладки сверх высоты перемычки и возможные сосредоточенные воздействия. При их наличии расчёт следует выполнить заново."),
]

def para(txt, style="P"):
    return '<text:p text:style-name="%s">%s</text:p>' % (style, escape(txt))

body = []
for k,t in items:
    sty = {"title":"Title","subtitle":"Subtitle","h":"H1","p":"P","eq":"Equation","note":"Note"}[k]
    body.append(para(t, sty))

# A visible form push-button linked to the embedded Basic macro.
button = '''<text:p text:style-name="ButtonPara"><draw:control draw:control="btnCalculate"/></text:p>'''
stamp = '''<text:p text:style-name="StampCaption">ШТАМП</text:p>
<table:table table:name="Stamp" table:style-name="StampTable">
<table:table-column table:style-name="StampColA"/><table:table-column table:style-name="StampColB"/><table:table-column table:style-name="StampColC"/>
<table:table-row><table:table-cell table:style-name="StampCell" office:value-type="string"><text:p text:style-name="StampSmall">Объект / раздел</text:p><text:p text:style-name="StampText">Каменные конструкции</text:p></table:table-cell><table:table-cell table:style-name="StampCell" office:value-type="string"><text:p text:style-name="StampSmall">Стадия</text:p><text:p text:style-name="StampText">Р</text:p></table:table-cell><table:table-cell table:style-name="StampCell" office:value-type="string"><text:p text:style-name="StampSmall">Лист</text:p><text:p text:style-name="StampText">1</text:p></table:table-cell></table:table-row>
<table:table-row><table:table-cell table:style-name="StampCell" office:value-type="string"><text:p text:style-name="StampSmall">Наименование</text:p><text:p text:style-name="StampText">Расчёт рядовой кирпичной перемычки</text:p></table:table-cell><table:table-cell table:style-name="StampCell" office:value-type="string"><text:p text:style-name="StampSmall">Листов</text:p><text:p text:style-name="StampText">1</text:p></table:table-cell><table:table-cell table:style-name="StampCell" office:value-type="string"><text:p text:style-name="StampSmall">Формат</text:p><text:p text:style-name="StampText">А4</text:p></table:table-cell></table:table-row>
<table:table-row><table:table-cell table:style-name="StampCell" office:value-type="string"><text:p text:style-name="StampSmall">Разработал</text:p><text:p text:style-name="StampText">____________</text:p></table:table-cell><table:table-cell table:style-name="StampCell" office:value-type="string"><text:p text:style-name="StampSmall">Дата</text:p><text:p text:style-name="StampText">28.12.2026</text:p></table:table-cell><table:table-cell table:style-name="StampCell" office:value-type="string"><text:p text:style-name="StampSmall">Изм.</text:p><text:p text:style-name="StampText">0</text:p></table:table-cell></table:table-row>
</table:table>'''

content = '''<?xml version="1.0" encoding="UTF-8"?>
<office:document-content
 xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0"
 xmlns:style="urn:oasis:names:tc:opendocument:xmlns:style:1.0"
 xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0"
 xmlns:table="urn:oasis:names:tc:opendocument:xmlns:table:1.0"
 xmlns:draw="urn:oasis:names:tc:opendocument:xmlns:drawing:1.0"
 xmlns:form="urn:oasis:names:tc:opendocument:xmlns:form:1.0"
 xmlns:script="urn:oasis:names:tc:opendocument:xmlns:script:1.0"
 xmlns:xlink="http://www.w3.org/1999/xlink"
 xmlns:fo="urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0"
 xmlns:svg="urn:oasis:names:tc:opendocument:xmlns:svg-compatible:1.0"
 office:version="1.2">
<office:scripts/>
<office:automatic-styles>
<style:style style:name="StampTable" style:family="table"><style:table-properties table:align="right" style:width="6.6in"/></style:style>
<style:style style:name="StampColA" style:family="table-column"><style:table-column-properties style:column-width="3.3in"/></style:style>
<style:style style:name="StampColB" style:family="table-column"><style:table-column-properties style:column-width="1.6in"/></style:style>
<style:style style:name="StampColC" style:family="table-column"><style:table-column-properties style:column-width="1.7in"/></style:style>
<style:style style:name="StampCell" style:family="table-cell"><style:table-cell-properties fo:border="0.8pt solid #000000" fo:padding="0.06in"/></style:style>
</office:automatic-styles>
<office:body>
<office:forms form:automatic-focus="false" form:apply-design-mode="false">
<form:form form:name="Form1" form:apply-design-mode="false">
<form:button form:name="btnCalculate" form:label="РАССЧИТАТЬ ПЕРЕМЫЧКУ" form:button-type="push" form:default-button="false" form:tab-index="1">
<office:event-listeners>
<script:event-listener script:language="ooo:Basic" script:event-name="form:performaction" script:macro-name="Standard.Module1.CalculateLintel"/>
</office:event-listeners>
</form:button>
</form:form>
</office:forms>
<office:text>''' + "".join(body) + button + stamp + '''</office:text>
</office:body></office:document-content>'''

styles = '''<?xml version="1.0" encoding="UTF-8"?>
<office:document-styles
 xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0"
 xmlns:style="urn:oasis:names:tc:opendocument:xmlns:style:1.0"
 xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0"
 xmlns:fo="urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0"
 xmlns:svg="urn:oasis:names:tc:opendocument:xmlns:svg-compatible:1.0"
 office:version="1.2">
<office:font-face-decls><style:font-face style:name="Times New Roman" svg:font-family="Times New Roman"/><style:font-face style:name="Cambria Math" svg:font-family="Cambria Math"/></office:font-face-decls>
<office:styles>
<style:default-style style:family="paragraph"><style:paragraph-properties fo:margin-bottom="0.08in" fo:line-height="115%"/><style:text-properties style:font-name="Times New Roman" fo:font-size="11pt"/></style:default-style>
<style:style style:name="Title" style:family="paragraph"><style:paragraph-properties fo:text-align="center" fo:margin-top="0.12in" fo:margin-bottom="0.06in"/><style:text-properties style:font-name="Times New Roman" fo:font-size="15pt" fo:font-weight="bold"/></style:style>
<style:style style:name="Subtitle" style:family="paragraph"><style:paragraph-properties fo:text-align="center" fo:margin-bottom="0.22in"/><style:text-properties fo:font-size="11pt" fo:font-style="italic"/></style:style>
<style:style style:name="H1" style:family="paragraph"><style:paragraph-properties fo:margin-top="0.16in" fo:margin-bottom="0.07in" fo:keep-with-next="always"/><style:text-properties fo:font-size="11pt" fo:font-weight="bold" fo:font-variant="small-caps"/></style:style>
<style:style style:name="P" style:family="paragraph"><style:paragraph-properties fo:text-align="justify" fo:text-indent="0.22in" fo:margin-bottom="0.06in"/><style:text-properties fo:font-size="11pt"/></style:style>
<style:style style:name="Equation" style:family="paragraph"><style:paragraph-properties fo:text-align="center" fo:margin-top="0.04in" fo:margin-bottom="0.10in" fo:keep-together="always"/><style:text-properties style:font-name="Cambria Math" fo:font-size="11.5pt" fo:font-style="italic"/></style:style>
<style:style style:name="Note" style:family="paragraph"><style:paragraph-properties fo:text-align="justify" fo:margin-left="0.18in" fo:margin-right="0.18in" fo:margin-top="0.05in" fo:margin-bottom="0.08in"/><style:text-properties fo:font-size="9.5pt" fo:font-style="italic"/></style:style>
<style:style style:name="ButtonPara" style:family="paragraph"><style:paragraph-properties fo:text-align="center" fo:margin-top="0.18in" fo:margin-bottom="0.18in"/></style:style>
<style:style style:name="StampCaption" style:family="paragraph"><style:paragraph-properties fo:text-align="right" fo:margin-top="0.18in" fo:margin-bottom="0.04in"/><style:text-properties fo:font-size="8pt" fo:font-weight="bold"/></style:style>
<style:style style:name="StampSmall" style:family="paragraph"><style:paragraph-properties fo:margin-bottom="0.02in"/><style:text-properties fo:font-size="7pt"/></style:style>
<style:style style:name="StampText" style:family="paragraph"><style:paragraph-properties fo:margin-bottom="0.01in"/><style:text-properties fo:font-size="8pt" fo:font-weight="bold"/></style:style>
</office:styles>
<office:automatic-styles>
<style:page-layout style:name="pm1"><style:page-layout-properties fo:page-width="8.27in" fo:page-height="11.69in" style:print-orientation="portrait" fo:margin-top="0.65in" fo:margin-bottom="0.65in" fo:margin-left="0.75in" fo:margin-right="0.55in" fo:border="1pt solid #000000" fo:border-line-width="0.75pt" style:writing-mode="lr-tb"/></style:page-layout>
</office:automatic-styles>
<office:master-styles><style:master-page style:name="Standard" style:page-layout-name="pm1"/></office:master-styles>
</office:document-styles>'''

macro = r'''Option VBASupport 1
Sub CalculateLintel()
    Dim l As Double, b As Double, hk As Double, gamma As Double
    Dim c As Double, kd As Double, R As Double, phi1 As Double, mg As Double
    Dim d As Double, e0 As Double, q As Double, M As Double, H As Double
    Dim A As Double, Ac As Double, hc As Double, omega As Double, Nrd As Double
    Dim AsMin As Double, nBars As Long, As6 As Double
    l = CDbl(InputBox("Пролёт l, м", "Расчёт перемычки", "0.600"))
    b = CDbl(InputBox("Толщина стены b, м", "Расчёт перемычки", "0.530"))
    hk = CDbl(InputBox("Высота перемычки hk, м", "Расчёт перемычки", "0.300"))
    gamma = CDbl(InputBox("Объёмный вес кладки, кН/м3", "Расчёт перемычки", "18"))
    c = CDbl(InputBox("Расчётная высота c, м", "Расчёт перемычки", CStr(l / 3)))
    kd = CDbl(InputBox("Коэффициент d/c по табл. 22 (М50 = 0,12)", "Расчёт перемычки", "0.12"))
    R = CDbl(InputBox("Расчётное сопротивление кладки R, МПа", "Расчёт перемычки", "1.50"))
    phi1 = CDbl(InputBox("Коэффициент φ1 по табл. 18", "Расчёт перемычки", "0.9775"))
    mg = CDbl(InputBox("Коэффициент mg", "Расчёт перемычки", "1.0"))
    d = kd * c : e0 = c / 2 - d
    q = gamma * b * hk : M = q * l * l / 8
    If c - 2 * d <= 0 Then
        MsgBox "Ошибка: c − 2d должно быть больше нуля.", 16, "Расчёт перемычки"
        Exit Sub
    End If
    H = M / (c - 2 * d)
    A = b * c : Ac = A * (1 - 2 * e0 / c)
    hc = c - 2 * e0 : omega = 1 + e0 / c
    Nrd = mg * phi1 * R * 1000 * Ac * omega
    AsMin = 0.2 * (b * 1000) / 130
    nBars = Int((b * 1000 + 129.999) / 130)
    As6 = nBars * 0.283
    MsgBox "РЕЗУЛЬТАТ РАСЧЁТА" & Chr(10) & _
        "q = " & Format(q, "0.000") & " кН/м" & Chr(10) & _
        "M = " & Format(M, "0.0000") & " кН·м" & Chr(10) & _
        "d = " & Format(d, "0.000") & " м" & Chr(10) & _
        "e0 = " & Format(e0, "0.000") & " м" & Chr(10) & _
        "H = " & Format(H, "0.000") & " кН" & Chr(10) & _
        "Ac = " & Format(Ac, "0.0000") & " м2" & Chr(10) & _
        "hc = " & Format(hc, "0.000") & " м" & Chr(10) & _
        "ω = " & Format(omega, "0.000") & Chr(10) & _
        "Nrd = " & Format(Nrd, "0.00") & " кН" & Chr(10) & _
        "H ≤ Nrd: " & IIf(H <= Nrd, "ВЫПОЛНЕНО", "НЕ ВЫПОЛНЕНО") & Chr(10) & _
        "As,min = " & Format(AsMin, "0.000") & " см2" & Chr(10) & _
        "Стержни Ø6: " & nBars & "; As = " & Format(As6, "0.000") & " см2", _
        64, "Расчёт рядовой кирпичной перемычки"
End Sub
'''

script_xml = '<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE script:module PUBLIC "-//OpenOffice.org//DTD OfficeDocument 1.0//EN" "module.dtd">\n<script:module xmlns:script="http://openoffice.org/2004/script" script:name="Module1" script:language="StarBasic" script:moduleType="normal">' + escape(macro) + '</script:module>'
library_xml = '''<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE library:library PUBLIC "-//OpenOffice.org//DTD OfficeDocument 1.0//EN" "library.dtd">
<library:library xmlns:library="http://openoffice.org/2004/library" library:name="Standard" library:readonly="false" library:passwordprotected="false"><library:element library:name="Module1"/></library:library>'''
manifest = '''<?xml version="1.0" encoding="UTF-8"?>
<manifest:manifest xmlns:manifest="urn:oasis:names:tc:opendocument:xmlns:manifest:1.0" manifest:version="1.2">
<manifest:file-entry manifest:full-path="/" manifest:media-type="application/vnd.oasis.opendocument.text"/>
<manifest:file-entry manifest:full-path="content.xml" manifest:media-type="text/xml"/>
<manifest:file-entry manifest:full-path="styles.xml" manifest:media-type="text/xml"/>
<manifest:file-entry manifest:full-path="meta.xml" manifest:media-type="text/xml"/>
<manifest:file-entry manifest:full-path="settings.xml" manifest:media-type="text/xml"/>
<manifest:file-entry manifest:full-path="Basic/" manifest:media-type=""/>
<manifest:file-entry manifest:full-path="Basic/Standard/" manifest:media-type=""/>
<manifest:file-entry manifest:full-path="Basic/Standard/script.xlb" manifest:media-type="text/xml"/>
<manifest:file-entry manifest:full-path="Basic/Standard/Module1.xml" manifest:media-type="text/xml"/>
</manifest:manifest>'''
meta = '''<?xml version="1.0" encoding="UTF-8"?><office:document-meta xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" xmlns:dc="http://purl.org/dc/elements/1.1/" office:version="1.2"><office:meta><dc:title>Расчёт рядовой кирпичной перемычки</dc:title><dc:language>ru-RU</dc:language></office:meta></office:document-meta>'''
settings = '''<?xml version="1.0" encoding="UTF-8"?><office:document-settings xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" office:version="1.2"><office:settings/></office:document-settings>'''

with ZipFile(OUT, "w") as z:
    z.writestr("mimetype", "application/vnd.oasis.opendocument.text", compress_type=ZIP_STORED)
    z.writestr("content.xml", content, compress_type=ZIP_DEFLATED)
    z.writestr("styles.xml", styles, compress_type=ZIP_DEFLATED)
    z.writestr("meta.xml", meta, compress_type=ZIP_DEFLATED)
    z.writestr("settings.xml", settings, compress_type=ZIP_DEFLATED)
    z.writestr("META-INF/manifest.xml", manifest, compress_type=ZIP_DEFLATED)
    z.writestr("Basic/Standard/script.xlb", library_xml, compress_type=ZIP_DEFLATED)
    z.writestr("Basic/Standard/Module1.xml", script_xml, compress_type=ZIP_DEFLATED)
print(f"Created {OUT} ({OUT.stat().st_size} bytes)")

from zipfile import ZipFile as _ZipFile
_ref = Path("Расчет_шпильки_и_смятия_бетона.odt")
if _ref.exists():
    with _ZipFile(_ref) as _z:
        print("REFERENCE ODT ENTRIES:", _z.namelist())
        for _name in ("styles.xml", "content.xml", "settings.xml", "meta.xml"):
            if _name in _z.namelist():
                print("\\n===== REFERENCE " + _name + " =====")
                print(_z.read(_name).decode("utf-8", "replace"))
