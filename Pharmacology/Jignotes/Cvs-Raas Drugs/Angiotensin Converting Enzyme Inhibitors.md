---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Raas Drugs
up: 568
---

# Angiotensin Converting Enzyme Inhibitors

# Angiotensin Converting Enzyme (ACE) Inhibitors

### Overview
Angiotensin Converting Enzyme Inhibitors (ACEIs) are a primary class of cardiovascular drugs widely utilized in the pharmacotherapy of [[Systemic hypertension\|hypertension]], [[Heart failure\|congestive heart failure]], acute myocardial infarction, and [[diabetic nephropathy]]. These agents are structurally and pharmacologically designed to modulate the [[renin-angiotensin-aldosterone system]] (RAAS), preventing the deleterious effects of excessive [[Angiotensin|Angiotensin II]]. 

All drugs in this class can be easily identified by their pharmacological suffix **"-pril"**. 

### Classification and Examples
ACE Inhibitors can be broadly divided based on their requirement for hepatic activation (prodrug status). 

| Prodrug Status | Drug Examples | Pharmacokinetic Notes |
| :--- | :--- | :--- |
| **Active Drugs** (Not prodrugs) | [[Captopril]], Lisinopril | Captopril is short-acting and does not require hepatic biotransformation. |
| **Prodrugs** | [[Enalapril]], Ramipril, Fosinopril, Perindopril, Quinapril, Moexipril, Trandolapril | Must be converted to their active metabolite forms in the liver (e.g., Enalapril is converted to enalaprilat). |

### Mechanism of Action
ACE Inhibitors exert their pharmacological effects through a dual mechanism affecting both the renin-angiotensin-aldosterone system and the kallikrein-kinin system:

1. **Inhibition of Angiotensin II Synthesis:** They competitively inhibit angiotensin-converting enzyme (ACE), preventing the conversion of the inactive Angiotensin I into the potent vasoconstrictor Angiotensin II. The subsequent drop in Angiotensin II leads to decreased [[aldosterone]] secretion, reduced salt and water retention, and decreased sympathetic nervous system activation. 
2. **Accumulation of Bradykinin:** ACE is functionally identical to kininase II, the enzyme responsible for the degradation of [[bradykinin]]. By inhibiting this enzyme, ACEIs cause an accumulation of bradykinin in the tissues and blood. This accumulation potentiates the antihypertensive vasodilation effect but is also the primary culprit behind class-specific adverse effects like [[angioedema]] and dry cough.

> [!warning] Diagram Alert
> Flowchart showing the Renin-Angiotensin-Aldosterone System (RAAS) and the Kallikrein-Kinin system, demonstrating the dual site of action of ACE inhibitors blocking the conversion of Angiotensin I to Angiotensin II, as well as preventing the breakdown of Bradykinin

### Therapeutic Uses
*   **Hypertension:** Used as a first-line treatment for uncomplicated hypertension to lower blood pressure by reducing total peripheral resistance and [[cardiac output]]. 
*   **[[Heart Failure]] (HFrEF):** Strongly recommended for all patients with chronic stable heart failure with reduced ejection fraction. They improve survival, reduce adverse cardiac remodeling, and relieve symptoms. 
*   **Acute Myocardial Infarction:** Administered early post-MI to reduce mortality and prevent adverse ventricular remodeling.
*   **Diabetic Nephropathy:** Considered the best drug class for reducing [[proteinuria]] and protecting against declining renal function in diabetic patients.
*   **Peripheral Artery Disease:** Used to reduce cardiovascular events.

### Adverse Effects
The adverse effect profile of ACE inhibitors is largely tied to their mechanism of action. 

*   **Dry Cough:** The most common side effect, driven by the accumulation of bradykinin and substance P in the respiratory tract. 
*   **Angioedema:** A rare but potentially severe and life-threatening swelling of the lips, tongue, and airways, also mediated by bradykinin accumulation. 
*   **[[Hyperkalemia]]:** Occurs due to the suppression of aldosterone, leading to potassium retention. The risk is significantly increased in the presence of renal insufficiency or when combined with [[potassium-sparing diuretics]].
*   **First-dose Hypotension:** A sharp, profound drop in blood pressure following the initial dose, which is especially marked in patients who are volume-depleted or have severe congestive heart failure.
*   **[[Dysgeusia]]:** A reversible loss or alteration of taste sensation.
*   **[[Neutropenia]]:** A rare hematological complication.
*   **Dermatological Issues:** Can cause [[Alopecia Areata|alopecia]], pruritus (itching), and maculopapular rash.

### Contraindications & Precautions
*   **Pregnancy:** ACE inhibitors are absolutely contraindicated during pregnancy due to severe teratogenic effects on the fetus.
*   **Bilateral Renal Artery Stenosis:** Contraindicated because blocking Angiotensin II removes the efferent arteriolar vasoconstriction essential for maintaining glomerular filtration pressure, precipitating acute [[Acute renal failure|renal failure]].
*   **Drug Interactions:** Must be used cautiously with potassium-sparing diuretics (e.g., spironolactone) due to the high risk of fatal hyperkalemia. Combining with NSAIDs should be avoided as NSAIDs can reduce their antihypertensive efficacy and further risk renal impairment. 

### Mnemonics for Exam Revision

**CAPTOPRIL** (To remember the side effects and contraindications):
*   **C** - Cough (Dry, due to bradykinin)
*   **A** - Angioedema 
*   **P** - Potassium excess (Hyperkalemia)
*   **T** - Taste changes (Dysgeusia)
*   **O** - Orthostatic hypotension / First-dose hypotension
*   **P** - Pregnancy contraindication (Teratogenic)
*   **R** - Renal failure (In bilateral renal artery stenosis)
*   **I** - [[Indomethacin]] / NSAID interaction
*   **L** - [[Leukopenia]] / Neutropenia

**A-PRIL** (To remember the drug suffix & core action):
*   **A**ll **P**revent **R**enin-**I**nduced **L**ethality (Improves survival in heart failure/MI).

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
