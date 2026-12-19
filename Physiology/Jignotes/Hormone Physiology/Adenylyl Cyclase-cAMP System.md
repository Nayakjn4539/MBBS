---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 823
---

# Adenylyl Cyclase-cAMP System

The adenylyl cyclase-cAMP system is a major intracellular second messenger system utilized by many water-soluble Functional Organization Of The Human Body And Control Of Internal Environment (peptides, proteins, and catecholamines) that cannot cross the target cell membrane. This signaling cascade amplifies the initial hormonal signal, translating it into widespread cellular responses such as altered metabolism, varied ion transport, or changes in gene expression.

#### Components of the System
*   **First Messenger**: The circulating Functional Organization Of The Human Body And Control Of Internal Environment that binds to the cell surface.
*   **G Protein-Coupled Receptor (GPCR)**: A seven-transmembrane domain receptor protein located on the [[plasma membrane]].
*   **[[G Proteins]]**: Heterotrimeric guanosine triphosphate (GTP)-binding proteins. They function as molecular switches and exist in two main forms relevant to this pathway:
    *   **Stimulatory G protein ($G_s$)**: Activates the pathway.
    *   **Inhibitory G protein ($G_i$)**: Represses the pathway.
*   **Adenylyl Cyclase**: A membrane-bound effector enzyme that catalyzes the conversion of [[adenosine triphosphate]] (ATP) into the active second messenger.
*   **Cyclic Adenosine Monophosphate (cAMP)**: The second messenger molecule.
*   **[[Protein Kinase|Protein Kinase A]] (PKA)**: Also known as cAMP-dependent protein kinase, it consists of regulatory and catalytic subunits and is the primary target activated by cAMP.
*   **Phosphodiesterase (PDE)**: An intracellular [[Enzyme|enzyme]] responsible for degrading cAMP and terminating the signal.

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step activation of the Adenylyl Cyclase-cAMP pathway, starting from hormone binding at the GPCR, G-protein activation, Adenylyl Cyclase conversion of ATP to cAMP, and subsequent activation of Protein Kinase A leading to cellular responses.

#### Mechanism of Action
The intracellular cascade follows a highly amplified sequence of biochemical events:

1.  **Hormone Binding**: The hormone binds to its specific G protein-coupled receptor on the exterior of the target cell.
2.  **G-Protein Activation**: Binding induces a conformational change in the receptor, prompting the associated G protein to exchange bound guanosine diphosphate (GDP) for guanosine triphosphate (GTP). 
3.  **Enzyme Activation**: The activated $\alpha$-subunit of the stimulatory G protein ($G_s$) dissociates from the $\beta\gamma$-dimer and slides along the inner leaflet of the [[cell membrane]] to activate adenylyl cyclase.
4.  **cAMP Generation**: Activated adenylyl cyclase rapidly converts intracellular ATP into thousands of molecules of **[[Adenylyl Cyclase-cAMP System\|cAMP]]**, massively amplifying the signal.
5.  **PKA Activation**: cAMP binds to the regulatory subunits of protein kinase A (PKA). This binding alters their conformation, releasing and activating the catalytic subunits of PKA.
6.  **Phosphorylation Cascade**: The free catalytic subunits of PKA act as serine/threonine kinases, transferring phosphate groups from ATP to specific target [[Protein|proteins]] (e.g., enzymes, ion channels). 
    *   *Cytoplasmic Effects*: Phosphorylation alters the activity of existing enzymes (turning them "on" or "off"), modifying cellular metabolism (e.g., [[glycogenolysis]] via [[glucagon]] or [[epinephrine]]).
    *   *Nuclear Effects*: Catalytic subunits of PKA can translocate into the [[nucleus]] and phosphorylate **cAMP response element-binding protein (CREB)**. Phosphorylated CREB recruits CREB-binding protein (CBP) to bind to specific DNA sequences (cAMP response elements), stimulating the [[transcription]] of specific target genes.

#### Termination of the Signal
The cAMP signaling pathway must be tightly regulated and swiftly terminated to prevent constant cellular activation:
*   **Action of Phosphodiesterase**: Intracellular phosphodiesterase (PDE) enzymes continuously degrade cAMP into inactive **5'-AMP**. 
    *   *Clinical Correlation*: [[Methylxanthines]], such as caffeine and theophylline, inhibit phosphodiesterase. This prevents the breakdown of cAMP, artificially prolonging the stimulatory effects of hormones like epinephrine.
*   **Action of Phosphatases**: Protein phosphatases quickly remove the phosphate groups previously added by PKA, returning target proteins to their baseline state.
*   **Receptor Desensitization**: Prolonged exposure to the hormone can lead to [[receptor down-regulation]] or uncoupling of the GPCR from its G protein.

#### Hormones Utilizing the cAMP Pathway

| Hormone Action | Associated Hormones / Receptors |
| :--- | :--- |
| **Stimulate cAMP production ($G_s$ coupled)** | [[Growth hormone-releasing hormone]] (GHRH)<br>[[Corticotropin-releasing hormone]] (CRH)<br>[[Follicle-stimulating hormone]] (FSH)<br>[[Luteinizing hormone]] (LH)<br>[[Antidiuretic hormone]] (ADH) - via $V_2$ receptors<br>[[Norepinephrine]] / Epinephrine - via $\beta_1$, $\beta_2$, $\beta_3$ receptors<br>Glucagon<br>[[Histamine]] - via $H_2$ receptors<br>[[Parathyroid hormone]] (PTH) |
| **Inhibit cAMP production ($G_i$ coupled)** | [[Somatostatin]]<br>Norepinephrine / Epinephrine - via $\alpha_2$ receptors<br>[[Dopamine Precursor - Levodopa\|Dopamine]] - via $D_2$ receptors |

> **Mnemonic for major hormones using cAMP**: 
> **FLAT ChAMP** 
> **F**SH, **L**H, **A**CTH, **T**SH, **C**RH, **h**CG, **A**DH ($V_2$ receptor), **M**SH, **P**TH (along with Glucagon and $\beta$-adrenergic stimuli).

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
