from pathlib import Path
import sys
from zipfile import ZipFile, ZIP_DEFLATED
base = Path(sys.argv[1])
with ZipFile(sys.argv[2], 'x', ZIP_DEFLATED, compresslevel=6) as out:
    for path in sorted(base.rglob('*')):
        rel = path.relative_to(base)
        if not path.is_file():
            continue
        if (path.is_symlink() or 'UserData' in rel.parts or
                rel.name.lower() in {'google-client.json','launcher-config.json','vodka.exe','tequila.exe','tequila-launcher.exe','tequila_native.dll','tequila-native.exe','render.pack'} or
                path.suffix.lower() in {'.log','.ini','.dmp','.key','.pem'}):
            raise ValueError(rel)
        out.write(path, rel)
