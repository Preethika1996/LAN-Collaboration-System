let socket = io();

let chatbox = document.getElementById("chatbox")

socket.on("message", function(msg){

let p = document.createElement("p")

p.innerText = msg

chatbox.appendChild(p)

chatbox.scrollTop = chatbox.scrollHeight

})


function sendMessage(){

let input = document.getElementById("msg")

socket.send(input.value)

input.value=""

}


let dropzone = document.getElementById("dropzone")

dropzone.addEventListener("dragover", function(e){
e.preventDefault()
})

dropzone.addEventListener("drop", function(e){

e.preventDefault()

let file = e.dataTransfer.files[0]

let formData = new FormData()

formData.append("file", file)

fetch("/upload", {
method:"POST",
body:formData
}).then(()=>{
location.reload()
})

})

function uploadFile(){
let fileInput = document.getElementById("fileInput")
let file = fileInput.files[0]
if(file){
let formData = new FormData()
formData.append("file", file)
fetch("/upload", {
method:"POST",
body:formData
}).then(()=>{
location.reload()
})
}
}

function downloadFile(filename){
window.location.href = "/download/" + filename
}