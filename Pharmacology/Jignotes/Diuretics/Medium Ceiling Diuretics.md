---
status: pending
tags: []
subject: Pharmacology
topic: Diuretics
up: 640
---

# Medium Ceiling Diuretics (Thiazides and Thiazide-like Diuretics)

Medium ceiling diuretics are a widely used class of diuretic agents that primarily exert their effects by inhibiting the reabsorption of [[sodium]] and water in the [[kidney]]. They are the standard of therapy for mild to moderate [[Systemic hypertension|hypertension]] and are frequently used in the management of [[edema]]. 

### Classification of Medium Ceiling Diuretics

These drugs are grouped based on their chemical structure into true thiazides and [[thiazide-like diuretics]] (which lack the benzothiadiazine ring but have an identical mechanism of action).

| Category | Representative Drugs |
| :--- | :--- |
| **Thiazide Type** | Chlorothiazide, [[Hydrochlorothiazide]] |
| **Thiazide-like Type** | [[Chlorthalidone]], [[Indapamide]], [[Metolazone]], [[Xipamide]] |

### Mechanism of Action

*   **Site of Action:** The primary site of action is the early distal tubule (Site 3 of the [[nephron]]).
*   **Target Transporter:** They selectively block the Na+-Cl- symporter at the luminal membrane of the [[distal convoluted tubule]].
*   **Ion Excretion:** By inhibiting this symporter, they prevent the reabsorption of sodium and chloride, leading to increased excretion of these ions along with water. 
*   **Calcium Sparing Effect:** Unlike [[loop diuretics]], thiazides cause [[hypercalcemia]] by decreasing the renal excretion of [[calcium]]. 

> [!warning] Diagram Alert
> Illustration of a nephron highlighting the early distal convoluted tubule (Site 3) showing the Na+-Cl- symporter being blocked by thiazide diuretics, resulting in increased Na+ and Cl- in the tubular lumen.

### Clinical Uses

Medium ceiling diuretics are foundational in treating various cardiovascular and renal conditions:

1.  **Hypertension:** They are considered first-line or standard therapy for mild to moderate hypertension. They are more effective antihypertensive agents than loop diuretics in patients with normal [[Renal Function Tests|renal function]] due to their longer duration of action.
2.  **Edema:** Used to mobilize fluid in conditions like [[heart failure]], [[Primary Biliary Cirrhosis|liver cirrhosis]], [[chronic kidney disease]], and [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]. 
3.  **[[Nephrogenic diabetes insipidus]]:** Paradoxically used to reduce urine volume in this condition.
4.  **Renal calcium stones (Idiopathic hypercalciuria):** Due to their ability to decrease calcium excretion, they are highly effective in preventing recurrent kidney stones caused by calcium crystals.

*Note on Renal Impairment:* Most thiazides lose their efficacy when the glomerular filtration rate (GFR) falls below 40 mL/min, with the notable exception of metolazone and indapamide, which remain effective at lower GFRs.

### Adverse Effects

The adverse effects of medium ceiling diuretics are largely metabolic and electrolyte-related. 

| System / Category | Specific Adverse Effects |
| :--- | :--- |
| **Electrolyte Imbalances** | [[Hypokalemia]], [[Hyponatremia]], [[Metabolic alkalosis]] |
| **Metabolic Disturbances** | [[Diabetes Mellitus\|Hyperglycemia]] (glucose intolerance), [[Gout and Hyperuricemia\|Hyperuricemia]] (can precipitate gout), Hypercalcemia, [[Hyperlipidemia]] |
| **Dermatological / Oncological** | Photosensitivity; Hydrochlorothiazide specifically has been associated with an increased risk (10%–70%) of certain skin cancers ([[squamous cell carcinoma]], nonmelanoma basal cell carcinoma). |

### 🧠 Mnemonic for Thiazide Adverse Effects

To remember the metabolic and electrolyte disturbances caused by Thiazides, remember that they make you **"Hyper"** about **GLUC**ose and **"Hypo"** about **NaK**edness:

*   **Hyper G.L.U.C.** 
    *   **G**lycemia (Hyperglycemia)
    *   **L**ipidemia (Hyperlipidemia)
    *   **U**ricemia (Hyperuricemia)
    *   **C**alcemia (Hypercalcemia)
*   **Hypo Na.K.**
    *   **Na**tremia (Hyponatremia)
    *   **K**alemia (Hypokalemia)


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
