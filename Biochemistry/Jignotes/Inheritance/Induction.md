---
status: pending
tags: []
subject: Biochemistry
topic: Inheritance
up: 772
---

# Induction

### Gene Induction and Regulation of Gene Expression

Gene induction is a fundamental mechanism of gene expression regulation wherein the rate of transcription of a specific gene is increased in response to an external stimulus or an intracellular molecule known as an inducer. Organisms alter the expression of genes in response to genetic developmental cues, environmental challenges, or disease.

#### Core Concepts

*   **Inducible gene**: A gene that is expressed only under special circumstances. Its expression increases in response to an activator or inducer, and decreases in response to a repressor.
*   **Inducer**: A compound or stimulus that promotes the activity of a specific gene, leading to a physiological response and the production of an inducible protein.
*   **Gratuitous inducer**: A structurally similar compound that can induce transcription but cannot be metabolized by the induced enzymes. A classic example is IPTG (Isopropyl β-D-1-thiogalactopyranoside), which acts as an inducer for the [[lac operon]] but is not a substrate for its enzymes.
*   **Derepression**: The mechanism by which a repressor is removed or inactivated (often by an inducer binding to it), thereby "turning on" or unblocking the transcription of the previously repressed gene.

#### Constitutive vs. Inducible Genes

| Feature | Constitutive gene (Housekeeping gene) | Inducible gene |
| :--- | :--- | :--- |
| **Definition** | Genes expressed at a constant rate in almost all cells. | Genes whose expression is turned "on" or "off" based on cellular needs. |
| **Regulation** | Rarely subjected to complex regulation. | Highly regulated by inducers and repressors. |
| **Function** | Required for basal cellular function and survival. | Required for adaptation to environmental changes, metabolic shifts, or specific developmental stages. |
| **Examples** | Enzymes of the [[Citric Acid Cycle\|Krebs cycle]] (e.g., [[citric acid cycle]] enzymes). | Enzymes of the lac operon, [[ALA synthase]], glucuronyl transferase. |

#### The Operon Concept (Prokaryotic Gene Induction)
The [[operon]] is a linear array of genes involved in a metabolic pathway that are coordinately regulated as a single unit of expression. The classic model of gene induction is the **lac operon** in *[[Escherichia coli]]*.

*   **Structural genes**: Code for the primary proteins/enzymes (e.g., *Z*, *Y*, and *A* genes in the lac operon code for beta-galactosidase, permease, and acetylase).
*   **Promoter**: The specific DNA sequence where [[Inhibitors of RNA Synthesis|RNA polymerase]] binds to initiate transcription.
*   **Operator**: The regulatory DNA segment where the repressor protein binds to physically block RNA polymerase.
*   **Mechanism of Induction**: In the absence of [[lactose]], the repressor binds the operator, blocking transcription. When lactose (the inducer) is present, it binds to the repressor, changing its conformation so it can no longer bind the operator. This allows RNA polymerase to proceed, turning "on" the expression of the structural genes. 

> [!warning] Diagram Alert
> diagram illustrating the lac operon showing the promoter operator and structural genes in the repressed state versus the induced state bound by lactose

#### Clinical and Biochemical Examples of Gene Induction in Humans

In human medicine and pharmacology, the induction of specific enzymes plays a critical role in disease management and drug interactions.

1.  **Induction of Glucuronyl Transferase**:
    *   *Pathology*: In [[Crigler-Najjar syndrome]] (Type II) and transient [[neonatal jaundice]], there is a functional deficiency of the enzyme [[Bilirubin Metabolism|UDP-glucuronyl transferase]], which is essential for conjugating [[bilirubin]].
    *   *Induction therapy*: The administration of [[phenobarbitone]] (a barbiturate) acts as a powerful inducer of this enzyme, effectively lowering serum unconjugated bilirubin levels and preventing [[Pre-Hepatic Jaundice|kernicterus]].
2.  **Induction of ALA synthase**:
    *   *Pathology*: [[Acute intermittent porphyria]] is a genetic defect in heme biosynthesis. 
    *   *Induction risk*: Drugs like [[barbiturates]] induce the synthesis of [[cytochrome P450]] enzymes, which consumes cellular [[heme]]. This depletion of heme removes its natural feedback repression on ALA synthase (derepression). The resulting massive induction of ALA synthase accelerates the pathway, leading to a toxic accumulation of porphyrin precursors ([[porphobilinogen]] and delta-aminolevulinic acid), precipitating an acute porphyric crisis.
3.  **Induction by [[Glucocorticoids]]**:
    *   Glucocorticoids bind to intracellular receptors, forming a complex that enters the nucleus, binds to a hormone response element (HRE), and acts as an inducer for transcription.
    *   This complex specifically induces the synthesis of amino transferases (transaminases) and tryptophan pyrrolase.
4.  **Induction by [[1,25-Dihydroxycholecalciferol|Calcitriol]] (Vitamin D)**:
    *   The active form of [[Vitamin D]] functions as a steroid hormone. It induces the genetic transcription and synthesis of a specific calcium binding protein in the intestinal mucosa, essential for calcium absorption.

*Mnemonic for Clinically Important Enzyme Inducers:*
**"P-B-G: Phenobarbitone Boosts Glucuronidation"** 
*(Helps remember that Phenobarbitone is the classic inducer used to boost UDP-glucuronyl transferase expression in jaundice).*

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
