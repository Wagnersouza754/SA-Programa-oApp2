// Suas classes originais
class Motorista{
    constructor(n,p,t,f,car,nota){
        this.nome=n; this.placa=p; this.tipo_carro=t; this.foto=f; this.carro=car; this.nota=nota;
        this.disponivel=true; this.tempoRestante=0; this.id=Date.now()+Math.random();
    }
}
class Passageiro{ constructor(n,c){ this.nome=n; this.cpf=c; this.id=Date.now()+Math.random(); } }
class Corrida{
    constructor(pas,mot,ori,des,dist){
        this.passageiro=pas; this.motorista=mot; this.origem=ori; this.destino=des; this.distancia=dist;
        this.valor=0; this.status="em andamento"; this.calcularPreco();
    }
    calcularPreco(){
        let km=1.5;
        if(this.motorista.tipo_carro=='COMFORT') km=2.5;
        if(this.motorista.tipo_carro=='BLACK') km=4.0;
        this.valor = 5 + (this.distancia * km);
    }
}

// CARREGA O QUE JÁ TAVA SALVO - ISSO FAZ NÃO SUMIR
var listaMotoristas = JSON.parse(localStorage.getItem('motoristas_salvos') || '[]');
var listaPassageiros = JSON.parse(localStorage.getItem('passageiros_salvos') || '[]');
var listaCorridas = JSON.parse(localStorage.getItem('corridas_salvas') || '[]');

function salvar(){
    localStorage.setItem('motoristas_salvos', JSON.stringify(listaMotoristas));
    localStorage.setItem('passageiros_salvos', JSON.stringify(listaPassageiros));
    localStorage.setItem('corridas_salvas', JSON.stringify(listaCorridas));
}

function aba(id){
    document.querySelectorAll('.aba').forEach(function(a){ a.classList.add('hidden'); });
    document.getElementById(id).classList.remove('hidden');
    document.querySelectorAll('.tabs button').forEach(function(b){ b.classList.remove('ativo'); });
    var mapaBtn = {motoristas:'t1', passageiro:'t2', corrida:'t3', mapa:'t4', historico:'t5'};
    document.getElementById(mapaBtn[id]).classList.add('ativo');
    if(id==='mapa' && window.meuMapa){ setTimeout(function(){ window.meuMapa.invalidateSize(); },200); }
}

function render(){
    var lista = document.getElementById('lista-motoristas');
    if(listaMotoristas.length===0){ lista.innerHTML='Nenhum motorista'; }
    else{
        var html='';
        for(var i=0;i<listaMotoristas.length;i++){
            var m=listaMotoristas[i];
            html+='<div class="motorista '+(m.disponivel?'':'ocupado')+'"><b>'+m.nome+'</b><br>'+m.carro+'<br>'+m.placa+' - '+m.tipo_carro+'<br>'+(m.disponivel?'🟢 Livre':'🔴 Ocupado')+'</div>';
        }
        lista.innerHTML=html;
    }
    var sel=document.getElementById('select_motorista');
    if(sel){
        var livres=listaMotoristas.filter(function(m){return m.disponivel;});
        var h='';
        for(var j=0;j<livres.length;j++){ h+='<option value="'+livres[j].id+'">'+livres[j].nome+' - '+livres[j].tipo_carro+'</option>'; }
        sel.innerHTML=h || '<option>Nenhum livre</option>';
    }
    var hist=document.getElementById('lista-historico');
    if(hist){
        var hh='';
        for(var k=0;k<listaCorridas.length;k++){ var c=listaCorridas[k]; hh+=c.origem+' → '+c.destino+' - R$'+c.valor.toFixed(2)+'<br>'; }
        hist.innerHTML=hh || 'Sem corridas';
    }
    salvar();
}

function cadastrarMotoristaNaInterface(){
    var n=document.getElementById('m_nome').value;
    var p=document.getElementById('m_placa').value;
    var t=document.getElementById('m_tipo').value;
    var car=document.getElementById('m_carro').value;
    if(!n){ alert('Digite nome'); return; }
    var mot=new Motorista(n,p,t,'foto.png',car,5.0);
    listaMotoristas.push(mot);
    render();
    document.getElementById('m_nome').value='';
    document.getElementById('m_placa').value='';
    document.getElementById('m_carro').value='';
}

function cadastrarPassageiro(){
    var n=document.getElementById('p_nome').value;
    var c=document.getElementById('p_cpf').value;
    var pas=new Passageiro(n,c);
    listaPassageiros.push(pas);
    render();
    alert('Passageiro salvo! Não some mais');
}

function solicitarCorrida(){
    var sel=document.getElementById('select_motorista');
    var ori=document.getElementById('origem').value;
    var des=document.getElementById('destino').value;
    var dist=parseFloat(document.getElementById('distancia').value)||5;
    var mot=null;
    for(var i=0;i<listaMotoristas.length;i++){ if(String(listaMotoristas[i].id)===String(sel.value)){ mot=listaMotoristas[i]; break; } }
    if(!mot){ alert('Sem motorista'); return; }
    var cor=new Corrida(null,mot,ori,des,dist);
    listaCorridas.push(cor);
    mot.disponivel=false; mot.tempoRestante=15;
    render();
    aba('historico');
}

// Mapa
window.meuMapa = L.map('map').setView([-23.5,-46.6],4);
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png').addTo(window.meuMapa);

// Mostra o que já tava salvo quando abre
render();