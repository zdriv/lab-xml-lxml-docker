<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0"
  xmlns:xsl="http://www.w3.org/1999/XSL/Transform">

  <xsl:output method="html" indent="yes"/>

  <xsl:template match="/">
    <html>
      <head>
        <title>Reporte de Transacción</title>
        <style>
          body { font-family: Arial, sans-serif; margin: 40px; }
          table { border-collapse: collapse; width: 60%; }
          th, td { border: 1px solid #ccc; padding: 8px; text-align: left; }
          th { background-color: #4CAF50; color: white; }
          h1 { color: #333; }
        </style>
      </head>
      <body>
        <h1>Reporte de Transacción</h1>
        <table>
          <tr><th>Campo</th><th>Valor</th></tr>
          <tr><td>ID</td><td><xsl:value-of select="transaccion/id"/></td></tr>
          <tr><td>Fecha</td><td><xsl:value-of select="transaccion/fecha"/></td></tr>
          <tr><td>Monto</td><td><xsl:value-of select="transaccion/monto"/></td></tr>
          <tr><td>Moneda</td><td><xsl:value-of select="transaccion/moneda"/></td></tr>
          <tr><td>Estado</td><td><xsl:value-of select="transaccion/estado"/></td></tr>
        </table>
      </body>
    </html>
  </xsl:template>

</xsl:stylesheet>