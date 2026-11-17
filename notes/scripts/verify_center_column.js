"use strict";

// Run with node notes/scripts/verify_center_column.js. No dependencies.
// All state words list paired differences largest first. Center -1 means even width.
function check(value, message) {
  if (!value) throw new Error(message);
}

function states(m) {
  const result = [];
  function append(word, ceiling) {
    if (word.length === m) {
      if (word[0] !== "0") result.push(word);
      return;
    }
    for (let d = 0; d <= ceiling; d++) append(word + d, d);
  }
  append("", 9);
  return result;
}

function decimalRule(m, shift, center) {
  const odd = center !== -1;
  const n = 2 * m + Number(odd);
  const modulus = 10n ** BigInt(n);
  const scale = 10n ** BigInt(n - m);
  let addend = BigInt(shift) * ((modulus - 1n) / 9n);
  if (odd) addend += BigInt(center - shift) * 10n ** BigInt(m);
  return word => {
    // The realizer consists of the descending differences followed by zeros.
    const descending = BigInt(word) * scale;
    const ascending = BigInt([...word].reverse().join(""));
    return String((descending - ascending + addend) % modulus).padStart(n, "0");
  };
}

function gaps(sorted) {
  const result = [];
  for (let i = 0; i < Math.floor(sorted.length / 2); i++) {
    result.push(sorted[sorted.length - 1 - i] - sorted[i]);
  }
  return result.join("");
}

function cycles(next) {
  const indegree = new Int32Array(next.length);
  for (const y of next) indegree[y]++;
  const queue = [];
  for (let x = 0; x < next.length; x++) if (indegree[x] === 0) queue.push(x);
  for (let i = 0; i < queue.length; i++) {
    const y = next[queue[i]];
    if (--indegree[y] === 0) queue.push(y);
  }
  const result = [];
  for (let x = 0; x < next.length; x++) {
    if (indegree[x] === 0) continue;
    const cycle = [];
    let y = x;
    do {
      cycle.push(y);
      indegree[y] = 0;
      y = next[y];
    } while (y !== x);
    result.push(cycle);
  }
  return result;
}

function maximumTime(target, other, forced, root) {
  const color = new Uint8Array(target.length);
  const height = new Int32Array(target.length);
  check(forced.has(root) && target[root] === root, "root must absorb both allowed choices");
  color[root] = 2;
  function visit(x) {
    if (color[x] === 2) return height[x];
    check(color[x] !== 1, "a competing cycle survives the forced choices");
    color[x] = 1;
    let h = visit(target[x]);
    if (!forced.has(x) && target[x] !== other[x]) h = Math.max(h, visit(other[x]));
    height[x] = h + 1;
    color[x] = 2;
    return height[x];
  }
  let max = 0;
  for (let x = 0; x < target.length; x++) max = Math.max(max, visit(x));
  return max;
}

function minimumRepairs(target, other, root, repairs, expectedPeriods, expectedTrap, breaksByMedian) {
  const oldCycles = cycles(other);
  const periods = oldCycles.map(cycle => cycle.length).sort((a, b) => a - b);
  check(String(periods) === String(expectedPeriods), "opposite-parity cycles");
  check(other[root] !== root && target[root] === root, "root edge must change");
  for (const cycle of oldCycles) {
    check(cycle.some(breaksByMedian), "a neighboring cycle lacks a median witness");
  }
  const periodic = oldCycles.flat();
  const trap = new Set(periodic);
  for (const x of periodic) {
    let y = target[x];
    while (!trap.has(y)) {
      trap.add(y);
      y = other[y];
    }
  }
  check(trap.size === expectedTrap && !trap.has(root), "transient change is necessary");
  for (const x of trap) check(trap.has(other[x]), "trap closure");
  for (const x of periodic) check(trap.has(target[x]), "changed periodic edge leaves trap");

  check(repairs.has(root) && repairs.size === oldCycles.length + 2, "lower bound");
  const patched = other.slice();
  for (const x of repairs) patched[x] = target[x];
  const after = cycles(patched);
  check(after.length === 1 && after[0].length === 1 && after[0][0] === root, "repair failed");
}

function checkAlternatives(spec, valid) {
  const centers = new Set();
  for (const [t, period, seeds] of spec.alternatives) {
    check(t >= -1 && t <= 9 && !centers.has(t) && t !== spec.targetCenter, "duplicate center");
    centers.add(t);
    const rule = decimalRule(spec.m, spec.shift, t);
    const starts = seeds.split(" ");
    check(period > 1 || new Set(starts).size >= 2, "need two distinct fixed states");
    for (const start of starts) {
      let x = start;
      for (let j = 0; j < period; j++) {
        check(valid.has(x) && (j === 0 || x !== start), "invalid cycle or premature return");
        x = gaps([...rule(x)].sort());
      }
      check(x === start, "negative witness failed");
    }
  }
  check(centers.size === 10, "incomplete center comparison");
  const fixed = [];
  for (let t = -1; t <= 9; t++) {
    const digits = decimalRule(spec.m, spec.shift, t)(spec.root);
    if (gaps([...digits].sort()) === spec.root) fixed.push(t);
  }
  check(String(fixed) === String(spec.fixedCenters), "local center choices");
}

