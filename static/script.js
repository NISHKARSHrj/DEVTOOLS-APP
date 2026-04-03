// calculator logic
async function get_calculation(){

    let num1 = document.getElementById("num1").value;
    
    let num2 = document.getElementById("num2").value;
    
    let operation = document.getElementById("operation").value;

    let result = document.getElementById("result");
    console.log("Sending:", {num1, num2, operation});

    let res = await fetch("/calculate", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            num1: num1,
            num2: num2,
            operation: operation
        })
    })

    let data = await res.json()
    console.log(data.result)
    if(data.result !== undefined){
        result.innerText = "Result is: " + data.result;
    }
    else if(data.error()){
        result.innerText = "error: "+ data.error;
    }
    else{
        result.innerText = "Error occurred while calculating.";
    }
}

// password_gen logic
async function password_gen() {
    let length = document.getElementById("length").value

    let res = await fetch(`/password?length=${length}`)

    let data = await res.json()
    console.log(data.password)
    document.getElementById("generated_pass").value = data.password;
}
function copy(){
    let copy = document.getElementById("generated_pass").value
    
    let gen = document.getElementById("generated_pass")
    
            
            if(gen.value)
                navigator.clipboard.writeText(copy).then(function(){
                    document.getElementById("copy").innerText = "Copied!"
                    document.getElementById("copy").style.backgroundColor = "green";
                }).catch(function(){
                    document.getElementById("copy").innerText = "Failed to copy!"
                    document.getElementById("copy").style.backgroundColor = "red";

                })
            else{
                document.getElementById("copy").innerText = "Nothing to copy!"
                document.getElementById("copy").style.backgroundColor = "red";

            }
            
}


async function load_history() {
    let res = await fetch("/history")

    let data = await res.json()

    let list = document.getElementById("history")

    list.innerHTML = ""

    data.data.forEach(item => {
        let li = document.createElement("li")
        li.innerHTML = `
    <div>
        <strong>${item.num1} ${item.operation} ${item.num2}</strong>
        = ${item.result}
    </div>
    <small>${item.timestamps}</small>
`;
        list.appendChild(li)
    });
}

async function clear_history() {
    await fetch("/history", {
        method: "DELETE"
    })

    load_history()
}
// load_history()