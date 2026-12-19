---
status: pending
tags: []
subject: Pharmacology
topic: Diuretics
up: 654
---

# Osmotic Diuretic

### Osmotic Diuretics

Osmotic diuretics are simple, hydrophilic chemical substances that are pharmacologically inert. They are freely filtered through the glomerulus but undergo little or no tubular reabsorption. 

**Examples of Osmotic Diuretics:**
*   **[[Mannitol]]** (Prototype)
*   **[[Glycerol]]** (Glycerin)
*   **Urea**
*   **[[Isosorbide]]**
*(Note: Only Glycerin and Mannitol are currently available in the US.)*

---

### Mechanism of Action

> [!warning] Diagram Alert
> mechanism and sites of action of osmotic diuretics in the nephron showing the proximal convoluted tubule and descending limb of the loop of henle

The primary sites of action for osmotic diuretics are the [[proximal convoluted tubule]] and the descending limb of Henle's loop. 

*   **Tubular Osmotic Effect:** Because these drugs are filtered but not reabsorbed, they remain in the tubular lumen and exert an opposing osmotic force that prevents the reabsorption of water. 
*   **Electrolyte Excretion:** This mechanism leads to [[Water diuresis and osmotic diuresis#Osmotic Diuresis|osmotic diuresis]] (also called aquaresis), resulting in a greater proportion of water loss compared to [[sodium]] loss. However, the excretion of all major cations and anions (Na+, K+, Ca2+, Mg2+, Cl-, HCO3-, PO43-) is enhanced.
*   **Hemodynamic Effects:** Osmotic diuretics extract water from the intracellular compartments, which expands the [[Normal maintenance fluid and electrolyte requirements|extracellular fluid volume]], decreases blood viscosity, and inhibits renin release. 
*   **Medullary Gradient Washout:** The expansion of [[extracellular fluid]] increases renal blood flow. The increased medullary blood flow removes NaCl and urea from the renal medulla, reducing medullary tonicity and diminishing the passive reabsorption of NaCl in the ascending limb.
*   **ADH Antagonism:** They also oppose the action of [[antidiuretic hormone]] (ADH) in the collecting tubule.

---

### Pharmacokinetics

*   **Administration:** Mannitol is not absorbed when administered orally; oral administration causes osmotic diarrhea. To achieve systemic diuretic effects, it must be administered via intravenous infusion (typically as a 10–20% solution). 
*   **Distribution & Excretion:** Mannitol is unable to freely cross cell membranes. It is excreted rapidly by the kidneys with a half-life (t½) of 0.5 to 1.5 hours.

---

### Therapeutic Indications

Osmotic diuretics are **never** used as a primary treatment for chronic [[edema]] or conditions characterized by sodium retention. Their specific clinical applications include:

1.  **Increased Intracranial Pressure & [[Cerebral Edema]]:** Mannitol is a mainstay of treatment for patients with elevated intracranial pressure (e.g., following [[traumatic brain injury]] or [[Stroke and Rheumatic Heart Disease|stroke]]). By raising plasma osmolarity, it encourages the movement of water from the brain parenchyma and [[cerebrospinal fluid]] into the vascular space.
2.  **[[Acute Congestive Glaucoma]]:** Used preoperatively and postoperatively to produce a rapid decrease in intraocular pressure by extracting water from the [[aqueous humor]].
3.  **Impending [[Acute Renal Failure]]:** Used to maintain glomerular filtration rate and urine flow in settings of shock, severe trauma, cardiovascular surgery, or hemolytic transfusion reactions.
4.  **Acute Toxic Ingestions:** Used to maintain high urine flow to dilute nephrotoxic substances and accelerate their excretion.
5.  **Prophylaxis in Chemotherapy:** Prevention of cisplatin-induced nephrotoxicity.
6.  **Dialysis Dysequilibrium Syndrome:** Used to manage osmotic shifts during hemodialysis.

#### Mnemonic for Uses of Mannitol
Remember the word **ABCDE**:
*   **A**cute congestive glaucoma
*   **B**rain edema (Cerebral edema)
*   **C**isplatin toxicity prevention
*   **D**ialysis dysequilibrium
*   **E**xpected (impending) renal failure

---

### Adverse Effects & Toxicity

| Adverse Effect | Underlying Mechanism |
| :--- | :--- |
| **Transient [[Hyponatremia]]** | Extraction of water from cells into the extracellular fluid dilutes serum sodium levels *before* diuresis occurs. |
| **[[Metabolic Acidosis\|Dehydration]] & [[Hypernatremia]]** | Occurs later as massive [[Water diuresis and osmotic diuresis#Water Diuresis\|water diuresis]] progresses, leading to severe free water loss. |
| **Pulmonary Edema** | The rapid expansion of extracellular fluid volume can overload the heart, precipitating left ventricular failure and pulmonary edema in susceptible patients. |
| **Neurological Symptoms** | Headache, nausea, and vomiting commonly occur due to rapid fluid shifts. |

---

### Contraindications

The use of osmotic diuretics is strictly contraindicated in the following scenarios:
*   **Active Cerebral Bleeding:** Shrinkage of the brain can exacerbate intracranial hemorrhage.
*   **Established Anuria / Acute Renal Failure:** If the kidneys cannot filter the drug, massive fluid overload will occur.
*   **[[Heart Failure]] & Pulmonary Edema:** Intravascular volume expansion will severely worsen these conditions.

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