function verifyCase(spec) {
  const {m, shift} = spec;
  const words = states(m);
  const index = new Map(words.map((word, i) => [word, i]));
  const root = index.get(spec.root);
  const even = new Int32Array(words.length), odd = new Int32Array(words.length);
  const evenRule = decimalRule(m, shift, -1), oddRule = decimalRule(m, shift, shift);
  let different = 0;
  for (const [i, word] of words.entries()) {
    const sorted = [...evenRule(word)].sort();
    const ev = gaps(sorted), od = gaps([...oddRule(word)].sort());
    check(index.has(ev) && index.has(od), "escape from non-repdigits");
    even[i] = index.get(ev);
    odd[i] = index.get(od);
    if (ev !== od) different++;
    if (Number(word[0]) <= shift || Number(word[m - 1]) < shift) {
      check(od === gaps([...sorted, String(shift)].sort()), "literal digit insertion");
      let difference = 0;
      for (let j = 0; j < m; j++) {
        const delta = od[j] - ev[j];
        check(delta >= 0, "interlacing");
        difference += delta;
      }
      const distance = Math.max(0, sorted[m - 1] - shift, shift - sorted[m]);
      check(difference === distance, "median displacement");
    }
    if (shift === 7) check(Number(ev[m - 1]) < 7 && Number(od[m - 1]) < 7, "middle borrow");
  }
  check(different === spec.disagreements, "parity disagreement count");
  const [target, other] = spec.targetCenter === -1 ? [even, odd] : [odd, even];
  function readSet(wordsText) {
    const labels = wordsText.trim().split(/\s+/);
    const ids = new Set(labels.map(word => index.get(word)));
    check(ids.size === labels.length && !ids.has(undefined), "invalid state list");
    for (const x of ids) check(target[x] !== other[x], "listed state has identical choices");
    return ids;
  }
  const forced = readSet(spec.forced), repairs = readSet(spec.repairs);
  check(maximumTime(target, other, forced, root) === spec.maxSteps, "worst switching time");
  function breaksByMedian(i) {
    const word = words[i];
    if (Number(word[0]) > shift && Number(word[m - 1]) >= shift) return false;
    const sorted = [...evenRule(word)].sort();
    return shift < sorted[m - 1] || shift > sorted[m];
  }
  minimumRepairs(target, other, root, repairs, spec.oldPeriods, spec.trapSize, breaksByMedian);
  checkAlternatives(spec, index);
  console.log([2 * m + Number(spec.targetCenter !== -1), shift, different, forced.size,
    spec.maxSteps, repairs.size, spec.trapSize].join(" "));
}

function checkSmallShift7() {
  // The digit-count inequality proves all other widths n >= 4 directly.
  for (const n of [4, 5, 7]) {
    const m = Math.floor(n / 2), rule = decimalRule(m, 7, n % 2 ? 7 : -1);
    let maximum = 0;
    for (const w of states(m)) {
      const y = gaps([...rule(w)].sort());
      maximum = Math.max(maximum, Number(y[m - 1]));
    }
    check(maximum === 5, "small shift-7 width");
  }
}

const cases = [
  {
    m: 3, shift: 4, targetCenter: 4, root: "953",
    oldPeriods: [4, 19], disagreements: 93, maxSteps: 32,
    fixedCenters: [4, 8], trapSize: 36,
    repairs: "953 542 764 964",
    forced: `
      553 643 651 742 751
      753 953 964`,
    alternatives: [
      [-1, 4, "542"],
      [0, 2, "852"],
      [1, 2, "543"],
      [2, 2, "553"],
      [3, 3, "753"],
      [5, 6, "551"],
      [6, 3, "541"],
      [7, 2, "652"],
      [8, 3, "763"],
      [9, 4, "852"]
    ]
  },
  {
    m: 6, shift: 7, targetCenter: 7, root: "986432",
    oldPeriods: [1, 2, 2], disagreements: 3312, maxSteps: 68,
    fixedCenters: [7], trapSize: 26,
    repairs: "986432 885420 866520 963321 976431",
    forced: `
      866311 874442 875521 876421 877521
      885420 885422 885432 885433 885522
      886332 963321 964432 975421 976322
      976431 976433 976532 977432 985421
      985422 985521 986432`,
    alternatives: [
      [-1, 2, "866520"],
      [0, 2, "977541"],
      [1, 2, "886321"],
      [2, 2, "876321"],
      [3, 2, "886432"],
      [4, 3, "876432"],
      [5, 2, "333222"],
      [6, 1, "633333 885420"],
      [8, 5, "876542"],
      [9, 7, "976421"]
    ]
  },
  {
    m: 11, shift: 7, targetCenter: -1, root: "98765543310",
    oldPeriods: [2, 2, 15], disagreements: 118867, maxSteps: 131,
    fixedCenters: [-1, 4], trapSize: 81,
    repairs: "98765543310 98765443222 98765553210 98666544321 98665553210",
    forced: `
      88655444440 88665444430 88755532210 88765533210 88765543320
      88765544211 96666643321 97665444421 97775443331 98654422100
      98655552111 98665433210 98665533200 98665543210 98665553110
      98666444320 98755422211 98765432100 98765432110 98765443221
      98765542110 98765543211 98765543221 98765543310 98765544210
      98765544321 98766533320 98775442110 98775543111 98776533210
      98875433220 98875443310 98876543110 99665444320 99665533210
      99666444220 99666444321 99755544210 99755544411 99765333220
      99765443320 99765543210 99765544110 99765544311 99766543311
      99775433320 99775433331 99775544211 99776544210 99865433211
      99865443310 99865443330 99865533210 99866542210 99866543211
      99876433210`,
    alternatives: [
      [0, 2, "97755543000"],
      [1, 2, "97777533310"],
      [2, 5, "88776553220"],
      [3, 5, "88765544411"],
      [4, 5, "98765442221"],
      [5, 2, "98765433221"],
      [6, 2, "88666553300"],
      [7, 2, "98765443222"],
      [8, 2, "98765543222"],
      [9, 2, "98776553300"]
    ]
  }
];

checkSmallShift7();
console.log("n c differing forced max_steps minimum_repairs trap_size");
for (const spec of cases) verifyCase(spec);
console.log("RESULT: PASS");
