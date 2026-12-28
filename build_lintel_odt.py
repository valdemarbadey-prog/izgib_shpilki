#!/usr/bin/env python3
# Builds one OpenDocument Text file with an embedded LibreOffice Basic module.
from zipfile import ZipFile, ZIP_DEFLATED, ZIP_STORED
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path("Расчет_рядовой_кирпичной_перемычки.odt")

paragraphs = [
("title", "РАСЧЁТ РЯДОВОЙ КИРПИЧНОЙ ПЕРЕМЫЧКИ"),
("subtitle", "Расчёт перемычки над проёмом 600 × 600 мм"),
("h1", "1. Исходные данные"),
("p", "Ширина проёма l = 600 мм = 0,600 м."),
("p", "Толщина стены b = 530 мм = 0,530 м."),
("p", "Высота перемычки hk = 300 мм (4 ряда кладки)."),
("p", "Кирпич — полнотелый керамический, условно принятой марки М100."),
("p", "Раствор — условно принят М50."),
("p", "Объёмный вес кладки γ = 18 кН/м³."),
("p", "Нагрузка от балок, плит и иных конструкций на перемычку не передаётся; учитывается собственный вес кладки перемычки."),
("p", "Перемычка рассматривается без затяжки. Принятые марки материалов и конструктивные условия подлежат подтверждению по рабочей документации."),
("h1", "2. Нормативные положения"),
("p", "Расчёт выполнен по методике Пособия по проектированию каменных и армокаменных конструкций к СНиП II-22-81 (ЦНИИСК, 1989), раздел 7, с проверкой сжатой части сечения по положениям СНиП II-22-81*. При применении в проекте необходимо сверить решения с действующей редакцией СП 15.13330.2020 и требованиями экспертизы."),
("p", "Пункты 7.188–7.195 Пособия: допускаемые пролёты; конструктивная высота; армирование нижнего ряда; расчёт перемычки как арки; определение горизонтального распора; проверка прочности в замке и у пят; дополнительные проверки крайних перемычек у углов здания."),
("h1", "3. Проверка конструктивных требований"),
("p", "По таблице 20 Пособия для кирпича марки 75 и выше и раствора М50–М100 предельный пролёт рядовой перемычки составляет 2,0 м. Фактический пролёт 0,600 м меньше предельного."),
("p", "Минимальная конструктивная высота по п. 7.190: не менее 0,25l, но не менее четырёх рядов кирпича. 0,25 × 600 = 150 мм; принимаемая высота 300 мм соответствует четырём рядам."),
("p", "Примечание к п. 7.190 предусматривает выполнение конструктивной высоты на растворе повышенной прочности. Принятие М50 здесь является исходным допущением; соответствие раствора этому требованию должно быть подтверждено проектом кладки и спецификацией."),
("h1", "4. Определение усилий"),
("p", "При отсутствии нагрузки от перекрытий и других конструкций, кроме собственного веса, по примечанию 2 к таблице 22 принимаем расчётную высоту c = l/3 = 0,600/3 = 0,200 м."),
("p", "Для раствора М50 по таблице 22: d = 0,12c = 0,12 × 0,200 = 0,024 м."),
("p", "Эксцентриситет линии давления: e₀ = c/2 − d = 0,200/2 − 0,024 = 0,076 м."),
("p", "Погонная нагрузка от собственного веса: q = γ × b × hk = 18 × 0,530 × 0,300 = 2,862 кН/м."),
("p", "Максимальный изгибающий момент как для свободно опёртой балки: M = ql²/8 = 2,862 × 0,600²/8 = 0,1288 кН·м."),
("p", "Горизонтальный распор перемычки без затяжки по формуле (99): H = M/(c − 2d) = 0,1288/(0,200 − 2 × 0,024) = 0,847 кН."),
("h1", "5. Проверка прочности кладки в замке и у пят"),
("p", "Расчётное сечение принято шириной b = 0,530 м и высотой h = c = 0,200 м. Площадь сечения A = bh = 0,530 × 0,200 = 0,1060 м²."),
("p", "Площадь сжатой части по формуле (14): Ac = A(1 − 2e₀/h) = 0,1060 × (1 − 2 × 0,076/0,200) = 0,02544 м²."),
("p", "Высота сжатой части hc = h − 2e₀ = 0,200 − 0,152 = 0,048 м."),
("p", "Коэффициент ω = 1 + e₀/h = 1 + 0,076/0,200 = 1,38, что не превышает 1,45."),
("p", "При высоте перемычки 0,300 м: λ = l₀/h = 0,300/0,200 = 1,50. Для φ принимается нижняя строка таблицы 18. При α = 1000 (кирпич пластического прессования) φ = 1,00; при α = 500 (кирпич полусухого прессования) φ = 0,98."),
("p", "Для сжатой части λc = Hфакт/hc = 0,300/0,048 = 6,25. Интерполяцией таблицы 18: φc = 0,955 при α = 1000; φc = 0,9025 при α = 500."),
("p", "φ₁ = (φ + φc)/2. При α = 1000: φ₁ = (1,000 + 0,955)/2 = 0,9775. При α = 500: φ₁ = (0,980 + 0,9025)/2 = 0,94125."),
("p", "При λh ≤ 10 принимаем mg = 1,0. Расчётное сопротивление кладки R = 1,50 МПа принято условно для сочетания М100/М50; перед использованием необходимо уточнить R по фактическим материалам и применимой таблице норм."),
("p", "Несущая способность Nрд = mg × φ₁ × R × Ac × ω. При α = 1000: Nрд = 1,0 × 0,9775 × 1,50 × 10³ × 0,02544 × 1,38 = 51,48 кН."),
("p", "При α = 500: Nрд = 1,0 × 0,94125 × 1,50 × 10³ × 0,02544 × 1,38 = 49,57 кН."),
("p", "Проверка: H = 0,847 кН ≤ Nрд = 49,57–51,48 кН. Использование составляет около 1,7%; условие выполняется при принятых исходных данных."),
("h1", "6. Конструктивное армирование"),
("p", "По п. 7.191 Пособия под нижним рядом кладки предусматривается постель раствора толщиной 20–30 мм и не менее 0,2 см² арматуры на каждые 13 см толщины стены."),
("p", "As,min = 0,2 × 530/130 = 0,815 см². Требуемое число стержней: ceil(530/130) = 5 шт. Принимаем 5Ø6: As = 5 × 0,283 = 1,414 см² ≥ 0,815 см²."),
("p", "Указанная арматура является конструктивным армированием нижнего ряда и не рассматривается как затяжка, воспринимающая распор H."),
("h1", "7. Вывод"),
("p", "При принятых исходных данных рядовая кирпичная перемычка пролётом 600 мм и толщиной 530 мм, высотой 300 мм, условно выполненная из полнотелого керамического кирпича М100 на растворе М50, проходит приведённую проверку без затяжки. Предусмотреть конструктивное армирование нижнего ряда 5Ø6 и растворную постель 20–30 мм."),
("p", "Расчёт является условным примером. До включения в проект необходимо подтвердить марки кирпича и раствора, тип прессования кирпича, расчётное сопротивление кладки, соответствие раствора требованию о повышенной прочности, фактическую схему передачи нагрузок и геометрию простенков."),
("p", "Если перемычка является крайней у угла здания, требуется дополнительная проверка углового простенка на вертикальную силу и распор, а также проверка среза у пят по п. 7.195 Пособия. Без ширины простенка и расстояния до угла эта проверка не выполнена."),
("p", "Не учитываются нагрузки от перекрытий, балок, прогонов, вышележащей кладки сверх высоты перемычки и возможные сосредоточенные воздействия. При их наличии расчёт следует выполнить заново с учётом соответствующего момента."),
("h1", "8. Встроенный макрос LibreOffice Basic"),
("p", "В документ встроен макрос CalculateLintel. Для запуска откройте Сервис → Макросы → Управление макросами → Basic, выберите данный документ, библиотеку Standard и процедуру CalculateLintel. Макрос запрашивает основные параметры, рассчитывает распор, сжатую площадь, несущую способность и минимальное армирование, затем выводит сводку.")
]

