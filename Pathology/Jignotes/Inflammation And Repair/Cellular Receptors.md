---
status: pending
tags: []
subject: Pathology
topic: Inflammation And Repair
up: 34
---

# Cellular Receptors

### Cellular Receptors in Inflammation and Repair

### Overview of Cellular Receptors
During the process of [[inflammation]], host cells utilize specific cellular receptors to detect the presence of invading microbes or tissue damage. These receptors are primarily expressed on sentinel cells like [[macrophages]], [[dendritic cells]], and mast cells, as well as on various epithelial cells.

They generally recognize two main classes of molecules:
*   **Pathogen-associated molecular patterns (PAMPs):** Molecular motifs commonly shared by microbes.
*   **Damage-associated molecular patterns (DAMPs):** Endogenous molecules normally confined within healthy cells but released from damaged or necrotic cells.

> [!warning] Diagram Alert
> Classification and cellular localization of pattern recognition receptors including plasma membrane, endosomal, and cytosolic receptors

### 1. Toll-Like Receptors (TLRs)
Toll-like receptors are the most well-characterized class of pattern recognition receptors. 
*   **Location:** Found in both the [[plasma membrane]] (for detecting extracellular microbes) and endosomes (for ingested microbes). 
*   **Function:** Mammals possess 10 expressed TLR genes, each recognizing a distinct set of microbial patterns. For example, CD14 (a specific TLR found on macrophages) recognizes lipopolysaccharide (LPS) found on the outer membrane of Gram-negative bacteria.
*   **Signaling Pathways:** TLR activation triggers common downstream signaling cascades:
    1.  **NF-κB activation:** A nuclear transcription factor that stimulates the synthesis and secretion of [[Cytokines|cytokines]] and the expression of adhesion molecules, which are critical for leukocyte recruitment and activation.
    2.  **Interferon regulatory factors (IRFs) activation:** Stimulates the production of antiviral cytokines, particularly type I interferons.
*   **Pathology Correlation:** Inherited loss-of-function mutations affecting TLRs or their signaling pathways lead to rare but serious immunodeficiency syndromes.

### 2. NOD-Like Receptors (NLRs) and the Inflammasome
NOD-like receptors are a family of cytosolic receptors that detect a wide array of danger signals.
*   **Ligands:** They recognize products of dead cells (e.g., [[Uric Acid Synthesis Inhibitors|uric acid]], extracellular [[adenosine triphosphate]]), loss of intracellular potassium ions (K+ efflux), and certain microbial products. 
*   **The Inflammasome:** Several NLRs (like NLRP-3) signal by forming a multiprotein cytosolic complex known as the inflammasome.
*   **Mechanism of Action:** The inflammasome activates the enzyme caspase-1. Active caspase-1 cleaves the inactive precursor of Interleukin-1 (pro-IL-1) into its biologically active form, IL-1, a potent mediator of acute inflammation that recruits leukocytes and induces fever.
*   **Pathology Correlation:** 
    *   *Autoinflammatory syndromes:* Caused by gain-of-function mutations in NLR genes, characterized by spontaneous IL-1 production and periodic fever. These are treated effectively with IL-1 antagonists.
    *   The inflammasome is also implicated in inflammatory reactions seen in gout (response to urate crystals), [[atherosclerosis]] (response to cholesterol crystals), and [[Alzheimer's Disease|Alzheimer disease]] (response to amyloid deposits).

> [!warning] Diagram Alert
> Mechanism of inflammasome activation showing signal recognition, NLRP3 complex formation, caspase-1 activation, and IL-1 beta secretion

### 3. Phagocytic Receptors
Once leukocytes are recruited to the site of inflammation, they must recognize and attach to the offending agents to engulf them. 
*   **Mannose receptors:** A type of lectin that binds terminal mannose and fucose residues on microbial [[glycoproteins]] and [[glycolipids]]. Mammalian cells possess terminal sialic acid or N-acetylgalactosamine instead, ensuring the receptor differentiates self from non-self.
*   **Scavenger receptors:** Originally defined by their ability to bind modified or oxidized [[Low-Density Lipoproteins|low-density lipoprotein]] (LDL) particles, these receptors also bind a variety of microbes.
*   **Macrophage integrins:** Receptors such as MAC-1 (CD11b/CD18) directly assist in binding microbes for phagocytosis.
*   **Opsonin receptors:** Phagocytosis efficiency is exponentially increased when microbes are coated with opsonins. Phagocytes express high-affinity receptors for the major opsonins:
    *   IgG antibodies (via Fc receptors).
    *   C3b (a breakdown product of the [[complement system]]).
    *   Plasma lectins like mannose-binding lectin and collectins.

> **Mnemonic for Phagocytic Receptors:** 
> **S**ome **M**acrophages **I**ngest **O**bjects
> **S**cavenger receptors
> **M**annose receptors
> **I**ntegrins (MAC-1)
> **O**psonin receptors

### 4. G-Protein Coupled Receptors (GPCRs)
*   **Function:** Broadly expressed on leukocytes to detect short bacterial peptides (e.g., N-formylmethionyl peptides) and chemical mediators like [[chemokines]] and lipid mediators.
*   **Response:** Ligation of these receptors induces leukocyte migration (chemotaxis) and activation, driving the cellular phase of acute inflammation and amplifying the immune response.

### Summary of Cellular Receptors in Inflammation

| Receptor Class | Primary Location | Primary Ligands (Examples) | Key Functional Outcome |
| :--- | :--- | :--- | :--- |
| **Toll-like receptors (TLRs)** | Plasma membrane, Endosomes | Microbial LPS, viral RNA/DNA | Activation of NF-κB and IRFs; cytokine production |
| **NOD-like receptors (NLRs)** | Cytosol | Uric acid, ATP, K+ efflux, bacterial products | Formation of inflammasome; activation of caspase-1 and IL-1 |
| **Mannose receptors** | Plasma membrane of phagocytes | Terminal mannose/fucose on microbes | Recognition and [[Phagocytosis\|phagocytosis]] of microbes |
| **Scavenger receptors** | Plasma membrane of macrophages | Modified LDL, various microbes | Clearance of debris and microbes |
| **Opsonin receptors** | Plasma membrane of leukocytes | [[IgG]], C3b, mannose-binding lectin | Greatly enhanced engulfment of opsonized targets |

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
