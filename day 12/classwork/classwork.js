function len_manual(data) {
    let count = 0;

    for (let i = 0; data[i] !== undefined; i++) {
        count++;
    }

    return count;
}

console.log(len_manual("Hello"));
console.log(len_manual([1, 2, 3, 4, 5]));