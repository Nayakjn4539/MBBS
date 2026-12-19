---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 126
---

# Diphtheriae toxin

### **Overview of [[Diphtheriae toxin|Diphtheria Toxin]]**
Diphtheria toxin is a highly potent, heat-labile exotoxin responsible for the local and systemic manifestations of [[diphtheria]]. It is primarily produced by toxigenic strains of [[Corynebacterium diphtheriae]], and occasionally by Corynebacterium ulcerans and Corynebacterium pseudotuberculosis. 

### **Structure and Properties**
The toxin is a polypeptide synthesized as a single precursor molecule with a molecular weight of approximately 62,000 Da (or ~58.7 kDa). It consists of two functionally distinct fragments held together by a disulfide bond:
*   **Fragment A (Active subunit):** Weighs approximately 21,500–24,000 Da. It contains the enzymatic activity responsible for toxicity.
*   **Fragment B (Binding subunit):** Weighs approximately 37,200–38,000 Da. It is responsible for binding the toxin to specific host cell receptors and mediating the entry of Fragment A into the cell.

**Key properties:**
*   **Potency:** It is extremely potent; a dose as small as 0.0001 mg can be lethal to a 250 g guinea pig.
*   **Cellular susceptibility:** All human cells are susceptible to the toxin, except [[Red Cells|erythrocytes]] (RBCs) which lack the required surface receptors.

### **Genetics and Regulation**
The production of diphtheria toxin is strictly dependent on specific genetic and environmental factors:
*   **Lysogenic conversion:** The structural gene for the toxin, known as the tox gene, is not a bacterial gene. It is carried by a temperate bacteriophage called beta-corynephage. Only bacterial strains that are lysogenized by this phage are toxigenic and virulent.
*   **Iron Regulation:** The expression of the tox gene is heavily regulated by environmental iron concentrations. 
    *   **High iron levels:** Repress toxin production.
    *   **Low iron levels:** Induce maximal toxin secretion (iron levels fall below a specific threshold).

### **Mechanism of Action**
The pathogenesis of diphtheria is primarily toxin-mediated. The steps of cellular intoxication are as follows:
1.  **Binding:** Fragment B binds to specific receptors on the host cell membrane, identified as heparin-binding epidermal growth factor precursor (HB-EGF precursor).
2.  **Internalization:** The toxin is internalized into the cell via receptor-mediated [[endocytosis]].
3.  **Translocation:** Inside the acidic endosome, Fragment A separates from Fragment B and translocates into the [[cytosol]].
4.  **Enzymatic Activity:** Fragment A catalyzes the transfer of an ADP-ribosyl group from nicotinamide adenine dinucleotide (NAD+) to the eukaryotic elongation factor-2 (EF-2).
5.  **Cell Death:** The ADP-ribosylation inactivates EF-2, completely halting eukaryotic protein synthesis, ultimately resulting in cell necrosis and death.

> [!warning] Diagram Alert
> mechanism of action of diphtheria toxin showing Fragment B binding to the HB-EGF receptor, internalization, and Fragment A inhibiting EF-2 via ADP-ribosylation

### **Pathogenesis and Clinical Effects**
The toxin exerts both local and systemic effects:
*   **Local effects:** Leads to epithelial cell necrosis and the formation of a characteristic thick, grayish pseudomembrane over the throat, tonsils, or respiratory tract. This can cause fatal airway obstruction (asphyxia).
*   **Systemic effects:** The toxin is absorbed into the bloodstream, where it disseminates and targets highly sensitive organs.

> **Mnemonic for Highly Sensitive Organs to Diphtheria Toxin:**
> **MAN**
> *   **M** – Myocardium (Causes severe [[myocarditis]], conduction defects, arrhythmias, and circulatory failure—the most common cause of death).
> *   **A** – Adrenals.
> *   **N** – Nerves (Causes polyneuropathy, demyelination, cranial nerve neuritis, and paralysis of palatine/oculomotor/respiratory muscles).

### **Diphtheria Toxoid and Vaccination**
Diphtheria toxin can be converted into a harmless but highly antigenic form called diphtheria toxoid.
*   **Preparation:** The toxin is converted to toxoid by incubation with 0.2–0.4% formalin, maintaining an acidic pH, or by prolonged storage/heat (37°C for 4–6 weeks).
*   **Vaccine Strain:** The Park Williams 8 strain is universally used for commercial toxin production due to its high yield.
*   **Measurement:** The toxoid/toxin concentration is expressed in Lf units (Loeffler's flocculating unit), defined as the amount of toxin that flocculates most rapidly with one unit of antitoxin.
*   **Usage:** Included in the routine [[DPT vaccine]] (or DTaP/Td) for active immunization.

### **Toxigenicity Tests (Laboratory Diagnosis)**
Since morphological identification is insufficient to confirm virulence, demonstrating toxin production is mandatory for definitive diagnosis. 

| Test Category | Specific Tests | Details & Principles |
| :--- | :--- | :--- |
| **In Vivo Tests** | Guinea pig inoculation | Obsolete in most modern labs. Subcutaneous or intracutaneous injection into guinea pigs leads to death/necrosis in unprotected animals. |
| **In Vitro Tests** | Elek's gel precipitation test | An immunodiffusion test. A filter paper strip impregnated with diphtheria antitoxin is placed on an agar plate, and the test strain is streaked perpendicular to it. Arrowhead-shaped precipitin lines form if the strain produces toxin. |
| | **Tissue Culture Test** | Demonstrates the cytopathic effect of the toxin on cell lines. |
| | **Enzyme Immunoassays** | [[Enzyme-Linked Immunosorbent Assay\|ELISA]] or Immunochromatographic test (ICT) to directly detect the toxin antigen. |
| | **Molecular Methods** | [[Molecular Diagnostics\|Polymerase chain reaction]] (PCR) to detect the presence of the tox gene. |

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
