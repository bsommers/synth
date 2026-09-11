async function computeSum(a, b) {
    return a + b;
}

async function evaluateAll(numbers) {
    let sum = 0;
    for (const n of numbers) {
        const parsed = Number(n);
        if (!isNaN(parsed)) {
            sum = await computeSum(sum, parsed);
        }
    }
    return sum;
}

module.exports = { computeSum, evaluateAll };
