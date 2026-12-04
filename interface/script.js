const MOTORISTAS_PRONTOS = [
  {nome:"Carlos Silva", carro:"Onix Preto", placa:"ABC-1234", foto:"https://randomuser.me/api/portraits/men/32.jpg"},
  {nome:"João Santos", carro:"HB20 Branco", placa:"DEF-5678", foto:"https://randomuser.me/api/portraits/men/45.jpg"},
  {nome:"Maria Oliveira", carro:"Gol Prata", placa:"GHI-9012", foto:"https://randomuser.me/api/portraits/women/44.jpg"},
  {nome:"Pedro Costa", carro:"Cronos Cinza", placa:"JKL-3456", foto:"https://randomuser.me/api/portraits/men/67.jpg"},
  {nome:"Ana Souza", carro:"Argo Vermelho", placa:"MNO-7890", foto:"https://randomuser.me/api/portraits/women/68.jpg"},
  {nome:"Rafael Lima", carro:"Virtus Azul", placa:"PQR-1122", foto:"https://randomuser.me/api/portraits/men/11.jpg"},
];

// Salva no navegador - não precisa de app.py
let motoristas = JSON.parse(localStorage.getItem("bpp_motoristas") || "[]");
let passageiros = JSON.parse(localStorage.getItem("bpp_passageiros") || "[]");
let corridas = JSON.parse(localStorage.getItem("bpp_corridas") || "[]");
let motoristaSelecionado = 0;
let mapa = null, marcadorOrigem = null, marcadorDestino = null;
let passoAtual = 1;

function salvar(){
  localStorage.setItem("bpp_motoristas", JSON.stringify(motoristas));
  localStorage.setItem("bpp_passageiros", JSON.stringify(passageiros));
  localStorage.setItem("bpp_corridas", JSON.stringify(corridas));
}

function mostrar(id){
  document.querySelectorAll(".aba").forEach(a=>a.classList.add("hidden"));
  document.getElementById(id).classList.remove("hidden");
  if(id==="corrida") setTimeout(iniciarMapa, 200);
  atualizarTudo();
}

function calcularTotal(){
  let km = parseFloat(document.getElementById("c_km").value) || 0;
  return 5 + (km * 2.5);
}

function irPasso(n){
  if(n===2){
    if(!document.getElementById("c_origem").value.trim()){ alert("Digite a origem"); return; }
    if(passageiros.length===0){ alert("Cadastre primeiro 1 passageiro"); mostrar('passageiro'); return; }
    if(motoristas.length===0){ alert("Escolha primeiro um motorista"); mostrar('motorista'); return; }
  }
  if(n===3){
    if(!document.getElementById("c_destino").value.trim()){ alert("Digite o destino"); return; }
  }
  passoAtual=n;
  [1,2,3].forEach(i=>{
    document.getElementById("passo"+i).classList.toggle("hidden", i!==n);
    document.getElementById("etapa"+i).classList.toggle("ativa", i===n);
  });
  if(n===3) atualizarResumo();
  if(n===2) setTimeout(()=>{ if(mapa) mapa.invalidateSize(); },200);
}

function atualizarResumo(){
  let idxP = document.getElementById("c_pass").value;
  let total = calcularTotal();
  let mot = motoristas[motoristaSelecionado];
  document.getElementById("resumoCorrida").innerHTML =
    "Passageiro: <b>"+(passageiros[idxP]?passageiros[idxP].nome:"")+"</b><br>" +
    "Motorista: <b>"+(mot?mot.nome:"")+"</b><br>" +
    "De: "+document.getElementById("c_origem").value+" → Para: "+document.getElementById("c_destino").value+"<br>" +
    "Distância: "+document.getElementById("c_km").value+" km<br>Base R$ 5,00 + R$ 2,50/km";
  document.getElementById("totalPagar").textContent = "R$ "+total.toFixed(2).replace(".",",");
  atualizarPagamento();
}

