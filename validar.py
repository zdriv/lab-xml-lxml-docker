from lxml import etree
import sys
import os

def validar_y_parsear(archivo_xml, archivo_xsd, reporte_html):
    # Cargar esquema XSD
    schema_doc = etree.parse(archivo_xsd)
    schema = etree.XMLSchema(schema_doc)

    # Cargar documento XML
    xml_doc = etree.parse(archivo_xml)

    # Validación
    es_valido = schema.validate(xml_doc)

    print(f"\n{'='*60}")
    print(f"Archivo: {archivo_xml}")
    print(f"Validación XSD: {'VÁLIDO' if es_valido else 'INVÁLIDO'}")
    print(f"{'='*60}\n")

    if not es_valido:
        print("Errores detectados:")
        for error in schema.error_log:
            print(f"  - Línea {error.line}: {error.message}")

    # Parsing y detección de tipos de datos
    root = xml_doc.getroot()
    print(f"\nElemento raíz: {root.tag}")
    print("Campos detectados:")

    tipos = {}
    for child in root:
        valor = child.text.strip()
        tipo_detectado = detectar_tipo(valor)
        tipos[child.tag] = {'valor': valor, 'tipo': tipo_detectado}
        print(f"  - {child.tag}: '{valor}' -> {tipo_detectado}")

    # Generar reporte HTML mediante XSLT
    xslt_doc = etree.parse(reporte_html)
    transform = etree.XSLT(xslt_doc)
    resultado = transform(xml_doc)

    nombre_reporte = 'reporte_validacion.html'
    with open(nombre_reporte, 'wb') as f:
        f.write(etree.tostring(resultado, pretty_print=True))

    print(f"\n[x] Reporte HTML generado: {nombre_reporte}")

    return es_valido

def detectar_tipo(valor):
    """Detecta el tipo de dato de un valor de texto"""
    try:
        int(valor)
        return 'integer'
    except ValueError:
        pass
    try:
        float(valor)
        return 'decimal'
    except ValueError:
        pass
    # Detección básica de fecha ISO
    import re
    if re.match(r'^\d{4}-\d{2}-\d{2}$', valor):
        return 'date'
    return 'string'

if __name__ == '__main__':
    archivo = sys.argv[1] if len(sys.argv) > 1 else 'transaccion.xml'
    validar_y_parsear(archivo, 'esquema.xsd', 'reporte.xslt')