---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacokinetics
up: 25
---

# Plasma Half Life of Drugs

### Definition
The plasma half-life (t1/2) is defined as the time it takes for the drug level in the blood or plasma to decrease from its peak to exactly one-half (50%) of its peak concentration. It is a critical pharmacokinetic parameter that determines the duration of a drug's action, the rate of drug accumulation, and the time required for complete drug elimination.

### Kinetics of Elimination
The behavior of a drug's plasma half-life depends largely on its order of kinetics:
*   **First-order kinetics:** The half-life is constant regardless of the dose. A constant *fraction* of the drug is eliminated per unit of time. The determination of t1/2 is straightforward when the drug follows a monoexponential pattern (e.g., a one-compartment model). 
*   **Zero-order kinetics (Saturation kinetics):** The half-life is *never* constant and actually increases as the dose increases. This occurs because a constant *amount* of the drug is eliminated per unit of time, making the elimination rate independent of the plasma drug concentration.

### Formula
The half-life of a drug can be calculated using its elimination rate constant (k):
**t1/2 = 0.693 / k**

> [!warning] Diagram Alert
> Line graph depicting the exponential decay of a drug's plasma concentration over time in first-order kinetics, marking 50%, 25%, 12.5%, and 6.25% concentration points corresponding to 1, 2, 3, and 4 half-lives

### Clinical Significance of Plasma Half-Life

#### 1. Attainment of Steady State (Cpss)
The half-life governs the rate at which a drug approaches a steady state during multiple dosing or a continuous intravenous infusion. A drug generally reaches its steady-state plasma concentration in about 4 to 5 half-lives.
*   **1 half-life:** 50% of steady-state value achieved.
*   **2 half-lives:** 75% of steady-state value achieved.
*   **3 half-lives:** 87.5% of steady-state value achieved.
*   **4 half-lives:** 93.75% of steady-state value achieved.

#### 2. Drug Elimination from the Body
When drug administration is stopped, the concentration falls exponentially towards zero using the exact same half-life timeline:
*   **After 1 half-life:** 50% eliminated (50% remaining in the body).
*   **After 2 half-lives:** 75% eliminated (25% remaining).
*   **After 3 half-lives:** 87.5% eliminated (12.5% remaining).
*   **After 4 half-lives:** 93.75% eliminated (6.25% remaining).

| Number of Half-Lives | Drug Accumulated (% of Steady State) | Drug Eliminated (%) | Drug Remaining in Body (%) |
| :--- | :--- | :--- | :--- |
| 1 | 50% | 50% | 50% |
| 2 | 75% | 75% | 25% |
| 3 | 87.5% | 87.5% | 12.5% |
| 4 | 93.75% | 93.75% | 6.25% |

#### 3. Determining the Dosing Interval
The half-life dictates the appropriate dosing interval needed to maintain therapeutic efficacy while avoiding drug toxicity.
*   If a drug's dosing interval is set exactly equal to its t1/2, the total fluctuation in plasma levels between doses will be exactly 2-fold.
*   The amplitude of fluctuations in the steady-state concentration relies heavily on the dose interval relative to the t1/2.

#### 4. Justifying a Loading Dose
For a drug with a long half-life (e.g., 24 hours), it naturally takes 3 to 5 days to reach steady state. If this delay is too slow for a patient's clinical condition, a loading dose may be utilized to rapidly achieve the desired target plasma concentration.

*Mnemonic for recalling the percentage of drug eliminated or steady-state achieved per half-life:*
***"Fifty, Seventy-five, Eighty-seven-five... Four half-lives and the drug can't survive!"*** (50% $\rightarrow$ 75% $\rightarrow$ 87.5% $\rightarrow$ 93.75%)

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
