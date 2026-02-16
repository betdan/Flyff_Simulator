IF OBJECT_ID ('dbo.sp_int_cons_ahoProgTcr') IS NOT NULL
	DROP PROCEDURE dbo.sp_int_cons_ahoProgTcr
GO

create procedure dbo.sp_int_cons_ahoProgTcr (
   @i_operacion     char(1)     = 'C'
  ,@i_tarjeta       varchar(40) = null
  ,@i_cuenta        varchar(255) = null
  ,@i_moneda        varchar(10) = null
  ,@i_monto         money       = null  
  ,@i_trama_respuesta     varchar(16000) = NULL
  ,@i_ssn           int       = null      
  ,@i_fecha         datetime  = null
  ,@i_id_ahoPrg     int       = null  
  ,@i_error         varchar(10)  = null  
)
   
 as                                  
/***************************************************************************************/ 
/* Archivo: sp_int_cons_ahoProgTcr.sp                                                  */ 
/* Base de Datos: cob_interfaz                                                         */ 
/* Producto: Banca Virtual                                                             */
/* Disenado por: Rafael Sanchez                                                        */
/* Fecha de escritura: 29/10/2018                                                      */
/***************************************************************************************/ 
/* Realiza la creacion de la trama que va a ATM para realizar el ahorro programado     */
/* con TCR segun los parametros solicitados                                            */                                                                                      
/***************************************************************************************/ 
/*   REF FECHA       NOMBRE              DESCRIPCION                                   */ 
/***************************************************************************************/ 
/*                  Rafael Sanchez  Emision Inicial                                    */
/* 001              Rafael Sanchez  Agregar los registros un dia antes de vencimiento  */
/*                                  Grabar el concepto y otros en detalle caso exitoso */
/* 002              Rafael Sanchez  Parametro de control de tiempo de ejecucion        */
/* 003              Rafael Sanchez  Correccion de envio de cuenta IBAN en concepto     */
/* 004              Rafael Sanchez  Notificaciones Cuotas cobradas o no cobrada        */
/* 005              Rafael Sanchez  Cambio de uso de la tabla cobis..cl_parametro      */
/* 006              Rafael Sanchez  Ajustes a la bitacora                              */
/* 007              Carlos Muñoz    2021080610330880  - Incidente   No se acreditó     */
/*                                  cuota en cuenta de Plan Dabuenavida                */
/***************************************************************************************/


declare @w_return      int 
       ,@w_ssn         int
       ,@w_num_error   int
       ,@w_codigo_msg  varchar(5)
       ,@w_num_comprob varchar(25)
       ,@w_moneda      int
       ,@w_intentos_pagos   int
       ,@w_fecha            datetime
       ,@w_intentos_fpagos  int 
       ,@w_cant_intent_pago int
       ,@w_cant_procesados  int       
       ,@w_cant_intent_frecuencia  int
       ,@w_estado_aho              varchar(10)  
       ,@w_operacion               varchar(10)  
       ,@w_usuario                 varchar(50)
       
       ,@w_trama_ath_salida      varchar(125)     
   ,@w_error                     int           
   ,@w_msg_error                 varchar(255)  
   ,@w_caracterAceptacion        char(1)               
   ,@w_fecha_solicitud           varchar(30)   
   ,@w_tasa_cambio               float         
   ,@w_moneda_tasa               varchar(10)   
   ,@w_monto                     money         
   ,@w_costoTransaccion          money         
   ,@w_codMsgRespuesta           int           
   ,@w_msgRespuesta              varchar(255)  
   ,@w_ultimoMensaje             int           
   ,@w_total                     int      
   ,@w_tipo_operacion_acreditar  varchar(10)     
   ,@w_cuenta                    varchar(40) 
   ,@w_desc_error                varchar(40) 
   ,@w_Idservicio                varchar(40) 
   ,@w_canal                     varchar(40) 
   ,@w_error_str                 varchar(10) 
   ,@w_concepto                  varchar(255)
   ,@w_intervalo_ejec            int            --REF--002
   ,@w_cuenta_iban               varchar(40)

