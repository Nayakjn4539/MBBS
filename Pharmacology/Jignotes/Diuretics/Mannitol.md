---
status: pending
tags: []
subject: Pharmacology
topic: Diuretics
up: 655
---

# Mannitol

### **Mannitol ([[Osmotic Diuretics]])**

Mannitol is a pharmacologically inert substance and the prototypical [[osmotic diuretic]] used in clinical practice. Because it is not absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], it must be administered via intravenous infusion (commonly as a 10-20% solution) for systemic effects; if given orally, it simply causes osmotic diarrhea. It is never used for the treatment of chronic edema or as a primary natriuretic. 

> [!warning] Diagram Alert
> Diagram of a nephron highlighting the proximal tubule and descending limb of the Loop of Henle, illustrating the retention of water inside the tubular lumen by the osmotic pull of Mannitol

#### **Mechanism of Action**
The diuretic effect of Mannitol depends entirely on its osmotic properties within the renal tubules and the extracellular fluid.
*   **Filtration & Reabsorption:** Mannitol is freely filtered at the glomerulus but is not reabsorbed by the renal tubules. 
*   **Site of Action:** It remains in the tubular lumen, exerting an opposing osmotic force that primarily prevents water from being reabsorbed in the proximal tubule and the descending limb of Henle's loop.
*   **Aquaretic Effect:** By holding water within the lumen, it causes massive [[Water diuresis and osmotic diuresis#Water Diuresis|water diuresis]] and is therefore frequently referred to as an aquaretic. While some sodium is lost, a much greater proportion of water is excreted compared to sodium. 
*   **ADH Antagonism:** It opposes the action of [[antidiuretic hormone]] (ADH) in the collecting tubule, further preventing water reabsorption.
*   **Systemic Osmotic Effect:** Because Mannitol cannot freely cross cell membranes, its presence in the extracellular space draws water out of cells, leading to significant extracellular volume expansion.
*   **Renal Blood Flow:** It increases renal blood flow, which subsequently washes out the corticomedullary osmotic gradient and inhibits the kidney's ability to concentrate urine.

#### **Clinical Indications**
To remember the primary uses of Mannitol, use the following simple mnemonic:

> **Mnemonic: ABCDE**
> *   **A** - **[[Acute congestive glaucoma]]**: Decreases intraocular pressure by drawing water from the aqueous humour.
> *   **B** - **Brain edema** (**[[Cerebral edema]]**): Reduces intracranial pressure in conditions like [[traumatic brain injury]] or [[Stroke and Rheumatic Heart Disease|stroke]] by encouraging the movement of water from the brain parenchyma and [[cerebrospinal fluid]].
> *   **C** - **Clearance of toxins**: Used to maintain urine flow and dilute toxins in the urine.
> *   **D** - **Dialysis dysequilibrium**: Used to manage osmotic shifts that occur during hemodialysis.
> *   **E** - **Expected (impending) [[acute renal failure]]**: Maintains glomerular filtration rate and urine flow in impending renal failure secondary to [[shock]], severe trauma, cardiac surgery, or hemolytic reactions.

#### **Adverse Effects & Contraindications**
The therapeutic use of Mannitol is closely tied to its fluid-shifting mechanics, which can provoke severe complications in susceptible patients. 

*   **Extracellular Volume Expansion:** The initial drawing of water from the intracellular to the extracellular compartment rapidly expands [[Blood Volume Measurement|blood volume]]. 
*   **Pulmonary Edema & Congestive Heart Failure:** Because of the sudden increase in intravascular volume, Mannitol is strictly contraindicated in patients with pulmonary edema or established [[heart failure]], as it can precipitate or drastically worsen fluid overload in the lungs. 
*   **Established Renal Failure:** While it is useful for *impending* renal failure, it is contraindicated in *existing* or established renal failure (anuria) because the inability to excrete the drug leads to dangerous systemic accumulation and massive fluid shifts.

### **Summary of Key Features**

| Feature | Description |
| :--- | :--- |
| **Class** | Osmotic diuretic / Aquaretic |
| **Primary Target Sites** | Proximal tubule, Descending limb of Henle's loop |
| **Route of Administration** | Intravenous infusion (bolus or continuous) |
| **Key Uses** | Decreasing intracranial pressure, decreasing intraocular pressure, preventing impending acute renal failure |
| **Absolute Contraindications** | Existing renal failure, pulmonary edema, congestive heart failure |

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
