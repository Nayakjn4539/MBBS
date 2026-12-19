---
status: pending
tags: []
subject: Pharmacology
topic: Anti-Diabetic Drugs And Glucagon
up: 262
---

# Sodium-Glucose Co-Transporter-2 Inhibitors

**Sodium-Glucose Co-Transporter-2 Inhibitors** (also widely known as **Gliflozins** or **SGLT2 inhibitors**) are a class of oral anti-diabetic medications that provide a unique, insulin-independent mechanism to lower [[Blood glucose homeostasis|blood glucose levels]] by targeting the kidneys. 

### Common Drugs in this Class
* Canagliflozin
* Dapagliflozin
* Empagliflozin
* Ertugliflozin

> [!warning] Diagram Alert
> flowchart showing the mechanism of sglt2 inhibitors in the renal proximal tubule blocking glucose reabsorption leading to glucosuria

### Mechanism of Action
* **Normal Physiology**: Under physiological conditions, the sodium-glucose cotransporter 2 (SGLT2) located in the early segment of the [[proximal convoluted tubule]] of the [[kidney]] reabsorbs approximately 90% of filtered [[glucose]] back into the bloodstream.
* **Pharmacological Inhibition**: SGLT2 inhibitors competitively and reversibly block this transporter protein.
* **Primary Result**: This blockade severely decreases the renal reabsorption of filtered glucose, lowers the [[renal threshold]] for glucose, and significantly increases urinary glucose excretion (a state of induced glucosuria).
* **Secondary Effects**: The inhibition of sodium reabsorption concurrently promotes mild natriuresis and an [[Water diuresis and osmotic diuresis#Osmotic Diuresis|osmotic diuresis]]. This contributes to lowering [[blood pressure]] and reducing both cardiac preload and cardiac afterload.

### Pharmacokinetics (ADME)
* **Absorption**: These agents are readily absorbed after oral administration, demonstrating good oral bioavailability (generally >65%).
* **Distribution**: They are highly bound to [[plasma proteins]] (>85%).
* **Metabolism**: The major route of elimination is via hepatic metabolism. This is primarily achieved through O-glucuronidation by uridine diphosphate-glucuronosyltransferase (UGT enzymes), with minimal involvement of the cytochrome P450 system.
* **Excretion**: Inactive metabolites and a small fraction of unchanged drug are excreted in the urine and feces. They possess a long half-life (ranging from 11 to 17 hours), which allows for convenient once-daily dosing.

### Clinical Indications

| Indication | Description & Clinical Pearls |
| :--- | :--- |
| **[[Type 2 Diabetes Mellitus]]** | Used as monotherapy or in combination regimens (e.g., with [[Anti-Diabetic Drugs\|Metformin]]) to improve glycemic control. They uniquely promote weight loss due to the continuous caloric loss of glucose in the urine. |
| **[[Heart Failure]]** | Proven to reduce hospitalization and total mortality in patients with heart failure with reduced ejection fraction (HFrEF), regardless of whether the patient has concurrent diabetes. |
| **[[Atherosclerosis\|Cardiovascular Disease]]** | Specifically, agents like Empagliflozin and Canagliflozin reduce cardiovascular mortality, nonfatal stroke, and [[Myocardial Infarction)\|myocardial infarction]] in high-risk patients. |
| **[[Diabetic Nephropathy]]** | Provide strong renal protection by reducing glomerular hyperfiltration, decreasing [[proteinuria]], and slowing the overall decline in [[Renal Function Tests\|renal function]] and progression to end-stage kidney disease. |

### Adverse Effects
* **Genitourinary infections**: The glucose-rich urine provides an ideal environment for microbial growth, significantly increasing the risk of vulvovaginal candidiasis (yeast infections), balanitis, and [[Treatment of Urinary Tract Infections|urinary tract infections]] (UTIs).
* **Volume depletion**: Due to the induced osmotic diuresis, patients may experience dehydration, [[Postural Hypotension|hypotension]], dizziness, and orthostatic hypotension.
* **Euglycemic diabetic ketoacidosis**: A rare but serious and potentially life-threatening complication where patients develop [[diabetic ketoacidosis]] (DKA) but present with near-normal or only mildly elevated blood glucose levels, making it easy to miss initially.
* **[[Fournier's Gangrene]]**: A very rare, life-threatening [[necrotizing fasciitis]] of the perineum associated with this class.
* **Specific to Canagliflozin**: Clinical trials have associated this specific agent with an increased risk of bone fractures and lower limb amputations (particularly involving the toes or midfoot).

### Contraindications and Precautions
* **Severe renal impairment**: Because their mechanism of action relies entirely on adequate delivery of glucose to the tubules via the glomerular filtration rate ([[Measurement of GFR|GFR]]), they lose efficacy in severe [[Acute renal failure\|renal failure]] and are contraindicated in patients on hemodialysis.
* **[[Type 1 Diabetes Mellitus]]**: Generally contraindicated or not recommended due to a significantly elevated risk of precipitating diabetic ketoacidosis.
* **Concomitant Diuretic Therapy**: Use with extreme caution in the elderly or patients concurrently taking [[loop diuretics]] (e.g., [[Furosemide]]) due to the risk of exacerbated hypovolemia and [[acute kidney injury]].

### Mnemonic
To easily remember the key features and side effects of SGLT2 inhibitors, think of the suffix "**-FLOZIN**":
* **F** - **F**requent urinary tract infections and fungal infections
* **L** - **L**owers blood pressure and weight
* **O** - **O**smotic diuresis (causes dehydration)
* **Z** - **Z**ero [[Hypoglycemia in neonate|hypoglycemia]] risk (when used as monotherapy)
* **I** - **I**ncreased risk of DKA (specifically euglycemic diabetic ketoacidosis)
* **N** - **N**ephroprotective and cardioprotective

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