select @w_moneda = mo_moneda from cobis..cl_moneda where mo_codext = @i_moneda    
--select @w_fecha = fp_fecha from cobis..ba_fecha_proceso 
select @w_fecha = dateadd(dd,1,convert(varchar,getdate(),101))


exec @w_return = cob_admin..sp_adm_genera_comprob 
    @o_num_comprob = @w_num_comprob out 
   ,@o_secuencial  = @w_ssn         out 

set @w_cant_intent_pago = 0
set @w_cant_procesados  = 0
set @w_estado_aho = 'VIGENTE' 
set @w_tipo_operacion_acreditar = ''
set @w_num_error = 0
set @w_intervalo_ejec = 60
set @w_return = 0


select @w_intervalo_ejec = pa_int   --REF--002
from cobis..cl_parametro 
where pa_nemonico = 'INTEJE'  
   and pa_empresa = 4  
   and pa_producto = 'BVI'

select @w_Idservicio = pa_char 
from cobis..cl_parametro 
where pa_nemonico = 'IDSAPT'  
   and pa_empresa = 4  
   and pa_producto = 'BVI'
   
select @w_canal = pa_char 
from cobis..cl_parametro 
where pa_nemonico = 'CANAPT'  
   and pa_empresa = 4  
   and pa_producto = 'BVI'   

select @w_usuario = pa_char 
from cobis..cl_parametro 
where pa_nemonico = 'USUAPT'  
   and pa_empresa = 4  
   and pa_producto = 'BVI'

select @w_intentos_pagos = pa_tinyint 
from cobis..cl_parametro 
where pa_nemonico = 'INTPAG'  
   and pa_empresa = 4  
   and pa_producto = 'BVI'

select @w_intentos_fpagos  = pa_tinyint 
from cobis..cl_parametro 
where pa_nemonico = 'INTFPG' 
   and pa_empresa  = 4 
   and pa_producto = 'BVI'   
   
select @w_operacion = pa_char 
from cobis..cl_parametro 
where pa_nemonico = 'OPEAPT'  
   and pa_empresa = 4  
   and pa_producto = 'BVI'
   
if exists (select 1 
           from cob_remesas..re_reg_control  
           where fp_estado  in('C','B')
          ) 
begin  
   GOTO SALIR
end--verificacion de procesos b      
--Consulta los registros a ser enviado a ATH para aplicar cargos

--UPDATE cob_interfaz..in_datos_ejec_ser_ahp
--SET des_fecha = dateadd(yy,-5,des_fecha)

