// 1)
let cars = ["Bmw", "Mercedes", "alfa roemo", "subaru"];

console.log(cars[0]); // 
console.log(cars[cars.length - 3]); 


// 2)
let nums = [10, 20, 30, 40, 50];

console.log(nums.length); 


// 3)
let UserNames = [];

let user = prompt("enter your name:");
UserNames.push(user);

console.log(UserNames);


// 4)
let num1 = prompt("enter your num1:");
let num2 = prompt("enter your num2:");
let num3 = prompt("enter your num3:");

let Numbers = [];

Numbers.push(num1);
Numbers.push(num2);
Numbers.push(num3);

console.log(Numbers);


// 5)
let Country = ["Georgia", "Spain", "Portugal", "Argentina"];

Country.shift(); 

console.log(Country);


// 6)
const Brand = ["Bmw", "Mercedes", "Audi"];

Brand.unshift("Toyota");

console.log(Brand);