def p(text, style="P"):
    return f'<text:p text:style-name="{style}">{escape(text)}</text:p>'

content_parts = []
for kind, text in paragraphs:
    if kind == "title": content_parts.append(p(text, "Title"))
    elif kind == "subtitle": content_parts.append(p(text, "Subtitle"))
    elif kind == "h1": content_parts.append(p(text, "Heading1"))
    else: content_parts.append(p(text, "P"))

content_xml = '''<?xml version="1.0" encoding="UTF-8"?>
<office:document-content xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0" xmlns:fo="urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0" xmlns:style="urn:oasis:names:tc:opendocument:xmlns:style:1.0" office:version="1.2">
<office:scripts/>
<office:automatic-styles/>
<office:body><office:text>''' + "".join(content_parts) + '''</office:text></office:body></office:document-content>'''

styles_xml = '''<?xml version="1.0" encoding="UTF-8"?>
<office:document-styles xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" xmlns:style="urn:oasis:names:tc:opendocument:xmlns:style:1.0" xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0" office:version="1.2">
<office:styles>
<style:default-style style:family="paragraph"><style:paragraph-properties fo:margin-bottom="0.18in" fo:line-height="115%"/><style:text-properties style:font-name="Times New Roman" fo:font-size="12pt"/></style:default-style>
<style:style style:name="Title" style:family="paragraph"><style:paragraph-properties fo:text-align="center" fo:margin-bottom="0.12in"/><style:text-properties fo:font-name="Times New Roman" fo:font-size="16pt" fo:font-weight="bold"/></style:style>
<style:style style:name="Subtitle" style:family="paragraph"><style:paragraph-properties fo:text-align="center" fo:margin-bottom="0.25in"/><style:text-properties fo:font-name="Times New Roman" fo:font-size="13pt"/></style:style>
<style:style style:name="Heading1" style:family="paragraph"><style:paragraph-properties fo:margin-top="0.18in" fo:margin-bottom="0.10in"/><style:text-properties fo:font-name="Times New Roman" fo:font-size="13pt" fo:font-weight="bold"/></style:style>
<style:style style:name="P" style:family="paragraph"><style:paragraph-properties fo:text-align="justify" fo:text-indent="0.25in" fo:margin-bottom="0.10in"/><style:text-properties fo:font-name="Times New Roman" fo:font-size="12pt"/></style:style>
</office:styles></office:document-styles>'''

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
    c = CDbl(InputBox("Расчётная высота c, м (для собственного веса без иных нагрузок l/3)", "Расчёт перемычки", CStr(l / 3)))
    kd = CDbl(InputBox("Коэффициент d/c по таблице 22 (М50 = 0,12)", "Расчёт перемычки", "0.12"))
    R = CDbl(InputBox("Расчётное сопротивление кладки R, МПа", "Расчёт перемычки", "1.50"))
    phi1 = CDbl(InputBox("Коэффициент φ1=(φ+φc)/2 по таблице 18", "Расчёт перемычки", "0.9775"))
    mg = CDbl(InputBox("Коэффициент mg", "Расчёт перемычки", "1.0"))
    d = kd * c
    e0 = c / 2 - d
    q = gamma * b * hk
    M = q * l * l / 8
    If (c - 2 * d) <= 0 Then
        MsgBox "Ошибка: знаменатель c-2d должен быть положительным.", 16, "Расчёт перемычки"
        Exit Sub
    End If
    H = M / (c - 2 * d)
    A = b * c
    Ac = A * (1 - 2 * e0 / c)
    hc = c - 2 * e0
    omega = 1 + e0 / c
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
        "Проверка H ≤ Nrd: " & IIf(H <= Nrd, "ВЫПОЛНЕНА", "НЕ ВЫПОЛНЕНА") & Chr(10) & _
        "As,min = " & Format(AsMin, "0.000") & " см2" & Chr(10) & _
        "Число Ø6 = " & nBars & "; As = " & Format(As6, "0.000") & " см2", _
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
    z.writestr("content.xml", content_xml, compress_type=ZIP_DEFLATED)
    z.writestr("styles.xml", styles_xml, compress_type=ZIP_DEFLATED)
    z.writestr("meta.xml", meta, compress_type=ZIP_DEFLATED)
    z.writestr("settings.xml", settings, compress_type=ZIP_DEFLATED)
    z.writestr("META-INF/manifest.xml", manifest, compress_type=ZIP_DEFLATED)
    z.writestr("Basic/Standard/script.xlb", library_xml, compress_type=ZIP_DEFLATED)
    z.writestr("Basic/Standard/Module1.xml", script_xml, compress_type=ZIP_DEFLATED)
print(f"Created {OUT} ({OUT.stat().st_size} bytes)")
