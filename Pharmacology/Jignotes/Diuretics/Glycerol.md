---
status: pending
tags: []
subject: Pharmacology
topic: Diuretics
up: 657
---

# Glycerol

**Glycerol** is a potent osmotic agent categorized under the class of [[osmotic diuretics]]. It is utilized primarily in specific emergency settings to acutely reduce fluid volume in targeted body compartments by altering osmotic gradients.

#### Classification and Pharmacological Profile
*   **Drug Class:** Osmotic Diuretics
*   **Route of Administration:** Often administered via the intravenous route (e.g., 10% IV solution) to enter the systemic circulation directly, though oral formulations also exist. 

#### Mechanism of Action
Glycerol works by elevating the osmolarity of the systemic circulation and the glomerular filtrate.
1.  **Systemic Osmotic Gradient:** When introduced into the systemic circulation, it creates a hyperosmolar state.
2.  **Tissue Fluid Shift:** This concentration gradient pulls extracellular water and intracellular water out of specialized tissues (such as the eye and brain) and draws it into the vascular compartment.
3.  **Renal Diuresis:** As an [[osmotic diuretic]], it is freely filtered at the glomerulus but poorly reabsorbed. It remains in the tubular lumen and exerts an opposing osmotic force that prevents water from being reabsorbed, particularly in the [[proximal convoluted tubule]] and the descending limb of the Loop of Henle.
4.  **Net Result:** It induces extracellular volume expansion initially, followed by rapid diuresis, leading to a rapid decrease in intraocular pressure (IOP).

> [!warning] Diagram Alert
> flowchart showing how intravenous glycerol increases plasma osmolarity, draws fluid from the intraocular space into the systemic circulation, and undergoes glomerular filtration to exert osmotic diuresis

#### Therapeutic Indications
| Indication | Rationale |
| :--- | :--- |
| **[[Acute Congestive Glaucoma]]** | Promotes a rapid reduction in intraocular pressure (IOP) via its osmotic activity, drawing fluid out of the anterior chamber of the eye. |
| **[[Cerebral Edema]]** *(Class effect)* | Can be used similarly to other osmotic diuretics to draw water from brain parenchyma to acutely reduce intracranial pressure (ICP). |

#### Adverse Effects
Because osmotic diuretics rapidly shift fluids across membranes, they can cause several side effects related to volume expansion and central nervous system shifts:
*   **Headache**: Due to rapid shifts in cerebral fluid volumes and sudden dehydration of brain tissues.
*   **Nausea** and **[[Vomiting]]**: Very common gastrointestinal and central disturbances.
*   **Extracellular Volume Expansion**: It transiently draws water from cells into the intravascular space. This can potentially exacerbate or precipitate [[Hemodynamic Pulmonary Edema\|pulmonary edema]] or [[Heart failure|congestive heart failure]] before the actual diuretic effect kicks in.

#### Contraindications
*   Strictly contraindicated in conditions where sudden intravascular volume expansion could be dangerous (e.g., severe heart failure, pulmonary edema, or active intracranial bleeding).
*   Use with extreme caution or avoid in established anuria or [[acute renal failure]].

#### Mnemonic for Glycerol's Profile
**"GLYCERIN"**
*   **G**laucoma (Acute congestive glaucoma - primary use)
*   **L**owers Intraocular Pressure (IOP)
*   **Y**uck! (Causes nausea and vomiting)
*   **C**irculation (Enters systemic circulation to act)
*   **E**xtracellular fluid expansion (draws water into vessels)
*   **R**educes fluid via [[Water diuresis and osmotic diuresis#Osmotic Diuresis|Osmotic Diuresis]]
*   **I**ntravenous route (e.g., 10% IV solution)
*   **N**eurological pain (Headache is a prominent side effect)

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
