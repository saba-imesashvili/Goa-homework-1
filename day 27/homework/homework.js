// 1) შექმენით 3 ცვლადი Name,LastName,Age რომლებსაც შეინახავთ let-ში და გამოიტანეთ იგი კონსოლში.
let name = "saba"
let lastname = "imesashvili"
let age = 15

console.log(name)
console.log(lastname)
console.log(age)
// 2) შექმენით 3 ცვლადი car,brand,food რომელსაც შეინახავთ const.
const car = "Bmw"
const brand = "m4"
const food = "khinkali"

console.log(car)
console.log(brand)
console.log(food)
// 3) შექმენით 2 ცვლადი num1 და num2, კონსოლში გამოიტანეთ მათი ჯამი.
let num = 10
let num1 = 5

console.log(num + num1)
// 4) შექმენით 2 ცვლადი num1 და num2, კონსოლში გამოიტანეთ მათი ნამრავლი.
let num1 = 5
let num2 = 5
console.log(num1 * num2)

// 5) შექმენი 5 ცვლადი carBrand სადაც შეინახავთ მანქნების მოდელებს და მერე გამოიტანთ კონსოლში ოღობდ გვერდზე ფასი მიუწერეთ.
let carBrand1 = "BMW M4 - $85,000";
let carBrand2 = "Mercedes C63 - $90,000";
let carBrand3 = "Audi RS7 - $120,000";
let carBrand4 = "Toyota Supra - $55,000";
let carBrand5 = "Porsche 911 - $130,000";

console.log(carBrand1);
console.log(carBrand2);
console.log(carBrand3);
console.log(carBrand4);
console.log(carBrand5);

// 6) ახსენით რა არის Scope და რამდენი სახის გვაქვს?
// Scope არის არეალი, სადაც ცვლადი ხელმისაწვდომია და მისი გამოყენება შეიძლება.
// * Global Scope – ცვლადი ხელმისაწვდომია პროგრამის ყველა ნაწილში.
// * Function Scope – ცვლადი ხელმისაწვდომია მხოლოდ იმ ფუნქციის შიგნით, სადაც შეიქმნა.
// * Block Scope – ცვლადი ხელმისაწვდომია მხოლოდ იმ ბლოკში ({}), სადაც გამოცხადდა. (let და const მუშაობენ Block Scope-ში.)

// 7) რით განსხვავდება Var?
//  var განსხვავდება let-ისა და const-ისგან:

// * var არის Function Scope, ხოლო let და const არიან Block Scope.
// * var-ის ხელახლა გამოცხადება (redeclare) შეიძლება, let-ისა და const-ის კი არა.
// * var-ს აქვს hoisting, ამიტომ მისი გამოყენება გამოცხადებამდე შესაძლებელია (მაგრამ მნიშვნელობა იქნება undefined).
// * თანამედროვე JavaScript-ში რეკომენდებულია let და const-ის გამოყენება, რადგან უფრო უსაფრთხო და მოსახერხებელია.
