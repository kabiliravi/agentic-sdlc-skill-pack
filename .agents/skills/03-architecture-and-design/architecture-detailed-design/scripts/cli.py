"""editable draw.io component map."""
from runtime import UI
from phase import launch, require, token, csv_file, checked

from xml.etree import ElementTree as ET


def generate(ctx):
    edges = ctx.rows('source destination protocol','inputs/connections.csv')
    nodes = list(dict.fromkeys(n for a,b,_ in edges for n in (a,b)))
    doc = ET.Element('mxfile')
    page = ET.SubElement(doc,'diagram',name='Components',id='architecture')
    root = ET.SubElement(ET.SubElement(page,'mxGraphModel'),'root')
    ET.SubElement(root,'mxCell',id='0')
    ET.SubElement(root,'mxCell',id='1',parent='0')
    ids = {}
    for i,node in enumerate(nodes):
        ids[node] = f'COMP-{i+1:04}'
        cell = ET.SubElement(root,'mxCell',id=ids[node],value=node,vertex='1',parent='1',
                             style='rounded=1;fillColor=#DFF4F1;strokeColor=#196459;whiteSpace=wrap;')
        ET.SubElement(cell,'mxGeometry',{'as':'geometry','x':str(40+i%3*300),'y':str(60+i//3*180),
                                         'width':'175','height':'70'})
    for i,(src,dst,label) in enumerate(edges):
        edge = ET.SubElement(root,'mxCell',id=f'e{i}',source=ids[src],target=ids[dst],
                             value=label,parent='1',edge='1',style='edgeStyle=orthogonalEdgeStyle;endArrow=block;')
        ET.SubElement(edge,'mxGeometry',{'as':'geometry','relative':'1'})
    print(len(nodes),'components and',len(edges),'connections')
    return {'design/components.drawio':ET.tostring(doc,encoding='utf8',xml_declaration=True),
            'design/interfaces.csv':csv_file('source_id destination_id protocol',[(ids[a],ids[b],c) for a,b,c in edges])}


if __name__ == '__main__':
    launch(__file__, 'editable draw.io component map', generate)
