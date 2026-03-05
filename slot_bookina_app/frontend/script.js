const API = "http://127.0.0.1:5000"

function bookSlot(){

let name = document.getElementById("name").value
let email = document.getElementById("email").value
let slot = document.getElementById("slot").value

fetch(API + "/book",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({
name:name,
email:email,
slot_time:slot
})
})

.then(response=>response.json())
.then(data=>{
alert(data.message)
loadBookings()
})

}

function loadBookings(){
    fetch(API + "/bookings")
    .then(response=>response.json())
    .then(data=>{
        let list=document.getElementById("bookingList")
        list.innerHTML=""
        data.forEach(b=>{
            let li=document.createElement("li")
            li.innerHTML = "<b>" + b.name + "</b> booked slot at <b>" + b.slot_time + "</b>"
            list.appendChild(li)
        })
    })

}

loadBookings();