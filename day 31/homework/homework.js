// 1) დაბეჭდე რიცხვები 1-დან 15-მდე.
console.log("1) რიცხვები 1-დან 15-მდე:");
for (let i = 1; i <= 15; i++) {
    console.log(i);
}

// 2) დაბეჭდე რიცხვები 20-დან 1-მდე.
console.log("2) რიცხვები 20-დან 1-მდე:");
for (let i = 20; i >= 1; i--) {
    console.log(i);
}

// 3) გამოთვალე 1-დან 50-მდე რიცხვების ჯამი.
let sum1 = 0;

for (let i = 1; i <= 50; i++) {
    sum1 += i;
}

console.log("3) ჯამი:", sum1);

// 4) დაბეჭდე მოცემული რიცხვის გამრავლების ტაბულა (1-დან 10-მდე).
let number = Number(prompt("შეიყვანე რიცხვი ტაბულისთვის"));

console.log("4) გამრავლების ტაბულა:");
for (let i = 1; i <= 10; i++) {
    console.log(number + " x " + i + " = " + (number * i));
}

// 5) გამოთვალე 1-დან N-მდე რიცხვების ჯამი.
let n1 = Number(prompt("შეიყვანე N ჯამისთვის"));

let sum2 = 0;

for (let i = 1; i <= n1; i++) {
    sum2 += i;
}

console.log("5) ჯამი:", sum2);

// 6) დაბეჭდე 1-დან 100-მდე ყველა რიცხვი, რომელიც 5-ზე იყოფა.
console.log("6) 5-ზე გაყოფადი რიცხვები:");
for (let i = 1; i <= 100; i++) {
    if (i % 5 === 0) {
        console.log(i);
    }
}

// 7) დაბეჭდე 1-დან 30-მდე ყველა რიცხვი, რომელიც 4-ზე იყოფა.
console.log("7) 4-ზე გაყოფადი რიცხვები:");
for (let i = 1; i <= 30; i++) {
    if (i % 4 === 0) {
        console.log(i);
    }
}

// 8) გამოთვალე 1-დან 10-მდე რიცხვების ნამრავლი.
let product = 1;

for (let i = 1; i <= 10; i++) {
    product *= i;
}

console.log("8) ნამრავლი:", product);

// 9) დაბეჭდე 1-დან N-მდე ყველა რიცხვი.
let n2 = Number(prompt("შეიყვანე N"));

console.log("9) რიცხვები 1-დან N-მდე:");
for (let i = 1; i <= n2; i++) {
    console.log(i);
}

// 10) დაითვალე, რამდენი რიცხვია 1-დან N-მდე.
let n3 = Number(prompt("შეიყვანე N"));

let count = 0;

for (let i = 1; i <= n3; i++) {
    count++;
}

console.log("10) რიცხვების რაოდენობა:", count);