function atualizarPagamento(){
  let tipo=document.getElementById("c_pagamento").value;
  document.getElementById("areaDinheiro").classList.toggle("hidden", tipo!=="dinheiro");
  document.getElementById("areaPix").classList.toggle("hidden", tipo!=="pix");
  if(tipo==="dinheiro"){
    let entregue=parseFloat(document.getElementById("c_troco").value)||0;
    let troco=entregue-calcularTotal();
    document.getElementById("textoTroco").textContent = entregue>0 ? (troco>=0 ? "Troco: R$ "+troco.toFixed(2).replace(".",",") : "Falta: R$ "+Math.abs(troco).toFixed(2).replace(".",",")) : "";
  }
}

function iniciarMapa(){
  if(mapa) return;
  mapa = L.map("mapa").setView([-14.2, -51.9], 4);
  L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png").addTo(mapa);
  mapa.on("click", function(e){
    if(!marcadorOrigem){
      marcadorOrigem = L.marker(e.latlng).addTo(mapa).bindPopup("Origem").openPopup();
    } else if(!marcadorDestino){
      marcadorDestino = L.marker(e.latlng).addTo(mapa).bindPopup("Destino").openPopup();
      let d = mapa.distance(marcadorOrigem.getLatLng(), marcadorDestino.getLatLng())/1000;
      document.getElementById("c_km").value = Math.max(1, Math.round(d));
    } else {
      mapa.removeLayer(marcadorOrigem); mapa.removeLayer(marcadorDestino);
      marcadorOrigem=null; marcadorDestino=null;
    }
  });
}

function escolherMotorista(i){
  let m = MOTORISTAS_PRONTOS[i];
  if(motoristas.some(x=>x.nome===m.nome)){ alert("Você já escolheu "+m.nome); return; }
  motoristas.push(m);
  salvar();
  atualizarTudo();
  alert("Motorista "+m.nome+" escolhido!");
}

function selecionarParaCorrida(i){
  motoristaSelecionado = i;
  atualizarTudo();
}

// ===== PASSAGEIRO - AGORA FUNCIONA =====
document.getElementById("formPassageiro").addEventListener("submit", function(e){
  e.preventDefault();
  let nome = document.getElementById("p_nome").value.trim();
  let tel = document.getElementById("p_tel").value.trim();
  if(!nome || !tel){ alert("Preencha nome e telefone"); return; }

  passageiros.push({ nome: nome, telefone: tel });
  salvar();

  document.getElementById("p_nome").value = "";
  document.getElementById("p_tel").value = "";
  document.getElementById("p_nome").focus();

  atualizarTudo();
  alert("Passageiro " + nome + " cadastrado!");
});

document.getElementById("formCorrida").addEventListener("keydown", function(e){
  if(e.key==="Enter"){
    e.preventDefault();
    if(passoAtual===1) irPasso(2);
    else if(passoAtual===2) irPasso(3);
    else if(passoAtual===3) document.getElementById("formCorrida").requestSubmit();
  }
});
document.getElementById("c_troco").addEventListener("input", atualizarPagamento);

document.getElementById("formCorrida").addEventListener("submit", function(e){
  e.preventDefault();
  if(passoAtual!==3){ irPasso(3); return; }
  let tipo=document.getElementById("c_pagamento").value;
  let total=calcularTotal();
  if(tipo==="dinheiro"){
    let entregue=parseFloat(document.getElementById("c_troco").value)||0;
    if(entregue < total){ alert("Valor menor que o total! Total: R$ "+total.toFixed(2)); return; }
    alert("Pagamento em DINHEIRO confirmado! Troco: R$ "+(entregue-total).toFixed(2));
  } else if(tipo==="pix"){ alert("Pagamento PIX confirmado! R$ "+total.toFixed(2)); }
  else { alert("Pagamento no CARTÃO aprovado! R$ "+total.toFixed(2)); }

  let mot = motoristas[motoristaSelecionado];
  let idxP = document.getElementById("c_pass").value;
  corridas.push({
    origem:document.getElementById("c_origem").value,
    destino:document.getElementById("c_destino").value,
    km:parseFloat(document.getElementById("c_km").value),
    valor:total,
    passageiro: passageiros[idxP] ? passageiros[idxP].nome : "Sem nome",
    motorista: mot ? mot.nome : "Sem motorista",
    pagamento:tipo
  });
  salvar();
  this.reset(); irPasso(1); atualizarTudo(); mostrar("historico");
});