if @i_operacion = 'C'
begin
   --REF--002
   if exists (select * from cob_interfaz..in_datos_ejec_ser_ahp
              where datediff(mi,des_fecha,getdate()) >  @w_intervalo_ejec
             )
   begin
   select b.ap_id             AS id_aho_programado
         ,a.ap_cuenta         AS nro_cuenta               
         ,a.ap_fecha_pago     AS fecha_pago
         ,ap_tarjeta_origen   AS nroTarjeta
         ,(select mo_codext from cobis..cl_moneda where mo_moneda = a.ap_moneda )         AS moneda
         ,a.ap_monto        AS monto
         ,@w_operacion      AS i_operacion
         ,@w_ssn            AS ssn
         ,@w_canal          AS canal 
         ,''                AS tramaSalida 
   from cob_bvirtual..bv_pago_ahp a
       ,cob_bvirtual..bv_ahorro_programado b
       ,cob_ahorros..ah_cuenta c
       , cobis..cl_ente d
   where ap_fecha_pago <= @w_fecha
     and pahp_chk_pago = 0
     and ap_id = ap_id_cta
     and ap_estado = 'VIGENTE'
     and ISnull(a.ap_cant_intent_pago,0) <= @w_intentos_pagos
    AND  b.ap_cuenta=c.ah_cta_banco
	AND c.ah_cliente=d.en_ente
	and en_estado in (select C.codigo -- 2021080610330880
                           from cobis..cl_tabla T, cobis..cl_catalogo C
                           where T.codigo = C.tabla
                           and T.tabla = 'cl_estado_autoriza'
                           and C.estado = 'V')
     and ISnull(ap_fecha_ult_intento,dateadd(dd,-1,@w_fecha) ) < @w_fecha
     and ap_tarjeta_origen IS NOT NULL

   UNION 
    --Para traerse un dia antes de vencer la ultima cuota
   select b.ap_id             AS id_aho_programado
         ,a.ap_cuenta         AS nro_cuenta               
         ,a.ap_fecha_pago     AS fecha_pago
         ,ap_tarjeta_origen   AS nroTarjeta
         ,(select mo_codext from cobis..cl_moneda where mo_moneda = a.ap_moneda )         AS moneda
         ,a.ap_monto        AS monto
         ,@w_operacion      AS i_operacion
         ,@w_ssn            AS ssn
         ,@w_canal          AS canal 
         ,''                AS tramaSalida 
   from cob_bvirtual..bv_pago_ahp a
       ,cob_bvirtual..bv_ahorro_programado b
        ,cob_ahorros..ah_cuenta c
       , cobis..cl_ente d
   where ap_fecha_pago = dateadd(dd,1,@w_fecha) --fecha pago sea un dia despues
     and ap_fecha_venc = dateadd(dd,1,@w_fecha) --fecha pago sea un dia despues
     and pahp_chk_pago = 0
     and ap_id = ap_id_cta
     and ap_estado = 'VIGENTE'
     and ISnull(a.ap_cant_intent_pago,0) <= @w_intentos_pagos
     AND  b.ap_cuenta=c.ah_cta_banco
	AND c.ah_cliente=d.en_ente
	and en_estado in (select C.codigo --2021080610330880
                           from cobis..cl_tabla T, cobis..cl_catalogo C
                           where T.codigo = C.tabla
                           and T.tabla = 'cl_estado_autoriza'
                           and C.estado = 'V')
     and ISnull(ap_fecha_ult_intento,dateadd(dd,-1,@w_fecha) ) < @w_fecha
     and ap_tarjeta_origen IS NOT NULL

   set @w_cant_procesados = @@ROWCOUNT
   if @w_cant_procesados IS NULL
      set @w_cant_procesados = 0
       
   update cob_interfaz..in_datos_ejec_ser_ahp 
      set des_procesados = @w_cant_procesados
         ,des_fecha = getdate()
              

   /*ENVIAR PARAMETRIA*/
   SELECT 'ip_MQ'      = (SELECT pa_char FROM cobis..cl_parametro WHERE pa_nemonico = 'IPMQBR')
         ,'channel_MQ' = (SELECT pa_char FROM cobis..cl_parametro WHERE pa_nemonico = 'CHANMQ')
         ,'port_MQ'    = (SELECT pa_char FROM cobis..cl_parametro WHERE pa_nemonico = 'PORTMQ')
         ,'queue_MQ'   = (SELECT pa_char FROM cobis..cl_parametro WHERE pa_nemonico = 'QUMAMQ')
   end -- --REF--002 FIN sino se cumple el intervalo de tiempo
end


