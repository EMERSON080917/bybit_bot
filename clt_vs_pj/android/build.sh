#!/usr/bin/env bash
# Compila o APK do simulador CLT × PJ sem precisar do Android SDK.
# Requisitos: JDK 11+ (javac, keytool, jarsigner), python3 + pip, curl, zip.
set -euo pipefail
cd "$(dirname "$0")"

mkdir -p build/classes build/apk/assets

# Ferramentas via Maven Central (android.jar de stubs + dexer dx)
[ -f build/android.jar ] || curl -sSL -o build/android.jar \
  https://repo1.maven.org/maven2/com/google/android/android/4.1.1.4/android-4.1.1.4.jar
[ -f build/dx.jar ] || curl -sSL -o build/dx.jar \
  https://repo1.maven.org/maven2/com/jakewharton/android/repackaged/dalvik-dx/14.0.0_r21/dalvik-dx-14.0.0_r21.jar
python3 -c "import pyaxml" 2>/dev/null || pip install pyaxml

# 1. Compilar e converter para DEX
javac --release 8 -cp build/android.jar -d build/classes \
  src/br/com/cltpj/simulador/MainActivity.java
java -cp build/dx.jar com.android.dx.command.Main --dex --min-sdk-version=21 \
  --output=build/apk/classes.dex build/classes

# 2. AndroidManifest.xml em formato binário (AXML)
python3 - <<'PY'
from pyaxml import AXML
import lxml.etree as etree
a = AXML()
a.from_xml(etree.parse("AndroidManifest.xml").getroot())
open("build/apk/AndroidManifest.xml", "wb").write(a.pack())
PY

# 3. Empacotar o web app como asset e fechar o APK
cp ../index.html build/apk/assets/index.html
rm -f build/CLTxPJ.apk
(cd build/apk && zip -X -r ../CLTxPJ.apk classes.dex AndroidManifest.xml assets >/dev/null)

# 4. Assinar (chave de depuração incluída no repositório)
jarsigner -keystore debug.keystore -storepass android -keypass android \
  -sigalg SHA256withRSA -digestalg SHA-256 build/CLTxPJ.apk cltpj
cp build/CLTxPJ.apk ../CLTxPJ.apk
echo "OK: $(realpath ../CLTxPJ.apk)"
