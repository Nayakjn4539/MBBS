---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 1013
---

# Mitochondrial Myopathies

### Pathogenesis and Molecular Basis

Mitochondrial myopathies are a subset of mitochondrial disorders that primarily affect the skeletal muscle due to its high metabolic demand and dependence on [[Oxidative Phosphorylation|oxidative phosphorylation]]. 

*   **Genetic Defect:** The core defect lies within the [[mitochondrial DNA]] (mtDNA).
*   **Protein Coding:** Normally, mtDNA codes for 13 of the 90 proteins that make up the respiratory chain. Additionally, 2 code for ribosomal RNAs, while the remaining genes code for [[Enzyme|enzymes]] of the oxidative phosphorylation pathway.
*   **Target Organs:** Because these mutations impair cellular energy (ATP) production, the disorders characteristically affect organs highly dependent on oxidative metabolism, specifically the [[Central Nervous System|CNS]], skeletal muscle, [[cardiac muscle]], liver, and [[kidney]].
*   **Muscle Fiber Susceptibility:** In the skeletal muscle, Type I fibres (slow-twitch, red muscle) are particularly rich in [[mitochondria]] and oxidative enzymes, giving them a great capacity for long, sustained contraction without fatigue. Consequently, these fibers are highly vulnerable to mitochondrial dysfunction compared to Type II fibres (fast-twitch, white muscle), which are poor in mitochondria and rely more on anaerobic glycolysis.

### Genetics and Inheritance

Mitochondrial disorders exhibit unique genetic features that do not follow classic Mendelian rules:

*   **Maternal Inheritance:** These diseases exhibit exclusive maternal inheritance. Since the ovum contributes virtually all the cytoplasm (and thus all mitochondria) to the zygote, an affected mother transmits the mutation to *all* her offspring (both sons and daughters), whereas an affected father does not transmit the disease to any of his children.
*   **Heteroplasmy:** This refers to the coexistence of both mutated and normal mitochondrial DNA within the same cell or tissue. The proportion of mutated mitochondria varies widely among different tissues and even among different siblings, leading to highly variable clinical expression and disease severity.

> [!warning] Diagram Alert
> flowchart showing maternal inheritance pattern of mitochondrial DNA passing from an affected mother to all her children, but an affected male passing the trait to none of his children

### Specific Mitochondrial Disorders with Muscle/Nerve Involvement

Several well-defined clinical syndromes represent mitochondrial disorders that can affect the peripheral nerves, skeletal muscles, and CNS:

| Syndrome | Key Clinical Features |
| :--- | :--- |
| **MELAS** | Mitochondrial encephalopathy, lactic acidosis, and stroke-like episodes. |
| **CPEO** | Chronic progressive external ophthalmoplegia. Features severe weakness of extraocular muscles. |
| **NARP syndrome** | Neurogenic ataxia and retinitis pigmentosa. |
| **Leigh syndrome** | Subacute necrotizing encephalomyelopathy. |
| **[[Leber hereditary optic neuropathy]]** | Prototype of mitochondrial disorders. Features bilateral loss of central vision, cardiac conduction defects, and neurological aberrations. |

> **Mnemonic to remember key Mitochondrial Disorders:**
> **M**y **C**ells **N**eed **L**ots of **L**ight!
> *   **M**ELAS
> *   **C**PEO
> *   **N**ARP
> *   **L**eigh syndrome
> *   **L**HON (Leber hereditary optic neuropathy)

### Diagnostic Morphology (External Information)

*Please note: The following specific morphological details traditionally tested in exams regarding mitochondrial myopathies (such as "ragged red fibers" and "parking lot inclusions") are not from the provided sources and represent external medical knowledge. You may want to independently verify this information.*

*   **Light Microscopy:** The pathological hallmark of mitochondrial myopathy is the presence of **Ragged Red Fibers** (RRF). When stained with a modified Gomori trichrome stain, the abnormal proliferation and accumulation of defective mitochondria under the sarcolemma appear as an irregular, red, ragged contour.
*   **Electron Microscopy:** Ultrastructural examination reveals mitochondria that are abnormally shaped, increased in number, and contain characteristic **parking lot inclusions** (crystalloid structures) within their cristae. 
*   **Histochemistry:** Staining for enzymes such as Cytochrome C Oxidase (COX) often shows COX-negative fibers (representing mitochondria lacking functional respiratory chain enzymes).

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
