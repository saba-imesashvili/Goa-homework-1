
// 1) While
// while არის ციკლი, რომელიც იმეორებს კოდს,
// სანამ პირობა true არის.


// 2) Infinity loop
// Infinity loop არის უსასრულო ციკლი,
// რომელიც არასდროს ჩერდება.

// მაგალითი:
// while (true) {
//     console.log("Hello");
// }


// 3) რიცხვები 1-დან 10-მდე

let i = 1;

while (i <= 10) {
    console.log(i);
    i++;
}


// 4) ლუწი რიცხვები 1-დან 100-მდე

let num = 2;

while (num <= 100) {
    console.log(num);
    num += 2;
}


// 5) მომხმარებელს შემოაყვანინე რიცხვი
// და გამოიტანე Hello World იმდენჯერ,
// რამდენი რიცხვიც შემოიყვანა მომხმარებელმა.

let userNumber = Number(prompt("შემოიყვანე რიცხვი:"));

let count = 0;

while (count < userNumber) {
    console.log("Hello World");
    count++;
}


// 6) კენტი რიცხვები 1-დან 50-მდე

function oddNumbers() {
    let oddList = [];
    let number = 1;

    while (number <= 50) {
        if (number % 2 !== 0) {
            oddList.push(number);
        }

        number++;
    }

    console.log(oddList);
}

oddNumbers();


// 7) Status ფუნქცია

function checkStatus(Status) {
    if (Status === 1) {
        console.log("-------------------------------");
        console.log("0101011111111101111100000011001");
        console.log("-------------------------------");
        console.log("0101011111111101111100000011001");
    } else {
        console.log("none");
    }
}

let Status = Number(prompt("შემოიყვანე Status (1 ან 0):"));

checkStatus(Status);
