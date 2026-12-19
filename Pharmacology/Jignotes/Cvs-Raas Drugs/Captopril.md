---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Raas Drugs
up: 569
---

# Captopril

#### Overview and Class
*   **Class:** [[ACE Inhibitors|Angiotensin-converting enzyme inhibitors]] (ACE inhibitors or ACEIs).
*   It was the first ACE inhibitor to be marketed. It is an early example of successful drug design based on the chemical knowledge of the target molecule, combining steric properties of peptide antagonists into an orally active non-peptide molecule.
*   Unlike many other prodrug ACE inhibitors, captopril is an active drug.

#### Mechanism of Action
*   Competitively inhibits the angiotensin-converting enzyme (ACE), preventing the conversion of angiotensin I to the potent vasoconstrictor angiotensin II.
*   Reduces [[aldosterone]] secretion, leading to decreased sodium and water retention.
*   Decreases both the preload and afterload on the heart.
*   Additionally blocks the thromboxane effect.
*   *Note:* The hypotensive effect of captopril is heavily dependent on the body's [[sodium]] status.

#### Pharmacokinetics
*   **Route:** Oral administration.
*   **Half-life:** It is a short-acting agent with a short plasma half-life of approximately 1.7 to 2 hours.
*   **Dosing Frequency:** Due to its short half-life, it requires administration 2 to 3 times daily, which is a disadvantage compared to newer, longer-acting ACE inhibitors.
*   **Dosage in [[Heart Failure]]:** The starting dose is typically 6.25 mg three times a day, which is gradually titrated up to a target dose of 50 mg three times a day.
*   **Metabolism:** The pharmacological effect is increased in patients with renal insufficiency, requiring dose adjustments.

#### Clinical Indications
*   **[[Cardiovascular Diseases|Hypertension]]:** Used for blood pressure control, though newer once-daily agents are often preferred for patient compliance.
*   **Heart Failure with Reduced Ejection Fraction (HFrEF):** After initial stabilization, it is used to improve symptoms and survival, often in combination with a beta-blocker.
*   **Myocardial Infarction:** ACE inhibitors are useful in the management of post-MI patients and left ventricular dysfunction.
*   **[[Diabetic Nephropathy]]:** Slows the progression of renal disease and reduces [[proteinuria]].

#### Adverse Effects
*   **Dry Cough:** Occurs in approximately 5% of patients (due to accumulation of [[bradykinin]]).
*   **[[Postural Hypotension]]:** Prominent "first-dose effect" resulting in severe [[Postural Hypotension\|hypotension]], particularly in patients who are volume-depleted or have congestive heart failure.
*   **[[Hyperkalemia]]:** Due to reduced aldosterone levels leading to decreased potassium excretion.
*   **[[Angioedema]]:** A rare but potentially life-threatening complication.
*   **Renal Effects:** Can cause an increase in serum creatinine and proteinuria.
*   **Hematological:** Blood dyscrasias, specifically [[agranulocytosis]] or [[leukopenia]] (rare).
*   **Gastrointestinal/Hepatic:** Loss of taste sensation ([[dysgeusia]]), rare cholestatic jaundice, and hepatic failure.

#### Contraindications
*   **Bilateral renal artery stenosis:** Can precipitate acute [[Acute renal failure|renal failure]] because glomerular filtration pressure is critically dependent on angiotensin II-mediated efferent arteriolar vasoconstriction.
*   **Pregnancy:** ACE inhibitors are absolutely contraindicated as they can cause severe fetal toxicity and teratogenic effects.
*   **[[General Medicine/Jignotes/Endocrine/Pheochromocytoma]]:** Avoided in high-renin states due to the risk of severe postural hypotension.
*   **Concurrent use with neprilysin inhibitors:** Such as [[sacubitril]].

#### Drug Interactions
| Interacting Drug/Class | Clinical Consequence |
| :--- | :--- |
| **[[Potassium-sparing diuretics]]** (e.g., spironolactone), **Potassium supplements** | Increased risk of severe hyperkalemia and potential cardiac arrhythmias. |
| **NSAIDs** (e.g., [[indomethacin]]) | Reduced antihypertensive efficacy and increased risk of renal impairment and hyperkalemia. |
| **[[Lithium]]** | Increases serum lithium concentrations, leading to potential lithium toxicity. |
| **[[Insulin]] or Oral Antidiabetics** | Increased risk of [[Hypoglycemia in neonate\|hypoglycemia]]. |

***
**Mnemonic to remember Captopril Adverse Effects & Contraindications:**
**C** - **Cough**
**A** - **Angioedema** / **Agranulocytosis**
**P** - **[[Potassium]]** excess (**Hyperkalemia**)
**T** - **Taste changes** (**Dysgeusia**)
**O** - **Orthostatic hypotension** (First-dose effect)
**P** - **Pregnancy** contraindication / **Proteinuria**
**R** - **[[Renal Artery Stenosis]]** contraindication
**I** - **Indomethacin** / **NSAIDs** interaction
**L** - **Liver toxicity** (**Cholestatic jaundice**) / **Lithium toxicity** risk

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
