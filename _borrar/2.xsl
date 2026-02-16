<xsl:stylesheet version="1.0" extension-element-prefixes="dp" exclude-result-prefixes="dp" xmlns:xsl="http://www.w3.org/1999/XSL/Transform" xmlns:dp="http://www.datapower.com/extensions" xmlns:date="http://exslt.org/dates-and-times">
	<xsl:output method="text" omit-xml-declaration="yes"/>
	<xsl:template match="*[local-name()='Envelope']/*[local-name()='Body']/*[local-name()='NotificarNovedadesDispositivo']/*[local-name()='Request']">
		<!--<xsl:variable name="backEndUrl">http://davik8s:8080/security-cns/v1/updatenotificationdevice/api/v1/UpdateNotificationDevices/create-notifications</xsl:variable>-->
		<xsl:variable name="backEndUrl">http://daviaplicacionesdesa.daviviendacr.com/security/v1/updatenotificationdevice/api/v1/UpdateNotificationDevices/create-notifications</xsl:variable>
		<dp:set-http-request-header name="'Content-Type'" value="'application/json'"/>
		<dp:set-variable name="'var://service/routing-url'" value="$backEndUrl"/>
		<!--<dp:set-variable name="'var://service/URI'" value="'/security-cns/v1/updatenotificationdevice/api/v1/UpdateNotificationDevices/create-notifications'"/>-->
		<dp:set-variable name="'var://service/URI'" value="'/security/v1/updatenotificationdevice/api/v1/UpdateNotificationDevices/create-notifications'"/>
		<xsl:text>{</xsl:text>
		<xsl:text>"body": {</xsl:text>
		<xsl:text>"dataHeader": {</xsl:text>
		<xsl:text>"nombreOperacion":"</xsl:text>
		<xsl:value-of select="*[local-name()='DataHeader']/*[local-name()='nombreOperacion']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"total":"</xsl:text>
		<xsl:value-of select="*[local-name()='DataHeader']/*[local-name()='total']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"jornada":"</xsl:text>
		<xsl:value-of select="*[local-name()='DataHeader']/*[local-name()='jornada']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"canal":"</xsl:text>
		<xsl:value-of select="*[local-name()='DataHeader']/*[local-name()='canal']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"modoDeOperacion":"</xsl:text>
		<xsl:value-of select="*[local-name()='DataHeader']/*[local-name()='modoDeOperacion']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"usuario":"</xsl:text>
		<xsl:value-of select="*[local-name()='DataHeader']/*[local-name()='usuario']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"perfil":"</xsl:text>
		<xsl:value-of select="*[local-name()='DataHeader']/*[local-name()='perfil']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"versionServicio":"</xsl:text>
		<xsl:value-of select="*[local-name()='DataHeader']/*[local-name()='versionServicio']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"idTransaccion":"</xsl:text>
		<xsl:value-of select="*[local-name()='DataHeader']/*[local-name()='idTransaccion']/text()"/>
		<xsl:text>"</xsl:text>
		<xsl:text>},</xsl:text>
		<!--dataHeader-->
		<xsl:text>"data": {</xsl:text>
		<xsl:text>"idSesion":"</xsl:text>
		<xsl:value-of select="*[local-name()='Data']/*[local-name()='idSesion']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"codIdioma":"</xsl:text>
		<xsl:value-of select="*[local-name()='Data']/*[local-name()='codIdioma']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"valOrigen":"</xsl:text>
		<xsl:value-of select="*[local-name()='Data']/*[local-name()='valOrigen']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"codPais":"</xsl:text>
		<xsl:value-of select="*[local-name()='Data']/*[local-name()='codPais']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"codTipoIdentificacion":"</xsl:text>
		<xsl:value-of select="*[local-name()='Data']/*[local-name()='codTipoIdentificacion']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"valNumeroIdentificacion":"</xsl:text>
		<xsl:value-of select="*[local-name()='Data']/*[local-name()='valNumeroIdentificacion']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"valTipoOperacion":"</xsl:text>
		<xsl:value-of select="*[local-name()='Data']/*[local-name()='valTipoOperacion']/text()"/>
		<xsl:text>",</xsl:text>

		<!-- Procesar las registroDispositivo -->
		<xsl:text>"registroDispositivo":{</xsl:text>
		<xsl:text>"valFechaRegistroDispositivo":"</xsl:text>
		<xsl:value-of select="*[local-name()='Data']/*[local-name()='RegistroDispositivo']/*[local-name()='valFechaRegistroDispositivo']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"valMontoOperacion":"</xsl:text>
		<xsl:value-of select="*[local-name()='Data']/*[local-name()='RegistroDispositivo']/*[local-name()='valMontoOperacion']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"valMarcaDispositivo":"</xsl:text>
		<xsl:value-of select="*[local-name()='Data']/*[local-name()='RegistroDispositivo']/*[local-name()='valMarcaDispositivo']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"valSistemaOperativo":"</xsl:text>
		<xsl:value-of select="*[local-name()='Data']/*[local-name()='RegistroDispositivo']/*[local-name()='valSistemaOperativo']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"valLocalizacionGeografica":"</xsl:text>
		<xsl:value-of select="*[local-name()='Data']/*[local-name()='RegistroDispositivo']/*[local-name()='valLocalizacionGeografica']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"valIndicadorBiometria":"</xsl:text>
		<xsl:value-of select="*[local-name()='Data']/*[local-name()='RegistroDispositivo']/*[local-name()='valIndicadorBiometria']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"valIndicadorOTP":"</xsl:text>
		<xsl:value-of select="*[local-name()='Data']/*[local-name()='RegistroDispositivo']/*[local-name()='valIndicadorOTP']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"valInformacionDispositivo":"</xsl:text>
		<xsl:value-of select="*[local-name()='Data']/*[local-name()='RegistroDispositivo']/*[local-name()='valInformacionDispositivo']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"valSO":"</xsl:text>
		<xsl:value-of select="*[local-name()='Data']/*[local-name()='RegistroDispositivo']/*[local-name()='valSO']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"valUUIDDispositivo":"</xsl:text>
		<xsl:value-of select="*[local-name()='Data']/*[local-name()='RegistroDispositivo']/*[local-name()='valUUIDDispositivo']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"valTipoEnrolamiento":"</xsl:text>
		<xsl:value-of select="*[local-name()='Data']/*[local-name()='RegistroDispositivo']/*[local-name()='valTipoEnrolamiento']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"valAgenteUsuario":"</xsl:text>
		<xsl:value-of select="*[local-name()='Data']/*[local-name()='RegistroDispositivo']/*[local-name()='valAgenteUsuario']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"valAppId":"</xsl:text>
		<xsl:value-of select="*[local-name()='Data']/*[local-name()='RegistroDispositivo']/*[local-name()='valAppId']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"valIPReenviada":"</xsl:text>
		<xsl:value-of select="*[local-name()='Data']/*[local-name()='RegistroDispositivo']/*[local-name()='valIPReenviada']/text()"/>
		<xsl:text>"},</xsl:text>


		<!-- Procesar las notificacionesPush -->
		<xsl:text>"notificacionesPush":{</xsl:text>
		<xsl:text>"valFlagNotificacionEncendida":"</xsl:text>
		<xsl:value-of select="*[local-name()='Data']/*[local-name()='NotificacionesPush']/*[local-name()='valFlagNotificacionEncendida']/text()"/>
		<xsl:text>",</xsl:text>
		<xsl:text>"valFechaNotificacion":"</xsl:text>
		<xsl:value-of select="*[local-name()='Data']/*[local-name()='NotificacionesPush']/*[local-name()='valFechaNotificacion']/text()"/>
		<xsl:text>"</xsl:text>
		<xsl:text>}</xsl:text>

		<!--data-->
		<xsl:text>}</xsl:text>
		<!--body-->
		<xsl:text>}</xsl:text>
		<!--Principal-->
		<xsl:text>}</xsl:text>
	</xsl:template>
</xsl:stylesheet>