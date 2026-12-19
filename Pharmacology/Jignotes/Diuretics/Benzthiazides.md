---
status: pending
tags: []
subject: Pharmacology
topic: Diuretics
up: 644
---

# Benzthiazides

### Benzothiadiazines (Thiazide and Thiazide-like Diuretics)

Benzothiadiazines, commonly known as [[thiazide diuretics]], and their related structural analogs ([[thiazide-like diuretics]]), are among the most widely prescribed classes of diuretics and antihypertensive drugs.

#### Classification
*   **Thiazide Diuretics**: Chlorothiazide, [[Hydrochlorothiazide]].
*   **Thiazide-like Diuretics**: [[Chlorthalidone]], [[Indapamide]], [[Metolazone]], [[Xipamide]].

#### Mechanism of Action
*   **Primary Target**: They act on the early distal tubule (Site 3 of the [[nephron]]).
*   **Ion Transport Inhibition**: They directly inhibit the Na+-Cl- symporter at the luminal membrane of the [[distal convoluted tubule]] (DCT).
*   **Water and Solute Excretion**: By blocking sodium and chloride reabsorption, they promote the excretion of these ions along with water. 
*   **Calcium Sparing Effect**: Unlike [[loop diuretics]] which cause [[hypocalcemia]] by increasing calcium excretion, thiazides decrease calcium excretion, which can result in [[hypercalcemia]].

> [!warning] Diagram Alert
> drawing of a nephron highlighting the early distal convoluted tubule and the luminal Na+-Cl- symporter being blocked by thiazide molecules

#### Pharmacokinetics & Specific Drug Features
*   **Chlorthalidone**: Has a long duration of action and is often preferred for the management of [[Systemic hypertension|hypertension]].
*   **Indapamide**: Unique among the group as it undergoes prominent hepatic excretion.
*   **Metolazone**: Highly effective even in patients with significantly impaired renal function where the glomerular filtration rate (GFR) is < 40 ml/min.

#### Therapeutic Uses
*   **Hypertension**: They are the standard first-line therapy for mild to moderate hypertension. In patients with normal renal function, they are actually more effective antihypertensive agents than loop diuretics due to their sustained duration of action and absence of profound rebound sodium retention.
*   **[[Edema]]**: Highly beneficial for fluid overload states associated with [[Heart failure|congestive heart failure]], [[Primary Biliary Cirrhosis\|liver cirrhosis]], [[chronic kidney disease]], and [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]].
*   **[[Nephrogenic Diabetes Insipidus]]**: Paradoxically reduces urine output in this condition.
*   **Calcium Nephrolithiasis**: Because they reduce urinary calcium excretion, they are highly effective in preventing recurrent calcium stones.
*   **[[Osteoporosis]]**: The calcium-retaining effect makes them a beneficial antihypertensive choice for patients with concomitant osteoporosis.

#### Adverse Effects
Thiazides can cause significant metabolic and electrolyte disturbances.
*   **Electrolyte Depletion**: [[Hypokalemia]] and [[hyponatremia]] are common. They are often co-administered with [[potassium-sparing diuretics]] (like Triamterene or Amiloride) to prevent potassium depletion.
*   **Metabolic Elevations**: [[Diabetes Mellitus|Hyperglycemia]], [[Gout and Hyperuricemia\|hyperuricemia]], and [[hyperlipidemia]].
*   **Hypercalcemia**: Due to increased calcium reabsorption.
*   **Miscellaneous**: Impotence has been reported.
*   **Oncologic Risk**: Hydrochlorothiazide specifically has been associated with an increased risk of certain skin cancers (such as [[squamous cell carcinoma]] and [[basal cell carcinoma]]) due to its photosensitizing properties.

> **Mnemonic for Thiazide Adverse Effects:** 
> Remember **"Hyper GLUC"** and **"Hypo NaK"**
> *   **Hyper** **G**lycemia, **L**ipidemia, **U**ricemia, **C**alcemia.
> *   **Hypo** **Na** (Sodium - Hyponatremia), **K** (Potassium - Hypokalemia).

#### Contraindications and Precautions
*   **[[Gout and Hyperuricemia|Gout]]**: Can precipitate acute attacks due to hyperuricemia.
*   **Diabetes Mellitus**: Use with caution as they can worsen glycemic control (hyperglycemia).
*   **Severe Renal Failure**: Most thiazides lose their efficacy when GFR drops below 30-40 ml/min, with the notable exception of Metolazone.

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