function atualizarTudo(){
  let prontos = document.getElementById("motoristas_prontos");
  prontos.innerHTML = "";
  MOTORISTAS_PRONTOS.forEach((m,i)=>{
    let ja = motoristas.some(x=>x.nome===m.nome);
    prontos.innerHTML += '<div class="card-mot"><div class="card-mot-info"><img class="foto-grande" src="'+m.foto+'"><div><b>'+m.nome+'</b><br>'+m.carro+' - '+m.placa+'</div></div><button type="button" class="btn-escolher" onclick="escolherMotorista('+i+')">'+(ja?"Escolhido ✓":"Escolher")+'</button></div>';
  });

  let listaMot=document.getElementById("lista_mot");
  listaMot.innerHTML="";
  motoristas.forEach(m=>{
    listaMot.innerHTML += '<div class="card-mot"><div class="card-mot-info"><img class="foto-motorista" src="'+m.foto+'"><div><b>'+m.nome+'</b><br>'+m.carro+' - '+m.placa+'</div></div></div>';
  });
  if(motoristas.length===0) listaMot.innerHTML="Nenhum motorista escolhido ainda";

  let escolha = document.getElementById("escolha_motorista_corrida");
  escolha.innerHTML = "";
  motoristas.forEach((m,i)=>{
    escolha.innerHTML += '<div class="card-mot '+(i===motoristaSelecionado?"selecionado":"")+'" onclick="selecionarParaCorrida('+i+')"><div class="card-mot-info"><img class="foto-motorista" src="'+m.foto+'"><div><b>'+m.nome+'</b><br>'+m.carro+'</div></div><span>'+(i===motoristaSelecionado?"✓":"")+'</span></div>';
  });
  if(motoristas.length===0) escolha.innerHTML = "<p class='info'>Vá na aba Motorista e escolha um primeiro</p>";

  // PASSAGEIRO - lista + select sempre atualizados juntos
  let listaPass = document.getElementById("lista_pass");
  if(passageiros.length===0) listaPass.innerHTML="Nenhum passageiro ainda";
  else listaPass.innerHTML = passageiros.map(p=>'<div class="card-pass">• <b>'+p.nome+'</b> - '+p.telefone+'</div>').join("");

  let selectPass = document.getElementById("c_pass");
  if(passageiros.length===0) selectPass.innerHTML = '<option value="">Cadastre um passageiro primeiro</option>';
  else selectPass.innerHTML = passageiros.map((p,i)=>'<option value="'+i+'">'+p.nome+'</option>').join("");

  let listaHist=document.getElementById("lista_hist");
  let totalGeral=0;
  listaHist.innerHTML="";
  corridas.forEach(c=>{
    totalGeral+= Number(c.valor) || 0;
    listaHist.innerHTML += '<div class="item-corrida">'+c.origem+' → '+c.destino+'<br>'+c.passageiro+' com '+c.motorista+'<br>'+String(c.pagamento).toUpperCase()+' - <b>R$ '+Number(c.valor).toFixed(2).replace(".",",")+'</b></div>';
  });
  if(corridas.length===0) listaHist.innerHTML="Sem corridas ainda";
  document.getElementById("totalGeral").textContent="R$ "+totalGeral.toFixed(2).replace(".",",");
}

atualizarTudo();