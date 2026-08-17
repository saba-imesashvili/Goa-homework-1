
function add(a, b, c) {
    return a + b + c;
}


function subtract(a, b, c) {
    return a - b - c;
}


function multiply(a, b, c) {
    return a * b * c;
}


function divide(a, b, c) {
    return a / b / c;
}


console.log(add(10, 5, 2));        
console.log(subtract(10, 5, 2));   
console.log(multiply(10, 5, 2));   
console.log(divide(10, 5, 2));     


// 2) შექმენით ფუნქცია სახელად checkNumber, რომელიც მიიღებს 1 რიცხვს არგუმენტად, მისი დავალება იქნება, რომ შეამოწმოს ეს რიცხვი, იმ შემთხვევაში თუ რიცხვი დადებითია ფუნქციამ უნდა დააბრუნოს "რიცხვი დადებითია" ყველა სხვა შემთხვევაში "რიცხვი უარყოფითია"
function checkNumber(num) {
    if (num > 0) {
        return "რიცხვი დადებითია";
    } else {
        return "რიცხვი უარყოფითია";
    }
}


console.log(checkNumber(10));   
console.log(checkNumber(-5));   
console.log(checkNumber(0)); 


// 3) შექმენით ფუნქცია სახელად checkAge, რომელიც მიიღებს არგუმენტად მომხმარებლის ასაკს, ფუნქციამ უნდა დააბრუნოს:
// "ბავშვი" - 0 - იდან 12 წლამდე.
// "მოზარდი" - 13 - იდან 17 წლამდე.
// "ზრდასრული" - 18 - იდან 64 წლამდე.
// "მოხუცი" - 65 - იდან 100 - მდე.

function checkAge(age) {
    if (age >= 0 && age <= 12) {
        return "ბავშვი";
    } else if (age >= 13 && age <= 17) {
        return "მოზარდი";
    } else if (age >= 18 && age <= 64) {
        return "ზრდასრული";
    } else if (age >= 65 && age <= 100) {
        return "მოხუცი";
    } else {
        return "არასწორი ასაკი";
    }
}


console.log(checkAge(10)); 
console.log(checkAge(15)); 
console.log(checkAge(30)); 
console.log(checkAge(70));  
console.log(checkAge(120)); 