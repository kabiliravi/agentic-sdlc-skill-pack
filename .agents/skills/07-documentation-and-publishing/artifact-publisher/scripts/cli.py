"""publication manifest and checksums."""
from runtime import UI
from phase import launch, require, token, csv_file, checked

def generate(ctx):
    allowed = {'.md','.pdf','.docx','.pptx','.xlsx','.drawio','.csv'}
    rows = ctx.rows('artifact destination classification','inputs/publication.csv')
    result, seen = [], set()
    for rel, destination, classification in rows:
        path = checked(ctx.root,rel)
        require(path.suffix.lower() in allowed and not any(v.startswith('.') for v in path.relative_to(ctx.root).parts),
                'Select an explicit document path.')
        require((rel,destination) not in seen,'Duplicate publication entry.')
        seen.add((rel,destination))
        size = len(ctx.read(rel))
        result.append((rel,destination,classification,size,ctx.sources[rel],'pending'))
    print(len(rows),'documents selected. Review ACLs and classification. No uploads performed.')
    return {'publication-manifest.csv':csv_file('artifact destination classification bytes checksum approval',result)}


if __name__ == '__main__':
    launch(__file__, 'publication manifest and checksums', generate)