--Actualiza los registros los registros enviados a ATH para aplicar cargos         
if @i_operacion = 'U'
begin
   set @w_codigo_msg = substring(@w_operacion,1,4)
   
   
   if isnull(@i_trama_respuesta,'') <> ''   
   begin  
      if @i_trama_respuesta = "ERROR"
      begin
         set @i_trama_respuesta = "ATH no respondio"
         set @i_error = "-1"
         set @w_num_error = -1
      end
   end
 
   --*******************************************************
   --*******Si se efectuo el pago exitosamente**************
   --*******************************************************
   if (@i_error = "00")   
   begin            
      select @w_concepto = pa_char 
      from cobis..cl_parametro 
      where pa_nemonico = 'CAHPTC'  
        and pa_empresa = 4  
        and pa_producto = 'BVI'    
   
      if exists(select 1 from cob_ahorros..ah_cuenta where ah_cta_banco = @i_cuenta)
      begin--REF-003
         select @w_cuenta = ah_cuenta_cliente,@w_cuenta_iban = ah_cuenta_iban from cob_ahorros..ah_cuenta where ah_cta_banco = @i_cuenta
      end
      else
      begin 
         if exists(select 1 from cob_cuentas..cc_ctacte where cc_cta_banco = @i_cuenta)     
         begin       --REF-003                    
            select @w_cuenta = cc_cuenta_cliente,@w_cuenta_iban = cc_cuenta_iban from cob_cuentas..cc_ctacte where cc_cta_banco = @i_cuenta
         end   
      end
      
      --select @w_concepto = @w_concepto + ' '+ @w_cuenta_iban
   
   
      --Se guarda la trama de Respuesta de ATH 
      if isnull(@i_trama_respuesta,'') <> ''
         exec cob_interfaz..sp_int_guarda_trama_ath
     	    @i_idServicio       = @w_Idservicio --'AHOPROGTCR'
     	   ,@i_ssn              = @i_ssn 
     	   ,@i_operacion        = 'E'   
     	   ,@i_numero_operacion = @i_tarjeta 
     	   ,@i_trama_numero     = @w_codigo_msg
     	   ,@i_trama            = @i_trama_respuesta
     	   ,@o_error            = @w_num_error out        

      --Actualizo los campos de la tabla de detalle de cobros de ahorro programado
      
      update cob_bvirtual..bv_pago_ahp
         set ap_fecha_ult_intento  = @w_fecha
            ,ap_fecha_pago_exitosa = getdate()
            ,pahp_chk_pago         = 1
			,ap_error              = @w_concepto --@w_concepto --'PAGO REALIZADO'
			,ap_coderror           = 0			
            ,ap_cant_intent_pago   = isnull(ap_cant_intent_pago,0) + 1
      where ap_id_cta          = @i_id_ahoPrg
         and ap_cuenta         = @i_cuenta
         and ap_fecha_pago     = @i_fecha
         and ap_moneda         = @w_moneda     
         and ap_monto          = @i_monto 	
         
      if @@ROWCOUNT = 0
      begin
         set @w_num_error = 357602 --'ERROR ACTUALIZANDO TABLA bv_pago_ahp HORROS PROGRAMADOS'
         goto SALIR
      end   
      
      --********************INICIO REALIZAR EL CREDITO A LA CUENTA**********************
      
      if exists(select 1 from cob_ahorros..ah_cuenta where ah_cta_banco = @i_cuenta)
      begin
         set @w_tipo_operacion_acreditar = 'AHO'    
         select @w_cuenta = ah_cuenta_cliente from cob_ahorros..ah_cuenta where ah_cta_banco = @i_cuenta
      end
      else
      begin 
         if exists(select 1 from cob_cuentas..cc_ctacte where cc_cta_banco = @i_cuenta)     
         begin    
            set @w_tipo_operacion_acreditar = 'CTA'                          
            select @w_cuenta = cc_cuenta_cliente from cob_cuentas..cc_ctacte where cc_cta_banco = @i_cuenta
         end   
      end
  
      if isnull(@w_tipo_operacion_acreditar,'') = ''
      begin
         set @w_num_error = 540070 --'PARAMETRO tipo_operacion_acreditar VACIO '
         goto SALIR
      end  

      exec @w_return = cob_interfaz..sp_int_ahorro_program_tcr                                   
         @i_idServicio                    = @w_Idservicio   
        ,@i_idTransaccion                 = @w_num_comprob                 --03
        ,@i_identificadorSesion           = @w_num_comprob                 --04
        ,@i_canal                         = @w_canal                           --06
        ,@i_usuario                       = @w_usuario                     --07
        ,@i_idioma                        = 'ES'                           --08
        ,@i_operacion                     = 'R'                            --11
        ,@i_tipo_operacion_acreditar      = @w_tipo_operacion_acreditar    --12
        ,@i_numero_operacion_acreditar    = @w_cuenta                      --13
        ,@i_moneda_operacion_acreditar    = @i_moneda                      --14
        ,@i_tipo_operacion_debitar        = 'TCR'                          --15
        ,@i_numero_operacion_debitar      = @i_tarjeta                     --16
        ,@i_tipo_solicitud                = 'P'                            --17
        ,@i_monto_solicitud               = @i_monto                       --18
        ,@i_plazo_solicitud               = 0                              --19
        ,@i_trama_ath_entrada             = @i_trama_respuesta            --20
        ,@i_ssn                           = @i_ssn                         --21
        ,@o_trama_ath_salida           = @w_trama_ath_salida      out   --22
        ,@o_error                      = @w_error                 out   --23
        ,@o_msg_error                  = @w_msg_error             out   --24
        ,@o_num_comprob                = @w_num_comprob           out   --25
        ,@o_caracterAceptacion         = @w_caracterAceptacion    out   --26
        ,@o_ssn                        = @w_ssn                   out   --27 
        ,@o_fecha_solicitud            = @w_fecha_solicitud       out   --28
        ,@o_tasa_cambio                = @w_tasa_cambio           out   --29
        ,@o_moneda_tasa                = @w_moneda_tasa           out   --30
        ,@o_monto                      = @w_monto                 out   --31 
        ,@o_costoTransaccion           = @w_costoTransaccion      out   --32 
        ,@o_codMsgRespuesta            = @w_codMsgRespuesta       out   --33 
        ,@o_msgRespuesta               = @w_msgRespuesta          out   --34 
        ,@o_ultimoMensaje              = @w_ultimoMensaje         out   --35 
        ,@o_total                      = @w_total                 out   --36  

      if @w_error != 0 or @w_return != 0
      begin 
	     if @w_error = 0 
		    select @w_num_error = @w_return 
		 else  
            select @w_num_error = @w_error
         goto SALIR
      end
      --********************FIN REALIZAR EL CARGO A LA CUENTA***************************
      --RF-004 NOTIFICACION POR CUOTA COBRADA   
      execute cob_bvirtual..sp_dbav_notifica_sms_email
              @s_user = @w_usuario,
              @i_cta_banco = @i_cuenta,
              @i_tipo_envio = 'C', --Aplicacion de Credito Automatico 
              @i_fecha_pago = @w_fecha              
   end 
   --*******************************************************
   --************Si Ocurrio un error ***********************
   --*******************************************************
   else 
   begin
      --Se guarda la trama de Salida a ATH 
      if isnull(@i_trama_respuesta,'') <> ''
         exec cob_interfaz..sp_int_guarda_trama_ath
     	    @i_idServicio       = @w_Idservicio --'AHOPROGTCR'
     	   ,@i_ssn              = @i_ssn 
     	   ,@i_operacion        = 'E'   
     	   ,@i_numero_operacion = @i_tarjeta 
     	   ,@i_trama_numero     = @w_codigo_msg
     	   ,@i_trama            = @i_trama_respuesta
     	   ,@o_error            = @w_num_error out    
      
      select @w_cant_intent_pago =  isnull(ap_cant_intent_pago,0)
      from cob_bvirtual..bv_pago_ahp
      where ap_id_cta          = @i_id_ahoPrg
         and ap_cuenta         = @i_cuenta
         and ap_fecha_pago     = @i_fecha
         and ap_moneda         = @w_moneda     
         and ap_monto          = @i_monto  
         
      select @w_cant_intent_pago   = @w_cant_intent_pago + 1

      select @w_error_str = replicate('0',2-len(convert(varchar(5),@i_error))) + convert(varchar(5),@i_error)

      select @w_num_error = convert(int, c.valor)
      from cob_admin..ad_tabla t, cob_admin..ad_catalogo c
      where t.codigo = c.tabla
		  and t.tabla = 'dv_homol_error_ath'
		  and c.codigo = @w_error_str
						  
      if @@rowcount = 0
         select @w_num_error = 180936 --Error Generico

               	  	  
      select @w_desc_error = mensaje
      from cobis..cl_errores
      where numero = @w_num_error
      
      
      update cob_bvirtual..bv_pago_ahp
         set ap_cant_intent_pago   = @w_cant_intent_pago
            ,ap_fecha_ult_intento = @w_fecha
            ,ap_coderror          = @w_num_error
            ,ap_error          =  @w_desc_error
      where ap_id_cta          = @i_id_ahoPrg
         and ap_cuenta         = @i_cuenta
         and ap_fecha_pago     = @i_fecha
         and ap_moneda         = @w_moneda     
         and ap_monto          = @i_monto      
       
      if @@ROWCOUNT = 0 
      begin 
         select @w_num_error = 357602--'ERROR ACTUALIZANDO TABLA bv_pago_ahp HORROS PROGRAMADOS'
         goto SALIR
      end

      select @w_cant_intent_frecuencia = ap_cant_intent_frecuencia 
      from cob_bvirtual..bv_ahorro_programado 
      where ap_id = @i_id_ahoPrg  
            
         
      if @w_cant_intent_pago > @w_intentos_pagos
      begin 
         select @w_cant_intent_frecuencia = @w_cant_intent_frecuencia + 1 
          
         if @w_cant_intent_frecuencia > @w_intentos_fpagos 
            select @w_estado_aho = 'CANCELADO' 
 
         update cob_bvirtual..bv_ahorro_programado 
            set ap_cant_intent_frecuencia = @w_cant_intent_frecuencia 
               ,ap_estado                 = @w_estado_aho 
         where ap_id = @i_id_ahoPrg 

         if @@ROWCOUNT = 0 
         begin 
            select @w_num_error = 357602--'ERROR ACTUALIZANDO TABLA bv_ahorro_programado AHORROS PROGRAMADOS'
            goto SALIR
         end
         
      end  -- Lo genera el proceso de cargo a TCR        
      --RF-004 NOTIFICACION POR CUOTA NO COBRADA
      execute cob_bvirtual..sp_dbav_notifica_sms_email
              @s_user = @w_usuario,
              @i_cta_banco = @i_cuenta,
              @i_tipo_envio = 'R', --Rechazo de Credito Automatico
              @i_fecha_pago = @w_fecha
   end
end


SALIR:
   if (@w_num_error !=0)
   begin
      insert into cob_admin..ad_bitacora_servicios
       (    bs_fecha_proceso,	  bs_secuencial,		  bs_idServicio,		bs_versionServicio				
           ,bs_idTransaccion,	  bs_identificadorSesion, bs_fechaOperacion,	bs_canal									
           ,bs_usuario		,	  bs_idioma,  	          bs_xml,               bs_hora										
           ,bs_autorizacion ,     bs_msgerror,            bs_numero_comprobante,bs_correccion 
           ,bs_sec_correccion,    bs_origenPeticion,      bs_sybase_error
	 
      )
      values
      (		@w_fecha,             @i_ssn,	              @w_Idservicio,		'1.0'
           ,@w_num_comprob,	      @w_num_comprob,         @w_fecha,	            @w_canal									
           ,@w_usuario	    ,     'ES',		              NULL,		            getdate()
           ,0               ,     @w_msg_error,           @w_num_comprob,       null 
           ,null            ,     null,                   @w_num_error 
       )
   end

return 0



GO

