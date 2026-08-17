// ```1) ახსენით რა არის Array.
// // Array (მასივი) არის მონაცემთა სტრუქტურა, რომელიც გამოიყენება რამდენიმე მნიშვნელობის ერთ ცვლადში შესანახად.
// 2) სათითაოდ ახსენით რას შვება lenght,push,shift,unshift,pop.
// length – აბრუნებს მასივში რამდენი ელემენტია.
// let arr = [1, 2, 3];
// console.log(arr.length); // 3
// push() – ამატებს ელემენტს მასივის ბოლოში.
// let arr = [1, 2];
// arr.push(3);
// console.log(arr); // [1, 2, 3]
// shift() – შლის მასივის პირველ ელემენტს.
// let arr = [1, 2, 3];
// arr.shift();
// console.log(arr); // [2, 3]
// unshift() – ამატებს ელემენტს მასივის დასაწყისში.
// let arr = [2, 3];
// arr.unshift(1);
// console.log(arr); // [1, 2, 3]
// pop() – შლის მასივის ბოლო ელემენტს.
// let arr = [1, 2, 3];
// arr.pop();
// console.log(arr); // [1, 2]
// 3) შექმენით ცვლადი Age სადაც გექნებათ prompt და ასევე შექმენით ცარიელი მასივილი AgeList და თუ Age >= 18 მაშინ მასივში დაამატეთ true სხვა შემთხვევაში false.
let Age = Number(prompt("შეიყვანე ასაკი:"));
let AgeList = [];

if (Age >= 18) {
    AgeList.push(true);
} else {
    AgeList.push(false);
}

console.log(AgeList);
// 4) შექმენით ცვლადი num რომელიც ქინება გაკეთებული prompt ასევე შექმენი 2 ცარიელი მასივი positive და negative თუ num > 0 მაშინ დაამატებ positive და გამოიტან მას კონსოლში სხვა შემთხვევაში დაამატებ negative.
let num = Number(prompt("შეიყვანე რიცხვი:"));

let positive = [];
let negative = [];

if (num > 0) {
    positive.push(num);
    console.log(positive);
} else {
    negative.push(num);
    console.log(negative);
}
// 5) შექმენით ცვლადი num რომელიც ქინება გაკეთებული prompt ასევე შექმენი 2 ცარიელი მასივი Even და Odd თუ num ლუწია მაშინ დაამატებ Even და გამოიტან მას კონსოლში სხვა შემთხვევაში დაამატებ Odd-ში.
let num = Number(prompt("შეიყვანე რიცხვი:"));

let Even = [];
let Odd = [];

if (num % 2 === 0) {
    Even.push(num);
    console.log(Even);
} else {
    Odd.push(num);
    console.log(Odd);
}
// 6) შექმენი რაიმე მასივი და ჩასვი მასში მინიმუმ 5 ელემენტი და წაშალე პირველი.
let colors = ["Red", "Blue", "Green", "Yellow", "Black"];

colors.shift();

console.log(colors);
// 7) ექმენი რაიმე მასივი და ჩასვი მასში მინიმუმ 5 ელემენტი და წაშალე ბოლო.
let animals = ["Dog", "Cat", "Lion", "Tiger", "Elephant"];

animals.pop();

console.log(animals);
// 8) გაქვს მოცემული მასივი let Fruit = ["Apple","Banana","Orange"]; დასაწყისში დაამატეთ კიდევ 1 ხილი.
let Fruit = ["Apple", "Banana", "Orange"];

Fruit.unshift("Mango");

console.log(Fruit);
// 9) შექმენით მარტივი კალკულატორი.
let num1 = Number(prompt("შეიყვანე პირველი რიცხვი:"));
let operator = prompt("შეიყვანე ოპერატორი (+, -, *, /)");
let num2 = Number(prompt("შეიყვანე მეორე რიცხვი:"));

if (operator === "+") {
    console.log(num1 + num2);
} else if (operator === "-") {
    console.log(num1 - num2);
} else if (operator === "*") {
    console.log(num1 * num2);
} else if (operator === "/") {
    console.log(num1 / num2);
} else {
    console.log("არასწორი ოპერატორი");
}
//  ```


