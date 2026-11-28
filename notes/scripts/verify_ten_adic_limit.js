// Direct decimal checks for the shift-7 lift and the canonical 10-adic map.
"use strict";

function requireTrue(condition, message) {
  if (!condition) throw new Error(message);
}

function decimalStep(word, c) {
  const digits = Array.from(word).sort();
  const low = BigInt(digits.join(""));
  const high = BigInt(digits.reverse().join(""));
  const modulus = 10n ** BigInt(word.length);
  const shift = BigInt(c) * ((modulus - 1n) / 9n);
  return ((high - low + shift) % modulus).toString().padStart(word.length, "0");
}

function valuation(number, prime) {
  requireTrue(number !== 0n, "valuation of zero");
  let order = 0;
  while (number % prime === 0n) {
    number /= prime;
    order++;
  }
  return order;
}

const phaseA = [0, 1, 3, 2, 2, 1, 1, 1, 2, 1];
const phaseB = [2, 0, 3, 0, 1, 2, 2, 1, 1, 2];
const addTen = [1, 0, 0, 0, 2, 0, 0, 2, 0, 0];
const addSix = [0, 1, 0, 0, 0, 1, 0, 1, 0, 0];
const odd = [0, 0, 0, 0, 1, 0, 0, 1, 0, 0];

function phase(base, u, v, e) {
  const gaps = base.map((k, d) => String(d).repeat(k + u*addTen[d] + v*addSix[d] + e*odd[d]))
    .reverse().join("");
  return decimalStep(gaps + "0".repeat(gaps.length + e), 7);
}

function checkLifts() {
  let count = 0;
  for (let u = 0; u <= 14; u++) {
    for (let v = 0; v <= 16; v++) {
      for (const e of [0, 1]) {
        const a = phase(phaseA, u, v, e);
        const b = phase(phaseB, u, v, e);
        const k = 4 + 2*u + v + e;
        requireTrue(decimalStep(a, 7) === b && decimalStep(b, 7) === a, "lost two-cycle");
        for (const [base, word, offset] of [[phaseA, a, 112n], [phaseB, b, 122n]]) {
          const value = BigInt(word);
          const differences = [value + offset, BigInt(phase(base, u+1, v, e)) - value,
                               BigInt(phase(base, u, v+1, e)) - value];
          for (const difference of differences) {
            requireTrue(valuation(difference, 2n) === k && valuation(difference, 5n) === k,
                        "wrong prime-power precision of lift");
          }
        }
        count++;
      }
    }
  }
  return count;
}

function digitSum(digits) {
  return digits.reduce((sum, d) => sum + d, 0);
}

// The exception list is in decreasing gap order, starting at the units column.
function defectValue(digits) {
  let value = 0n;
  for (let i = digits.length - 1; i >= 0; i--) value = 10n*value + BigInt(digits[i]);
  return value;
}

function pairedDefects(below, above, lowDefault, highDefault) {
  below.sort((a, b) => a-b);
  above.sort((a, b) => b-a);
  const diffs = [];
  for (let i = 0; i < Math.max(below.length, above.length); i++) {
    diffs.push((above[i] ?? highDefault) - (below[i] ?? lowDefault));
  }
  return diffs;
}

function nextDefects(digits, c) {
  let carry = 0;
  const below = [], above = [];
  for (const d of [...digits, 0]) {
    const raw = c - d + carry;
    carry = Math.floor(raw / 10);
    const written = raw - 10*carry;
    if (written < c) below.push(written);
    if (written > c) above.push(written);
  }
  requireTrue(carry === 0, "last borrow failed to clear");
  return pairedDefects(below, above, c, c);
}

function* gapLists(length, maxDigit = 9, prefix = []) {
  if (length === 0) {
    yield prefix;
    return;
  }
  for (let d = 1; d <= maxDigit; d++) yield* gapLists(length-1, d, [...prefix, d]);
}

