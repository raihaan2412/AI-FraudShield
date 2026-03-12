// scanning animation
function startScan() {

let button = document.querySelector("button")
button.innerText = "Scanning..."

}

// QR validation
document.addEventListener("DOMContentLoaded", function(){

let qrInput = document.querySelector("input[type='file']")

if(qrInput){

qrInput.addEventListener("change", function(){

let file = this.files[0]

if(!file.type.includes("image")){

alert("Only QR code images are allowed")
this.value = ""

}

})

}

})


// ----------------------------
// Risk bar + alert animation
// ----------------------------

document.addEventListener("DOMContentLoaded", function(){

let data = document.getElementById("dataHolder")

if(data){

let risk = parseInt(data.dataset.risk)

let bar = document.getElementById("riskBar")

if(bar){

// ensure bar is visible even when risk is 0
let displayRisk = risk

if(risk === 0){
displayRisk = 5
}

bar.style.width = displayRisk + "%"

// color logic
if(risk <= 30){
bar.style.backgroundColor = "green"
}

else if(risk <= 60){
bar.style.backgroundColor = "orange"
}

else{
bar.style.backgroundColor = "red"
}

}

}

})
particlesJS("particles-js", {
  particles: {
    number: { value: 90 },
    color: { value: "#00ffff" },
    shape: { type: "circle" },
    opacity: { value: 0.6 },
    size: { value: 3 },
    line_linked: {
      enable: true,
      distance: 150,
      color: "#00ffff",
      opacity: 0.4,
      width: 1
    },
    move: {
      enable: true,
      speed: 2
    }
  }
});
let ctx = document.getElementById("securityChart")

if(ctx){

new Chart(ctx, {
type: "radar",
data: {
labels: [
"Phishing Keywords",
"URL Structure",
"Domain Age",
"Brand Spoof",
"Short URL"
],
datasets: [{
label: "Threat Level",
data: [60,50,70,40,30],
borderColor:"#00ffff",
backgroundColor:"rgba(0,255,255,0.2)"
}]
},
options:{
scales:{
r:{
angleLines:{color:"gray"},
grid:{color:"gray"}
}
}
}
})

}