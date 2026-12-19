---
status: pending
tags: []
subject: Biochemistry
topic: Aliphatic Acid Metabolism
up: 499
---

# Gamma-Aminobutyric Acid

### Synthesis of Gamma-Aminobutyric Acid (GABA)
*   **Substrate:** [[Glutamic acid]] (or glutamate).
*   **Reaction Type:** Decarboxylation.
*   **Enzyme:** L-glutamate decarboxylase (or glutamate decarboxylase).
*   **Coenzyme:** Pyridoxal phosphate (PLP), the active form of [[vitamin B6]].
*   **Primary Site:** Occurs predominantly in the brain tissue.

### Biological Role
*   Gamma-Aminobutyric Acid functions as a major inhibitory neurotransmitter in the [[central nervous system]].
*   It exerts its inhibitory effects by altering transmembrane potential differences (inducing hyperpolarization).

### Catabolism and the GABA Shunt
The degradation pathway of GABA provides an alternative route around a portion of the [[Citric Acid Cycle|TCA cycle]] (Krebs cycle), which is commonly referred to as the GABA shunt.

1.  **Transamination:**
    *   GABA undergoes transamination to form succinate semialdehyde.
    *   **Enzyme:** GABA aminotransferase.
    *   **Coenzyme:** Requires pyridoxal phosphate (PLP).
    *   The amino group is typically transferred to alpha-ketoglutarate, reforming glutamate.
2.  **Oxidation/Reduction:**
    *   **Oxidation (Major Fate):** Succinate semialdehyde is oxidized to succinate by the enzyme succinic semialdehyde dehydrogenase.
    *   **Reduction (Minor Fate):** It can alternatively be reduced to gamma-hydroxybutyrate (also known as 4-hydroxybutyrate) by L-lactate dehydrogenase.
3.  **Entry into Energy Metabolism:**
    *   The succinate produced enters the TCA cycle directly, where it is oxidized to CO2 and H2O for energy production.

> [!warning] Diagram Alert
> flowchart showing the synthesis of GABA from glutamate via glutamate decarboxylase and its subsequent degradation through the GABA shunt to succinate

### Clinical Significance and Metabolic Disorders

#### 1. [[Vitamins (Water Soluble - B Complex, C)|Vitamin B6 Deficiency]]
*   Since L-glutamate decarboxylase strictly requires PLP as a cofactor, a deficiency in vitamin B6 leads to marked underproduction of GABA.
*   **Clinical Presentation:** The lack of this inhibitory neurotransmitter results in neuronal hyperexcitability. Clinically, this presents as convulsions (epileptic seizures), which are particularly severe in infants and children.

#### 2. 4-Hydroxybutyric Aciduria
*   A rare metabolic disorder of GABA catabolism.
*   **Enzyme Defect:** Deficiency of succinic semialdehyde dehydrogenase.
*   **Pathogenesis:** The inability to convert succinate semialdehyde into succinate causes it to be shunted toward the alternative reduction pathway, forming toxic levels of 4-hydroxybutyrate.
*   **Clinical Presentation:** Characterized by the presence of 4-hydroxybutyrate in the urine, plasma, and [[cerebrospinal fluid]] (CSF). Patients present with mild to severe neurologic symptoms. Currently, there is no definitive treatment available.

#### 3. GABA Aminotransferase Defect
*   An extremely rare genetic disorder characterized by a defective GABA aminotransferase enzyme.
*   This impairs the ability to catabolize GABA subsequent to its postsynaptic release in the brain tissue.

### Easy Mnemonic
**Mnemonic for the GABA Pathway: G**lutamate **D**ecarboxylates **G**iving **A**wesome **B**rain **A**ssistance!
*(Glutamate $\rightarrow$ Decarboxylase $\rightarrow$ GABA $\rightarrow$ Brain Assistance / Inhibitory Neurotransmitter)*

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
