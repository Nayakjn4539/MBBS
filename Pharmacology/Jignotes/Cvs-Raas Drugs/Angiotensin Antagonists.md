---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Raas Drugs
up: 572
---


# Angiotensin Antagonists (Angiotensin Receptor Blockers)

Angiotensin Antagonists, broadly known in clinical practice as Angiotensin Receptor Blockers (ARBs), are a major class of cardiovascular medications that modulate the [[Renin-Angiotensin-Aldosterone System]] (RAAS). They are widely used in the management of [[Systemic hypertension\|hypertension]], [[Heart failure|congestive heart failure]], and [[diabetic nephropathy]]. 

All drugs in this class share the common suffix **"-sartan"**.

### Classification and Examples
*   **Prototype:** [[Losartan]]
*   **Other commonly used agents:** Valsartan, Telmisartan, Candesartan, Irbesartan, Olmesartan, Eprosartan.

---

### Mechanism of Action

ARBs exert their pharmacological effects by acting as highly selective, competitive antagonists at the AT1 receptor (Angiotensin II Type 1 receptor), which is located on vascular smooth muscle, [[Adrenal Glands - Anatomy and Physiology|adrenal glands]], and the myocardium. 

By blocking the AT1 receptor, they inhibit the following physiological actions of [[Angiotensin|Angiotensin II]]:
1.  **Vasoconstriction:** Prevents direct constriction of both arteries and veins, leading to decreased total peripheral resistance and a fall in [[blood pressure]].
2.  **Aldosterone Secretion:** Blocks the release of [[aldosterone]] from the [[adrenal cortex]], reducing sodium and water retention.
3.  **Sympathetic Overactivity:** Decreases central and peripheral [[Autonomic Nervous System|sympathetic nervous system]] outflow and reduces the release of [[norepinephrine]].
4.  **Cardiac Remodeling:** Prevents Angiotensin II-induced myocardial hypertrophy, cardiac fibrosis, and vascular remodeling.

*Key Difference from ACE Inhibitors:* Unlike ACE inhibitors, ARBs do not inhibit the enzyme kininase II (ACE). Therefore, they do not interfere with the degradation of [[bradykinin]] and substance P. The absence of bradykinin accumulation drastically reduces the risk of characteristic side effects like dry cough and [[angioedema]].

> [!warning] Diagram Alert
> mechanism of action of angiotensin receptor blockers in the renin angiotensin aldosterone system showing blockade at at1 receptors and sparing of bradykinin breakdown

---

### Pharmacokinetics

*   **Administration:** Given orally.
*   **Protein Binding:** Highly bound to [[plasma proteins]] (>90%).
*   **Metabolism & Prodrugs:** 
    *   Losartan undergoes extensive first-pass metabolism by hepatic cytochrome P450 (CYP2C9 and CYP3A4) to an active carboxylic acid metabolite which is 10-40 times more potent.
    *   Candesartan cilexetil and Olmesartan medoxomil are prodrugs hydrolyzed to their active forms in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] during absorption.
*   **Half-life:** Telmisartan has the longest half-life (up to 24 hours), allowing for true once-daily dosing.
*   **Excretion:** Eliminated primarily via the biliary and fecal routes, making dose adjustments generally unnecessary in mild to moderate renal impairment.

---

### Pharmacological Actions

| Target Organ/System | Effect of ARBs |
| :--- | :--- |
| **Cardiovascular System** | Potent vasodilation of both arterioles and veins, leading to reduced cardiac preload and cardiac afterload. Decreases overall blood pressure without inducing reflex [[tachycardia]]. |
| **Kidney** | Dilates the efferent arteriole > afferent arteriole, reducing intraglomerular pressure. Decreases [[proteinuria]] and slows the progression of [[chronic kidney disease]]. |
| **Adrenal Cortex** | Decreases aldosterone release, promoting sodium excretion and potassium retention. |

---

### Therapeutic Uses

1.  **Hypertension:** Used as first-line agents, especially in patients with co-morbidities like [[diabetes mellitus]], left ventricular hypertrophy, or those who cannot tolerate ACE inhibitors due to severe dry cough.
2.  **Congestive Heart Failure (CHF):** Recommended for patients with Heart Failure with reduced Ejection Fraction (HFrEF). They improve symptoms, decrease hospitalization rates, and reduce mortality by halting cardiac remodeling.
3.  **Diabetic Nephropathy:** Losartan and Irbesartan have proven efficacy in delaying the progression of end-stage renal disease and reducing microalbuminuria in [[Type 2 Diabetes Mellitus]].
4.  **Myocardial Infarction:** Given post-MI to prevent adverse ventricular remodeling and improve survival (e.g., Valsartan).

---

### Adverse Effects

ARBs are generally well-tolerated, with a side-effect profile comparable to a placebo in many clinical trials. However, some important adverse effects include:
*   **Hypotension:** First-dose hypotension can occur, especially in volume-depleted patients (e.g., those on high-dose [[Classification and mechanism of action of diuretics|diuretics]]).
*   **[[Hyperkalemia]]:** Due to decreased aldosterone levels. Risk is increased if combined with [[potassium-sparing diuretics]] or potassium supplements.
*   **Renal Dysfunction:** Can precipitate [[acute renal failure]] in patients dependent on the RAAS to maintain glomerular filtration rate (GFR).
*   **Teratogenicity:** Can cause fetal toxicity, oligohydramnios, pulmonary hypoplasia, and neonatal skull defects. 

---

### Contraindications

To easily remember the major contraindications for RAAS inhibitors (both ACEIs and ARBs), use the mnemonic **PARK**:

*   **P** - **Pregnancy**: Absolutely contraindicated due to teratogenicity. 
*   **A** - **Allergy** or history of severe angioedema to the drug class.
*   **R** - **[[Renal Artery Stenosis]]**: Contraindicated in **bilateral** renal artery stenosis (or unilateral stenosis in a solitary kidney) as it will precipitate acute renal failure.
*   **K** - **Hyperkalemia**: Avoid if baseline serum potassium is > 5.5 mEq/L.

---

### Important Drug Interactions

*   **Potassium-Sparing Diuretics (e.g., Spironolactone, Eplerenone):** Additive potassium retention leads to dangerous hyperkalemia.
*   **NSAIDs:** Drugs like [[Ibuprofen]] inhibit prostaglandin synthesis, leading to afferent arteriolar constriction. This counteracts the antihypertensive and renoprotective efficacy of ARBs and increases the risk of renal impairment.
*   **[[Lithium]]:** ARBs can decrease renal clearance of lithium, increasing the risk of lithium toxicity.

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
