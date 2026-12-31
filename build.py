import zipfile, shutil, pathlib
root = pathlib.Path('.')
extract = root / '_extract'
shutil.rmtree(extract, ignore_errors=True)
shutil.rmtree(root / 'public', ignore_errors=True)
extract.mkdir()
zipfile.ZipFile('rafqen-web.zip').extractall(extract)
indexes = sorted([p for p in extract.rglob('index.html') if '__MACOSX' not in p.parts], key=lambda p: len(p.parts))
print('index files:', indexes)
source = indexes[0].parent if indexes else extract
shutil.copytree(source, root / 'public')
print('Publishing:', source)
