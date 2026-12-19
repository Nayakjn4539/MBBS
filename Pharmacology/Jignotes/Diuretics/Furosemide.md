---
status: pending
tags: []
subject: Pharmacology
topic: Diuretics
up: 637
---

# Furosemide

**Furosemide** is a highly potent, fast-acting loop diuretic (also known as a high-ceiling diuretic) widely used in clinical practice for the rapid mobilization of edema fluid and the management of severe fluid overload conditions. Chemically, it is a sulfonamide derivative.

---

#### **Mechanism of Action**

Furosemide acts primarily on the **luminal membrane** of the thick ascending limb of the [[loop of Henle]].

1. **Inhibition of Ion Transport:** It competitively binds to and inhibits the Na+/K+/2Cl- cotransporter (NKCC2).
2. **Loss of Transepithelial Potential:** By blocking this transporter, it abolishes the normal lumen-positive transepithelial potential difference that usually drives the paracellular reabsorption of divalent cations.
3. **Electrolyte Excretion:** This results in a massive, dose-dependent urinary excretion of [[sodium]], [[potassium]], chloride, [[calcium]], and [[magnesium]].
4. **Vascular Effect (Non-diuretic action):** When administered intravenously, furosemide causes acute venodilation mediated by the release of [[prostaglandins]]. This rapidly increases systemic venous capacitance and decreases left ventricular filling pressure (preload) _before_ the onset of the diuretic effect, providing immediate relief in acute pulmonary edema.

> [!warning] Diagram Alert
> Flowchart depicting the mechanism of action of Furosemide in the thick ascending limb of the loop of Henle, showing the blockage of the Na+/K+/2Cl- cotransporter and the subsequent downstream effects on calcium and magnesium excretion.

---

#### **Pharmacokinetics**

- **Absorption:** Rapidly but variably absorbed orally (about 60% bioavailability), though absorption is significantly reduced in severe [[Heart failure|congestive heart failure]] due to gut wall edema.
- **Distribution:** Highly bound to [[plasma proteins]] and does not easily pass into the glomerular filtrate.
- **Secretion:** It reaches its site of action (tubular lumen) by being actively secreted into the [[proximal convoluted tubule]] via the organic acid transport system.
- **Metabolism & Excretion:** Partly metabolized in the liver (glucuronidation) and excreted primarily unchanged by the kidneys.
- **Duration of Action:** Has a very short half-life and duration of action (2-4 hours). To prevent rebound sodium retention activated by the [[renin-angiotensin-aldosterone system]], it often requires multiple daily dosings.

---

#### **Therapeutic Uses**

Because of its rapid onset and high efficacy, furosemide is the drug of choice for conditions requiring rapid fluid removal.

- **Acute Pulmonary Edema & Acute Left Ventricular Failure:** The primary drug of choice (given IV) because its immediate venodilatory action rapidly decreases preload, followed by profound diuresis.
- **Congestive Heart Failure (CHF):** Used to relieve pulmonary congestion and peripheral edema, particularly in moderate to severe cases.
- **Cirrhotic Edema & Ascites:** Frequently combined with spironolactone to prevent hypokalemia and effectively manage fluid overload in [[Primary Biliary Cirrhosis|liver cirrhosis]].
- **Renal Insufficiency:** Remains effective even when the glomerular filtration rate (GFR) falls below 40 ml/min, unlike [[thiazide diuretics]].
- **[[Cardiovascular Diseases\|Hypertension]]:** Used _only_ in special circumstances (e.g., severe hypertension complicated by [[Acute renal failure|renal failure]] or massive volume overload). It is not a routine first-line antihypertensive due to its short duration of action.
- **Acute [[Hypercalcemia]]:** Used alongside aggressive intravenous normal saline to promote urinary calcium excretion.

---

#### **Adverse Effects**

The adverse effects of Furosemide are primarily extensions of its profound diuretic action, leading to severe fluid and electrolyte imbalances.

**Mnemonic to remember Furosemide Side Effects:** **"OH DANG"**

- **O**totoxicity
- **H**ypokalemia, **H**ypomagnesemia, **H**ypocalcemia, **H**yponatremia
- **D**ehydration (Volume depletion / Orthostatic hypotension)
- **A**llergy (Sulfa cross-reactivity)
- **N**ephrotoxicity / **N**ephrocalcinosis risk (rarely)
- **G**out (Hyperuricemia)

- **Electrolyte Imbalances:** Causes massive loss of ions resulting in [[hypokalemia]], [[hyponatremia]], [[hypocalcemia]], and [[hypomagnesemia]]. This can also present as hypochloremic metabolic alkalosis.
- **[[Ototoxicity]]:** Causes dose-dependent (and sometimes permanent) nerve deafness, particularly when given as a rapid IV bolus or combined with other ototoxic drugs.
- **[[Gout and Hyperuricemia|Hyperuricemia]]:** Competes with [[Uric Acid Synthesis Inhibitors\|uric acid]] for proximal tubular secretion and increases proximal reabsorption due to volume depletion, which can precipitate acute gout attacks.
- **[[Diabetes Mellitus|Hyperglycemia]] and [[Hyperlipidemia]]:** Can cause mild carbohydrate intolerance and alter lipid profiles, though less severely than thiazides.
- **Hypersensitivity Reactions:** Because it is a sulfonamide, it can cause skin rashes, [[Pulmonary Eosinophilia|eosinophilia]], and rare cases of [[Glomerulonephritis#Interstitial Nephritis|interstitial nephritis]].

---

#### **Important Drug Interactions**

| Concomitant Drug                         | Pharmacological Interaction / Clinical Consequence                                                                                              |
| :--------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------- |
| **NSAIDs (e.g., [[Indomethacin]])**  | Inhibit the synthesis of renal prostaglandins, which blunts both the diuretic and venodilatory efficacy of furosemide.                 |
| **[[Aminoglycosides]] & [[Vancomycin]]** | Additive toxicity leading to severe, potentially irreversible ototoxicity and nephrotoxicity.                                  |
| **[[Digoxin]] / Cardiac Glycosides**     | Furosemide-induced hypokalemia dramatically increases the risk of life-threatening digitalis toxicity and cardiac arrhythmias. |
| **[[Lithium]]**                          | Furosemide-induced sodium depletion leads to compensatory proximal tubular reabsorption of lithium, causing lithium toxicity.      |

---

#### **Contraindications and Cautions**

- **Hepatic Encephalopathy / Severe Liver Cirrhosis:** Furosemide-induced hypokalemia and [[alkalosis]] can increase ammonia production and renal NH3 reabsorption, precipitating hepatic coma.
- **Severe Hypokalemia or Hyponatremia:** Must be corrected prior to loop diuretic administration.
- **Anuria / Acute Renal Failure:** If anuria is unresponsive to a trial dose, further administration is contraindicated.
- **Sulfonamide Allergy:** Use cautiously; patients with severe sulfa allergy can react to furosemide (in such cases, ethacrynic acid, a non-sulfa loop diuretic, is used).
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
