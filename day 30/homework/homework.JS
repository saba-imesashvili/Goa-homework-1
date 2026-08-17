
function checkTemperature(temperature) {
    if (temperature > 20) {
        console.log("თბილი ამინდია");
    } else {
        console.log("ცივი ამინდია");
    }
}


checkTemperature(25); 
checkTemperature(15); 

// 2) checkPassword ფუნქცია
function checkPassword(password) {
    if (password === "12345") {
        console.log("პაროლი სწორია");
    } else {
        console.log("პაროლი არასწორია");
    }
}


checkPassword("12345"); 
checkPassword("11111"); 