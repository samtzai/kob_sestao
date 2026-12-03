from common import dirnote

def html():
    return f'''
<section class="page dibujos">
<style>
.dibujos{{background:url(img/papel_arrugado.jpg) center/cover}}
.dibujos .d{{position:absolute;background:center/cover;mix-blend-mode:multiply;box-shadow:0 0 0 .2mm rgba(0,0,0,.08)}}
.dibujos .tit{{position:absolute;left:14mm;top:9mm;font:13pt "Anton";letter-spacing:.12em;color:rgba(31,27,24,.55)}}
.dibujos .fecha{{position:absolute;left:13mm;top:39mm;font:23pt "Gochi Hand";color:#d0281c;transform:rotate(-6deg);letter-spacing:.06em;opacity:.92}}
.dibujos .pliegue{{position:absolute;left:0;right:0;height:.6mm;background:linear-gradient(rgba(0,0,0,.12),rgba(255,255,255,.5))}}
</style>
<div class="tit">DIBUJOS RESCATADOS DE LA PAPELERA</div>
<div class="cut d" style="left:12mm;top:18mm;width:112mm;height:84mm;background-image:url(img/dibujo_nino_espirales.jpg);transform:rotate(-1deg)"></div>
<div class="cut d" style="left:92mm;top:109mm;width:106mm;height:79.5mm;background-image:url(img/dibujo_concha_monte.jpg);transform:rotate(1.2deg)"></div>
<div class="cut d" style="left:12mm;top:196mm;width:112mm;height:84mm;background-image:url(img/dibujo_fabrica_luna_roja.jpg);transform:rotate(-1.2deg)"><div class="fecha">9-XII</div></div>
{dirnote(12, "Los dibujos de la papelera", "Interludio A · Maite · A2")}
</section>'''
