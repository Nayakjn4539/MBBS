---
status: pending
tags: []
subject: Biochemistry
topic: Donnan Membrane Equilibrium
up: 23
---

# Osmotic pressure effects

### Osmotic Pressure Effects in Donnan Membrane Equilibrium

The Gibbs-Donnan effect (or Donnan membrane equilibrium) describes the unequal distribution of diffusible ions across a semipermeable membrane when a non-diffusible, charged particle (such as a [[Protein|protein]]) is present on one side. This phenomenon exerts a profound effect on the [[osmotic pressure]] and fluid distribution across biological membranes in the human body.

#### Mechanism of Osmotic Imbalance
When a non-diffusible anion like plasma protein (Prâ») is confined to one compartment (e.g., [[Blood|blood plasma]]), it influences the diffusion of other permeable ions (like Naâº and Clâ»).

*   **Attraction of Cations:** The negatively charged proteins attract and hold back oppositely charged diffusible cations (like Naâº) to maintain electrical neutrality.
*   **Repulsion of Anions:** The proteins repel similarly charged diffusible anions (like Clâ»), driving them into the opposite compartment (e.g., [[Chemical acid-base buffer systems|interstitial fluid]]).
*   **Net Solute Increase:** Even though the products of the diffusible ions equilibrate ([Naâº] Ã— [Clâ»] in Plasma = [Naâº] Ã— [Clâ»] in Interstitium), the **total number of particles (ions)** is always greater on the side containing the non-diffusible proteins.
*   **Osmotic Pull:** Because osmotic pressure depends purely on the *number* of solute particles, this extra concentration of solutes on the protein side creates an osmotic gradient that strongly pulls water into that compartment.

> [!warning] Diagram Alert
> A compartmental diagram showing a semipermeable membrane separating plasma (with Pr-, Na+, Cl-) and interstitial fluid (Na+, Cl-), illustrating the higher total ion concentration on the plasma side driving water influx

#### Physiological and Clinical Significance

The osmotic effects of the Donnan membrane equilibrium play a fundamental role in maintaining normal physiology and explaining various pathological conditions:

**1. Maintenance of Blood Volume and Colloid Osmotic Pressure**
The higher concentration of ions held in the blood plasma by [[plasma proteins]] (primarily [[albumin]]) generates the colloid osmotic pressure (or oncotic pressure). This pressure counteracts the outward hydrostatic [[blood pressure]] at the capillary bed, ensuring water is retained within the vascular compartment and preventing fluid loss into the tissues.

**2. Fluid Compartment Ion Distribution**
Because of the Donnan effect, the ionic composition differs slightly between the blood plasma and the interstitial fluid (or [[lymph]]) despite free permeability for small ions:

| Ion Type | Blood Plasma | Interstitial Fluid |
| :--- | :--- | :--- |
| **Cations (Naâº, Kâº)** | Higher | Lower |
| **Anions (Clâ», HCOâ‚ƒâ»)** | Lower | Higher |
| **Non-diffusible (Proteins)** | High | Very Low |

**3. Pathogenesis of Edema**
In conditions associated with hypoalbuminemia (such as[[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]], [[Primary Biliary Cirrhosis|liver cirrhosis]], or protein-calorie malnutrition/[[Kwashiorkor]]), the loss of non-diffusible proteins reduces the [[Donnan effect]]. Consequently, fewer Naâº ions are held in the vascular compartment, drastically dropping the colloid osmotic pressure. Without this osmotic pull, fluid escapes into the extracellular space, causing severe [[edema]].

**4. Erythrocyte Chloride Shift and Cell Hydration**
The Donnan effect contributes to the [[chloride shift]] (Hamburger phenomenon) seen in red blood cells. The non-diffusible intracellular proteins (like [[hemoglobin]]) retain Hâº ions and cause the internal pH of the erythrocyte to be slightly lower than plasma, directly impacting the distribution of chloride and bicarbonate ions.

**5. Resting Membrane Potential**
The uneven distribution of Naâº, Kâº, and Clâ» driven by large intracellular polyanions (proteins, [[nucleic acids]]) helps establish the transmembrane electrical potential (resting membrane potential) critical for nerve conduction and [[Mechanism of Skeletal Muscle Contraction|muscle contraction]].

#### Mnemonic for Donnan Osmotic Effects
To easily remember the role of proteins in this equilibrium, use the **4 P's**:
**P**roteins **P**ull **P**ositives (cations) & **P**roduce **P**ressure.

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
