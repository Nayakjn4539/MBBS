---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacodynamics
up: 37
---

# Receptors Regulating Gene Expression

### Receptors Regulating Gene Expression (Nuclear Receptors)

Receptors that regulate gene expression are a major family of drug targets, collectively known as Nuclear Receptors (NRs) or [[Intracellular Receptors]]. Unlike other receptor families located on the cell surface, these receptors reside within the cell and directly alter the transcription of DNA into RNA. 

#### Key Characteristics
*   **Location:** Found intracellularly, either in the [[Cytoplasm]] or the [[Nucleus]].
*   **Ligands:** Must be highly lipid-soluble (lipophilic) to cross the [[Cell membrane]] (e.g., [[Steroid hormones]], [[Thyroid hormones]], [[Vitamin D]], and lipid-lowering drugs).
*   **Effector Mechanism:** Direct regulation of Gene transcription.
*   **Onset of Action:** Very slow (Minutes to Hours to Days). Because the biological response requires the synthesis of new proteins, there is a distinct lag period before drug effects are observed. 
*   **Duration of Action:** Prolonged. The effects often persist long after the drug concentration in the plasma has fallen to zero, due to the slow turnover of the newly synthesized proteins.

#### Structural Domains of Nuclear Receptors
All Nuclear Receptors are monomeric proteins (typically 50–100 kDa) that share a highly conserved structural design consisting of four main modules:
1. **N-terminal domain:** Contains the Activation function 1 (AF1) site. This region binds to other cell-specific [[Cellular Activation#Transcription Factors|Transcription factors]] independently of the ligand and modifies the regulatory capacity of the receptor.
2. **Core domain (DNA-binding domain):** The most highly conserved region. It contains two Zinc fingers—cysteine-rich loops of amino acids held in conformation by chelated zinc ions. This domain is responsible for recognizing and binding to specific DNA sequences known as Hormone response elements (HREs).
3. **Hinge region:** A highly flexible segment that regulates intracellular trafficking and allows the receptor to fold and dimerize with other receptors.
4. **C-terminal domain (Ligand-binding domain):** Contains the highly specific binding pocket for the drug/hormone and the Activation function 2 (AF2) region. It is responsible for binding the ligand, initiating dimerization, and recruiting Co-activator proteins or Co-repressor proteins.

#### Classification of Nuclear Receptors
Nuclear Receptors are broadly divided into two major classes based on their cellular location and dimerization partners:

| Feature | Class I Nuclear Receptors (Steroid Receptors) | Class II Nuclear Receptors (Non-steroid / Metabolic Sensors) |
| :--- | :--- | :--- |
| **Typical Location (Unliganded)** | Cytoplasm | Nucleus |
| **Inhibitory Protein Binding** | Bound to Heat shock protein 90 (HSP90) | Generally not bound to HSP90 |
| **Dimerization Type** | Form Homodimers (two identical receptors pair up) | Form Heterodimers (usually with the Retinoid X receptor or RXR) |
| **Endogenous Ligands** | [[Glucocorticoids]], [[Mineralocorticoids]], [[Estrogen]], [[Progesterone]], [[Androgens]] | Thyroid hormones, Vitamin D, Retinoic acid, Bile acids, Fatty acids |
| **Xenobiotic / Drug Sensors** | Not typical | Includes Pregnane X receptor (PXR) and Constitutive androstane receptor (CAR) which sense drugs |

#### Mechanism of Action (The Action-Effect Sequence)
The classical pathway of Gene transcription activation (transactivation) by a steroid hormone (e.g., a glucocorticoid) follows a precise sequence:

1. **Cellular Entry:** The highly lipophilic drug diffuses passively across the Cell membrane and enters the Cytoplasm.
2. **Receptor Binding:** The drug binds to the Ligand-binding domain of the specific Nuclear Receptor.
3. **Dissociation of Inhibitory Proteins:** Binding induces a conformational change that causes the dissociation of chaperones like Heat shock protein 90 (HSP90), which normally keep the receptor in an inactive state.
4. **Dimerization:** The exposed dimerization regions allow the receptor to pair up, forming a Receptor dimer.
5. **Nuclear Translocation:** The lipophilic drug-receptor complex translocates through the nuclear pore into the Nucleus.
6. **DNA Binding:** The Zinc fingers of the receptor dimer search the genome and bind tightly to specific Glucocorticoid responsive elements (GREs) or other HREs within the promoter region of target genes.
7. **Gene Expression Modulation:** The complex recruits Co-activator proteins (which promote transcription) or Co-repressor proteins (which inhibit transcription). 
8. **Protein Synthesis:** The resulting [[Types of RNA|Messenger RNA]] (mRNA) is exported to the [[Ribosome]], directing the synthesis of specific proteins that ultimately alter cell function and produce the biological response.

*Note on Transrepression:* In addition to directly activating genes, some nuclear receptors (especially the Glucocorticoid receptor) can inhibit gene expression without directly binding to DNA. Instead, they bind to and sequester other pro-inflammatory transcription factors, such as Activator protein-1 (AP-1) and Nuclear factor kappa B (NF-κB), preventing them from switching on inflammatory genes.

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of action of intracellular glucocorticoid receptors, from steroid entry into the cell, binding to the receptor, dissociation of HSP90, dimerization, nuclear translocation, binding to the hormone response element on DNA, and subsequent mRNA transcription and protein synthesis

#### Clinical Significance: Xenobiotic Sensors and Drug Interactions
A subset of Class II receptors functions as internal "security guards" or metabolic sensors. These include:
*   **Pregnane X receptor (PXR)**
*   **Constitutive androstane receptor (CAR)**

When these receptors bind to foreign substances (Xenobiotics) or certain therapeutic drugs (e.g., Phenobarbital, [[Rifampicin]], [[Carbamazepine]]), they heterodimerize with RXR and upregulate the transcription of genes coding for Drug-metabolizing enzymes (most notably CYP3A4) and efflux transporters like P-glycoprotein. This mechanism is the molecular basis for many pharmacokinetic **drug-drug interactions** where one drug induces the metabolism of another, leading to therapeutic failure.

**Mnemonic to remember the Nuclear Receptor Pathway:**
**Z**inc **F**ingers **H**old **D**NA **T**ightly
*   **Z**inc **F**ingers (DNA binding domain structure)
*   **H**ormone diffuses into cell
*   **D**imerization of receptor
*   **N**uclear translocation
*   **A**ctivation of Transcription
*   **T**ranslation into proteins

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