function checkDefects() {
  let count = 0;
  const modulus = 10n ** 32n;
  for (let length = 0; length <= 7; length++) {
    for (const digits of gapLists(length)) {
      for (let c = 1; c <= 9; c++) {
        const next = nextDefects(digits, c);
        if (length === 0 || digits[0] <= c) {
          requireTrue(next.join("") === digits.join(""), "borrow-free point moved");
        } else {
          let loss = 2*digits[0] - 11;
          for (let i = 1; i < length && digits[i] >= c; i++) loss += 2*digits[i] - 9;
          requireTrue(digitSum(digits)-digitSum(next) === loss, "weight identity failed");
          if (c >= 5) requireTrue(loss >= 2*c-9, "weight failed to decrease");
        }
        if (length <= 4) {
          // Independent check using one ordinary 32-digit sort and subtraction.
          const baseline = BigInt(c)*((modulus-1n)/9n);
          const word = (baseline-defectValue(digits)).toString().padStart(32, "0");
          const out = BigInt(decimalStep(word, c));
          requireTrue((9n*out + BigInt(c) + 9n*defectValue(next)) % (10n**12n) === 0n,
                      "canonical rational image disagrees with literal decimal columns");
        }
        count++;
      }
    }
  }
  for (let c = 1; c <= 4; c++) {
    requireTrue(nextDefects([5], c).join("") === "6" && nextDefects([6], c).join("") === "5",
                "lost small-shift cycle");
  }
  return count;
}

function checkCanonicalImages() {
  // In the ordinary map, -a goes to minus the ascending arrangement of a-1.
  const wide = 10n ** 28n;
  for (let a = 1; a <= 2026; a++) {
    const successor = BigInt(String(a-1).split("").sort().join(""));
    const value = BigInt(decimalStep((wide-BigInt(a)).toString(), 0));
    requireTrue(successor < BigInt(a) && (value+successor) % (10n**16n) === 0n,
                "ordinary negative input failed strict descent");
  }

  for (const [x, numerator] of [[112n, -1006n], [122n, -1015n]]) {
    for (let n = 6; n <= 45; n++) {
      const modulus = 10n ** BigInt(n);
      const input = (modulus-x).toString();
      const fixed = 7n*((modulus-1n)/9n) + (numerator+7n)/9n;
      for (const word of [input, fixed.toString().padStart(n, "0")]) {
        const out = BigInt(decimalStep(word, 7));
        requireTrue((9n*out-numerator) % (modulus/1000n) === 0n, "wrong canonical image");
      }
    }
  }

  // Check the order-statistic formula on independent eventually periodic inputs.
  for (const [period, suffix] of [["09", "321"], ["38", "900012"], ["7", "789760"],
                                  ["0", "112"], ["9", "878"], ["041", "88877"]]) {
    const repeated = Array.from(period, Number);
    const lo = Math.min(...repeated), hi = Math.max(...repeated);
    const digits = Array.from(suffix, Number);
    const gaps = pairedDefects(digits.filter(d => d < lo), digits.filter(d => d > hi), lo, hi);
    const relative = gaps.map(g => g-(hi-lo));
    for (const c of [0, 1, 4, 7, 9]) {
      const predicted = BigInt(hi-lo-c) - 9n*defectValue(relative);
      for (const width of [75, 80]) {
        const word = period.repeat(width).slice(-(width-suffix.length)) + suffix;
        const out = BigInt(decimalStep(word, c));
        requireTrue((9n*out-predicted) % (10n**16n) === 0n, "wrong order-statistic limit");
      }
    }
  }
}

const lifts = checkLifts();
const defects = checkDefects();
checkCanonicalImages();
console.log("PASS. " + lifts + " parameter triples have the predicted two-cycle and exact 2- and 5-adic valuations.");
console.log("PASS. " + defects + " gap-list/shift cases obey the carry-weight formula or are fixed.");
console.log("PASS. Canonical truncations send -112 and -122 to two distinct fixed points; shifts 1 through 4 have a two-cycle.");
