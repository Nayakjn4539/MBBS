---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Raas Drugs
up: 570
---

# Enalapril

Enalapril is a widely used cardiovascular medication belonging to the pharmacological class of **ACE inhibitors** (Angiotensin-Converting Enzyme inhibitors). It plays a critical role in the modulation of the [[Renin-Angiotensin-Aldosterone System]] (RAAS) and is frequently utilized in the management of various cardiovascular and renal conditions. 

#### Mechanism of Action
Enalapril exerts its pharmacological effects by competitively inhibiting the Angiotensin-converting enzyme (ACE). This inhibition leads to the following physiological cascade:
*   **Decreased [[Angiotensin|Angiotensin II]]**: Blocks the conversion of biologically inactive Angiotensin I to the potent vasoconstrictor Angiotensin II. 
*   **Decreased [[Aldosterone]]**: Reduced Angiotensin II levels lead to decreased secretion of Aldosterone from the [[Adrenal cortex]], promoting [[Sodium]] and Water excretion while retaining [[Potassium]].
*   **Increased [[Bradykinin]]**: ACE (also known as Kininase II) is responsible for the degradation of Bradykinin. Inhibition of this enzyme leads to the accumulation of Bradykinin, a potent vasodilator, which contributes to the blood pressure-lowering effect but is also responsible for certain adverse effects like cough and [[Angioedema]].
*   **Increased Renin**: Due to the loss of negative feedback normally provided by Angiotensin II, plasma Renin levels increase.

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of ace inhibitors in the renin angiotensin aldosterone system and the bradykinin degradation pathway

#### Pharmacokinetics
Enalapril has unique pharmacokinetic properties compared to some other drugs in its class.

| Pharmacokinetic Parameter | Description |
| :--- | :--- |
| **Drug Nature** | It is a **Prodrug**. |
| **Active Metabolite** | After oral administration, it is rapidly converted via hepatic esterases into its active form, **Enalaprilat**. |
| **Route of Administration** | Enalapril is administered orally. Enalaprilat is available as an intravenous formulation, making it useful in Hypertensive emergencies. |
| **Half-life & Dosing** | It has a longer half-life compared to short-acting agents like [[Captopril]], allowing for once or twice-daily dosing. |

#### Therapeutic Indications
Enalapril is indicated in several major cardiovascular and systemic disorders:
*   **[[Cardiovascular Diseases|Hypertension]]**: Used as a first-line agent, either alone or in combination with [[Thiazide diuretics]] or [[Calcium channel blockers]]. 
*   **[[Heart Failure]] (HFrEF)**: A cornerstone therapy for Heart failure with reduced ejection fraction. It reduces both preload and afterload, improves symptoms, and significantly decreases patient mortality.
*   **[[Diabetic Nephropathy]]**: Protects renal function and reduces [[Proteinuria]] in diabetic patients.
*   **[[Myocardial Infarction)|Acute Myocardial Infarction]]**: Used in the post-infarction period to prevent cardiac remodeling and improve survival.

#### Adverse Effects
The adverse effects of Enalapril are generally related to the suppression of Angiotensin II and the accumulation of Bradykinin. 

*   **Dry Cough**: The most common adverse effect (up to 20% of patients); caused by the accumulation of Bradykinin and Substance P in the lungs.
*   **Angioedema**: A rare but potentially life-threatening reaction (swelling of lips, tongue, and upper airway). 
*   **First-Dose Hypotension**: Common in volume-depleted patients or those with severe Heart failure.
*   **[[Hyperkalemia]]**: Results from decreased Aldosterone production.
*   **[[Acute renal failure|Renal Failure]]**: Can precipitate acute kidney injury in patients with Bilateral renal artery stenosis.
*   **[[Dysgeusia]]**: Loss or alteration of taste sensation.
*   **Rare Effects**: Cholestatic jaundice, Hepatotoxicity, and [[Agranulocytosis]].

**Mnemonic for ACE Inhibitors Adverse Effects:**
*Remember the word **CAPTOPRIL** (a sister drug in the same class) to recall the side effects:*
* **C** - **Cough**
* **A** - **Angioedema** / **Allergic reactions**
* **P** - **Potassium** elevation (**Hyperkalemia**)
* **T** - Taste changes
* **O** - **Orthostatic hypotension** (First-dose)
* **P** - **Pregnancy contraindication**
* **R** - **Renal failure** (in Bilateral renal artery stenosis)
* **I** - **[[Indomethacin]]** interaction (NSAIDs reduce efficacy)
* **L** - **[[Leukopenia]]** (rare)

#### Contraindications
*   **Pregnancy**: Absolute contraindication (FDA Category X). It is highly teratogenic, causing fetal renal agenesis, oligohydramnios, and defective long bone development.
*   **Bilateral Renal Artery Stenosis**: Contraindicated because glomerular filtration in these patients is critically dependent on Angiotensin II-mediated efferent arteriole constriction.
*   **History of Angioedema**: Avoid in patients who have previously experienced Angioedema on any [[ACE Inhibitors|ACE inhibitor]].

#### Drug Interactions
| Interacting Drug | Consequence |
| :--- | :--- |
| **[[Potassium-sparing diuretics]]** (e.g., Spironolactone) | Increased risk of severe **Hyperkalemia** and cardiac arrhythmias. |
| **NSAIDs** (e.g., Indomethacin, [[Aspirin#Aspirin\|Aspirin]]) | Cause salt/water retention and inhibit prostaglandins, which reduces the antihypertensive efficacy of Enalapril. |
| **[[Lithium]]** | Enalapril decreases renal clearance of Lithium, leading to increased serum levels and potential **Lithium toxicity**. |
| **[[Sacubitril]] / Valsartan** (ARNI) | Concurrent use is strictly contraindicated due to an unacceptably high risk of **Angioedema**. A washout period of 36 hours is required when switching therapies. |
| **[[Insulin]]** and **Oral Antidiabetics** | Increased risk of **[[Acute Metabolic Complications of Diabetes Mellitus#Hypoglycemia\|Hypoglycemia]]**. |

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
