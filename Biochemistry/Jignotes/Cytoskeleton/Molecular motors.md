---
status: pending
tags: []
subject: Biochemistry
topic: Cytoskeleton
up: 41
---

### Molecular Motors

Molecular motors (or mechanochemical proteins) are specialized enzymatic protein complexes that convert chemical energy derived from ATP hydrolysis into mechanical energy. They travel along tracks formed by the cytoskeleton to power intracellular transport, cell motility, and [[Mechanism of Skeletal Muscle Contraction|muscle contraction]]. 

There are three major superfamilies of molecular motors:
1. **Kinesin** (Microtubule-based)
2. **Dynein** (Microtubule-based)
3. **[[Myosin]]** (Actin-based)

---

### Microtubule-Based Motors

These motors utilize [[microtubules]] (composed of alpha-tubulin and beta-tubulin) as tracks for movement. They are essential for the directed transport of intracellular cargo.

#### 1. Kinesin
*   **Directionality:** Moves towards the **plus (+) end** of microtubules (away from the [[nucleus]] towards the cell periphery). This is known as **anterograde transport**.
*   **Structure:** Possesses a motor domain core that is structurally similar to myosin but smaller. Generates motion through conformational changes triggered by ATP binding and ATP hydrolysis.
*   **Function:** Transports intracellular "cargo," which includes synaptic vesicles, organelles, [[chromosomes]], mRNA, and various [[Protein|proteins]].

#### 2. Dynein
*   **Directionality:** Moves towards the **minus (-) end** of microtubules (from the cell periphery towards the nucleus/cell center). This is known as **retrograde transport**.
*   **Structure:** Structurally more complex than kinesin or myosin. Movement involves an AAA motif (ATPase Associated with diverse cellular Activities) and is **load-dependent** (the heavier the cargo, the shorter the individual steps).
*   **Classification & Function:**
    *   *Cytoplasmic dynein:* Retrograde transport of organelles and vesicles along axons (axonal flow).
    *   *Axonemal dynein:* Powers the beating of cilia and [[flagella]] (e.g., in spermatozoa and respiratory epithelium).

> **Mnemonic for Direction of Microtubule Motors:**
> **K**inesin **K**icks out (Anterograde / Plus end)
> **D**ynein **D**rags in (Retrograde / Minus end)

> [!warning] Diagram Alert
> A cellular diagram showing a microtubule with Kinesin moving cargo towards the plus end at the cell periphery, and Dynein moving cargo towards the minus end near the nucleus.

---

### Actin-Based Motors

These motors utilize actin filaments ([[microfilaments]]) as their structural tracks.

#### 1. Myosin
*   **Mechanism:** Myosin motor domains exhibit ATPase activity. The transition between [[Adenosine Triphosphate|ATP]], [[Adenosine Diphosphate\|ADP]], and empty states causes conformational changes in the myosin head, creating a "power stroke" that pulls the actin filament.
*   **Conventional Myosin (Myosin II):** 
    *   Forms thick filaments in skeletal muscle, [[cardiac muscle]], and smooth muscle.
    *   Responsible for muscle contraction via the sliding filament mechanism.
*   **Unconventional Myosins (Myosin I and Myosin VI):**
    *   **Myosin I:** A low-molecular-mass motor protein containing a basic tail rich in glycine, proline, and alanine (GPA domain) and an SH3 domain. It associates with [[phospholipids]] in [[Cell Membrane|cell membranes]]. Involved in membrane-membrane interactions, transport of Golgi-derived vesicles, and functions in the brush border of the small intestine.
    *   **Myosin VI:** An unusual dimeric myosin with a coiled tail that can move in *either direction* along actin filaments. 

---

### Comparison of Molecular Motors

| Feature | Kinesin | Dynein | Myosin |
| :--- | :--- | :--- | :--- |
| **Cytoskeletal Track** | Microtubules | Microtubules | Actin filaments |
| **Direction of Movement** | Anterograde (+ end) | Retrograde (- end) | Varies (mostly + end; Myosin VI bidirectional/minus end) |
| **Energy Source** | ATP | ATP | ATP |
| **Major Functions** | Vesicle transport, [[axonal transport]] | Vesicle transport, ciliary movement, flagellar movement | Muscle contraction, membrane trafficking, cell shape |

---

### Clinical Significance and Pathologies

Defects in molecular motors or their associated cytoskeletal tracks lead to severe human diseases.

*   **Kartagener's Syndrome / Primary Ciliary Dyskinesia:**
    *   **Defect:** Absence or mutation of axonemal dynein in cilia and flagella.
    *   **Clinical Presentation:** Immotile cilia lead to chronic respiratory tract infections (due to failure of mucociliary clearance), male infertility (due to immotile spermatozoa), and often situs inversus.
*   **Familial Hypertrophic Cardiomyopathy:**
    *   **Defect:** Mutations in the gene encoding the beta-myosin heavy chain (or other contractile proteins like cardiac troponin).
    *   **Clinical Presentation:** Enlargement/thickening of the left ventricle, [[cardiac arrhythmias]], and risk of [[sudden cardiac death]] (often in young athletes).
*   **[[Hearing Loss]] (Deafness):**
    *   **Defect:** Mutations in Myosin VI or other unconventional myosins.
    *   **Clinical Presentation:** Defective movement and structural integrity of the stereocilia (hair cells) in the [[inner ear]], leading to [[sensorineural hearing loss]].
*   **[[Dilated Cardiomyopathy]]:**
    *   **Defect:** Can be caused by mutations in cytoskeletal proteins, including [[actin]] and specific myosin isoforms.
    *   **Clinical Presentation:** Enlarged, weakened cardiac chambers leading to [[Heart failure|congestive heart failure]].

> [!warning] Diagram Alert
> Flowchart linking the three molecular motors (Kinesin, Dynein, Myosin) to their respective clinical disorders (e.g., Dynein -> Kartagener's, Myosin -> Hypertrophic cardiomyopathy/Deafness).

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
