// 1) 0-დან 10-ის ჩათვლით დაბეჭდეთ while-ით

let i = 0;

while (i <= 10) {
    console.log(i);
    i++;
}


// 2) 20-დან 1-მდე დაბეჭდეთ while-ით

let num = 20;

while (num >= 1) {
    console.log(num);
    num--;
}


// 3) დაბეჭდეთ მხოლოდ ლუწი რიცხვები 2-დან 40-მდე while-ით

let even = 2;

while (even <= 40) {
    console.log(even);
    even += 2;
}


// 4) დაბეჭდეთ 5-ის ჯერადები 5-დან 60-მდე

let multiple = 5;

while (multiple <= 60) {
    console.log(multiple);
    multiple += 5;
}


// 5) შექმენით რიცხვების მასივი,
// while-ის გამოყენებით გაიარეთ მასივის ყველა ელემენტი
// და დაბეჭდეთ თითოეული რიცხვი

let numbers = [10, 20, 30, 40, 50];

let index = 0;

while (index < numbers.length) {
    console.log(numbers[index]);
    index++;
}