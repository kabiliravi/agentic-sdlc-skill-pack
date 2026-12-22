"""Small dependency-free XLSX writer for reviewed draft registers."""
from io import BytesIO
from xml.sax.saxutils import escape, quoteattr
from zipfile import ZipFile, ZIP_DEFLATED

from phase import META

NS = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'
REL = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
PKG = 'http://schemas.openxmlformats.org/package/2006/relationships'


def sheet(rows):
    xml = [f'<worksheet xmlns="{NS}"><sheetViews><sheetView workbookViewId="0">'
           '<pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/>'
           '</sheetView></sheetViews><cols>']
    for i, col in enumerate(zip(*rows), 1):
        width = max(14, min(56, max(len(str(x)) for x in col)+3))
        xml.append(f'<col min="{i}" max="{i}" width="{width}" customWidth="1"/>')
    xml.append('</cols><sheetData>')
    for n, row in enumerate(rows, 1):
        xml.append(f'<row r="{n}">')
        for i, value in enumerate(row):
            addr = chr(65+i) + str(n)
            if isinstance(value, tuple):
                expr, cached = value
                xml.append(f'<c r="{addr}"><f>{escape(expr)}</f><v>{cached}</v></c>')
            elif isinstance(value, (float, int)):
                xml.append(f'<c r="{addr}"><v>{value}</v></c>')
            else:
                xml.append(f'<c r="{addr}" t="inlineStr" s="{int(n==1)}"><is><t xml:space="preserve">{escape(str(value))}</t></is></c>')
        xml.append('</row>')
    xml.append(f'</sheetData><autoFilter ref="A1:{chr(64+len(rows[0]))}{len(rows)}"/></worksheet>')
    return ''.join(xml)


def book(sheets):
    buf = BytesIO()
    sheets = dict(sheets, Metadata=[('Field','Value'), *META.items(), ('Status','Draft')])
    with ZipFile(buf, 'w', ZIP_DEFLATED) as z:
        types = ['<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">',
                 '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>']
        def part(path, kind, data):
            types.append(f'<Override PartName="/xl/{path}" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.{kind}+xml"/>')
            z.writestr('xl/'+path, data)
        def links(path, items):
            body = ''.join(f'<Relationship Id="rId{i}" Type="{REL}/{kind}" Target="{target}"/>'
                           for i,(kind,target) in enumerate(items,1))
            z.writestr(path, f'<Relationships xmlns="{PKG}">{body}</Relationships>')
        links('_rels/.rels', [('officeDocument','xl/workbook.xml')])
        names, refs = [], []
        for i, (name, rows) in enumerate(sheets.items(),1):
            path = f'worksheets/sheet{i}.xml'
            part(path, 'worksheet', sheet(rows))
            names.append(f'<sheet name={quoteattr(name)} sheetId="{i}" r:id="rId{i}"/>')
            refs.append(('worksheet',path))
        links('xl/_rels/workbook.xml.rels', refs + [('styles','styles.xml')])
        part('workbook.xml', 'sheet.main', f'<workbook xmlns="{NS}" xmlns:r="{REL}"><sheets>'
             + ''.join(names) + '</sheets></workbook>')
        part('styles.xml','styles', f'<styleSheet xmlns="{NS}">'
             '<fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><color rgb="FFFFFFFF"/></font></fonts>'
             '<fills count="3"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill>'
             '<fill><patternFill patternType="solid"><fgColor rgb="FF19495B"/></patternFill></fill></fills>'
             '<borders count="1"><border/></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
             '<cellXfs count="2"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>'
             '<xf numFmtId="0" fontId="1" fillId="2" borderId="0" xfId="0" applyFill="1" applyFont="1"/></cellXfs>'
             '<cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>')
        z.writestr('[Content_Types].xml',''.join(types)+'</Types>')
    return buf.getvalue()
