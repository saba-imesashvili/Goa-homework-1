
// 1) parseInt() და prompt()


// prompt()
// prompt() გამოიყენება მომხმარებლისგან ინფორმაციის შესაყვანად.
// ის ყოველთვის აბრუნებს String (ტექსტურ) მნიშვნელობას.
//
// მაგალითი:
let name = prompt("შეიყვანეთ თქვენი სახელი:");
console.log(name);

// parseInt()
// parseInt() გამოიყენება ტექსტური მნიშვნელობის (String)
// მთელ რიცხვად (Integer) გადასაყვანად.
//
// prompt()-ით შეყვანილი რიცხვიც ტექსტია,
// ამიტომ parseInt() მას გადააქცევს რიცხვად.
//
// მაგალითი:
let age = parseInt(prompt("შეიყვანეთ თქვენი ასაკი:"));
console.log(age);



// 2) ლოგიკური ოპერატორები (&&, ||, !)


// ---------------------------
// && (AND - და)
// ---------------------------
// აბრუნებს true-ს მხოლოდ მაშინ,
// როდესაც ორივე პირობა true-ა.

// მაგალითი 1
console.log(10 > 5 && 8 > 4); // true

// მაგალითი 2
console.log(10 > 5 && 8 < 4); // false

// მაგალითი 3
console.log(7 == 7 && 5 == 5); // true

// მაგალითი 4
console.log(15 < 10 && 20 > 15); // false


// ---------------------------
// || (OR - ან)
// ---------------------------
// აბრუნებს true-ს, თუ ერთი მაინც true-ა.

// მაგალითი 1
console.log(10 > 5 || 8 < 4); // true

// მაგალითი 2
console.log(10 < 5 || 8 < 4); // false

// მაგალითი 3
console.log(20 == 20 || 15 == 10); // true

// მაგალითი 4
console.log(5 > 10 || 100 > 50); // true


// ---------------------------
// ! (NOT - არა)
// ---------------------------
// ცვლის მნიშვნელობას.
// true -> false
// false -> true

// მაგალითი 1
console.log(!(10 > 5)); // false

// მაგალითი 2
console.log(!(10 < 5)); // true

// მაგალითი 3
let isStudent = true;
console.log(!isStudent); // false

// მაგალითი 4
let isLoggedIn = false;
console.log(!isLoggedIn); // true


// =======================================================
// 3) Ternary ოპერატორი
// =======================================================

// Ternary ოპერატორი არის if...else-ის მოკლე ფორმა.
//
// სინტაქსი:
//
// პირობა ? მნიშვნელობა1 : მნიშვნელობა2;
//
// თუ პირობა true-ა,
// შესრულდება პირველი ნაწილი.
//
// თუ false-ა,
// შესრულდება მეორე ნაწილი.
//
// მისი გამოყენება ამცირებს კოდის რაოდენობას
// და კოდი უფრო მოკლე და მარტივი ხდება.

// მაგალითი 1
let age2 = 20;
console.log(age2 >= 18 ? "Adult" : "Minor");

// მაგალითი 2
let number = 8;
console.log(number % 2 == 0 ? "Even" : "Odd");

// მაგალითი 3
let score = 90;
console.log(score >= 50 ? "Passed" : "Failed");

// მაგალითი 4
let temperature = 35;
console.log(temperature > 30 ? "Hot" : "Cold");

// მაგალითი 5
let loggedIn = true;
console.log(loggedIn ? "Welcome" : "Please Login");



// 4) ორი რიცხვის შედარება


let firstNum = parseInt(prompt("შეიყვანეთ პირველი რიცხვი:"));
let secondNum = parseInt(prompt("შეიყვანეთ მეორე რიცხვი:"));

if (firstNum > secondNum) {
    console.log("პირველი რიცხვი მეტია მეორეზე");
} else if (secondNum > firstNum) {
    console.log("მეორე რიცხვი მეტია პირველზე");
} else {
    console.log("რიცხვები ტოლია");
}



// 5) 5 რიცხვის ლუწ/კენტის შემოწმება (if...else)


let num1 = parseInt(prompt("შეიყვანეთ პირველი რიცხვი:"));
let num2 = parseInt(prompt("შეიყვანეთ მეორე რიცხვი:"));
let num3 = parseInt(prompt("შეიყვანეთ მესამე რიცხვი:"));
let num4 = parseInt(prompt("შეიყვანეთ მეოთხე რიცხვი:"));
let num5 = parseInt(prompt("შეიყვანეთ მეხუთე რიცხვი:"));

if (num1 % 2 == 0) {
    console.log(num1 + " - Even");
} else {
    console.log(num1 + " - Odd");
}

if (num2 % 2 == 0) {
    console.log(num2 + " - Even");
} else {
    console.log(num2 + " - Odd");
}

if (num3 % 2 == 0) {
    console.log(num3 + " - Even");
} else {
    console.log(num3 + " - Odd");
}

if (num4 % 2 == 0) {
    console.log(num4 + " - Even");
} else {
    console.log(num4 + " - Odd");
}

if (num5 % 2 == 0) {
    console.log(num5 + " - Even");
} else {
    console.log(num5 + " - Odd");
}



// 5) იგივე დავალება Ternary ოპერატორით


console.log(num1 + " - " + (num1 % 2 == 0 ? "Even" : "Odd"));
console.log(num2 + " - " + (num2 % 2 == 0 ? "Even" : "Odd"));
console.log(num3 + " - " + (num3 % 2 == 0 ? "Even" : "Odd"));
console.log(num4 + " - " + (num4 % 2 == 0 ? "Even" : "Odd"));
console.log(num5 + " - " + (num5 % 2 == 0 ? "Even" : "Odd"));