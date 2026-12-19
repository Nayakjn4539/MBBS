---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacodynamics
up: 33
---
# G-Protein Coupled Receptors

### G-Protein Coupled Receptors (GPCRs)

**Overview and Structure**
G-protein coupled receptors (GPCRs) represent the largest family of cell-surface receptors and are the targets for nearly 30-40% of all therapeutic drugs. They act as the sensing elements in the system of chemical communications that coordinates cellular functions.
*   **Structural hallmark:** They are composed of a single polypeptide chain that spans the [[cell membrane]] seven times, hence the names **seven-transmembrane receptors** or **serpentine receptors**. 
*   **Extracellular domain:** Contains the ligand-binding site (orthosteric site) at the N-terminus or within the transmembrane helices.
*   **Intracellular domain:** The C-terminus and intracellular loops facilitate interaction with the heterotrimeric G-protein.

> [!warning] Diagram Alert
> 7-transmembrane alpha-helical structure of a GPCR embedded in the lipid bilayer, showing extracellular ligand binding and intracellular G-protein coupling

---

### Mechanism of Signal Transduction
GPCRs do not possess intrinsic enzymatic activity. Instead, they rely on a **[[G Proteins|G-protein]]** (guanine nucleotide-binding protein) to relay the signal to intracellular effectors. 

1.  **Resting State:** The G-protein consists of three subunits: **alpha subunit** (α), **beta subunit** (β), and **gamma subunit** (γ). In the inactive state, the alpha subunit binds a molecule of guanosine diphosphate (GDP).
2.  **Activation:** Binding of an agonist to the GPCR induces a conformational change in the receptor.
3.  **Nucleotide Exchange:** The activated receptor interacts with the G-protein, triggering the alpha subunit to release GDP and bind guanosine triphosphate (GTP).
4.  **Dissociation:** The binding of GTP causes the G-protein to dissociate into an active **α-GTP complex** and a **βγ dimer**. 
5.  **Effector Modulation:** Both the α-GTP complex and the βγ dimer diffuse along the membrane to activate or inhibit specific effector enzymes or ion channels.
6.  **Termination:** The signal is rapidly terminated by the intrinsic **GTPase activity** of the alpha subunit, which hydrolyzes GTP back to GDP, allowing the α, β, and γ subunits to reassemble into the inactive trimer.

---

### Types of G-Proteins and Second Messenger Systems
The specific physiological response depends on the type of alpha subunit associated with the GPCR. There are three major functional classes of G-proteins:

#### 1. Gs (Stimulatory G-protein)
*   **Effector:** Activates the enzyme **adenylyl cyclase** (AC).
*   **Second Messenger:** Increases intracellular levels of **[[cyclic AMP]]** (cAMP).
*   **Downstream Effect:** Elevated [[Adenylyl Cyclase-cAMP System|cAMP]] activates **protein kinase A** (PKA), which phosphorylates various target proteins (e.g., [[Methods of Transport Across cell Membrane|calcium channels]], [[myosin light chain kinase]]), altering cellular function.

#### 2. Gi (Inhibitory G-protein)
*   **Effector:** Inhibits **adenylyl cyclase**. 
*   **Second Messenger:** Decreases intracellular **cAMP**, reducing protein kinase A activity.
*   **Additional Action:** The βγ dimer of Gi directly opens **potassium channels** (causing membrane hyperpolarization) and closes voltage-gated **calcium channels** (inhibiting neurotransmitter release).

#### 3. Gq (Stimulatory G-protein)
*   **Effector:** Activates the membrane-bound enzyme **phospholipase C** (PLC).
*   **Second Messenger:** PLC cleaves the membrane lipid phosphatidylinositol 4,5-bisphosphate (PIP2) into two second messengers:
    *   **Inositol 1,4,5-trisphosphate (IP3):** Diffuses into the cytosol, binds to receptors on the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]]/[[endoplasmic reticulum]], and triggers the release of **intracellular calcium**.
    *   **Diacylglycerol (DAG):** Remains in the membrane and, along with calcium, activates **protein kinase C** (PKC), which phosphorylates functional and structural proteins.

> [!warning] Diagram Alert
> Flowchart comparing the signal transduction pathways of Gs, Gi, and Gq proteins, highlighting adenylyl cyclase and phospholipase C pathways

---

### High-Yield GPCR Classifications and Mnemonics
Memorizing which receptors couple to which G-proteins is crucial for pharmacology exams. 

*   **Mnemonic for Gq Receptors:** **"HAVe 1 M&M"**
    *   **H1** (Histamine H1 receptor)
    *   **A1** (Alpha-1 adrenergic receptor)
    *   **V1** (Vasopressin V1 receptor)
    *   **M1** (Muscarinic M1 receptor)
    *   **M3** (Muscarinic M3 receptor)
    *   *(Note: M5 is also Gq-coupled)*

*   **Mnemonic for Gi Receptors:** **"MAD 2s"**
    *   **M2** (Muscarinic M2 receptor)
    *   **A2** (Alpha-2 adrenergic receptor)
    *   **D2** (Dopamine D2 receptor)
    *   *(Note: M4 is also Gi-coupled)*

*   **Mnemonic for Gs Receptors:** **"All Betas and remaining 2s"**
    *   **β1, β2, β3** (Beta-adrenergic receptors)
    *   **D1** (Dopamine D1 receptor)
    *   **H2** (Histamine H2 receptor)
    *   **V2** (Vasopressin V2 receptor)

| G-Protein Class | Receptor Subtypes | Primary Cellular Effect |
| :--- | :--- | :--- |
| **Gq** | α1, M1, M3, M5, H1, V1 | ↑ IP3, ↑ DAG, ↑ Intracellular Calcium (Smooth muscle contraction, glandular secretion) |
| **Gi** | α2, M2, M4, D2, D3, D4, [[Opioid receptors]] | ↓ cAMP, ↑ K+ efflux (Smooth muscle relaxation, decreased heart rate, presynaptic inhibition) |
| **Gs** | β1, β2, β3, D1, D5, H2, V2 | ↑ cAMP, ↑ Protein Kinase A (Cardiac stimulation, smooth muscle relaxation, lipolysis) |

---

### Receptor Regulation (Desensitization and Downregulation)
Continuous or repeated exposure to an agonist alters the responsiveness of the GPCR, protecting the cell from excessive stimulation.

*   **Desensitization (Tachyphylaxis):** A rapid, short-term mechanism. Activated GPCRs are phosphorylated by **G-protein coupled receptor kinases** (GRKs). The phosphorylated receptor recruits the scaffolding protein **β-arrestin**, which sterically blocks the interaction between the receptor and the G-protein, uncoupling the signal cascade.
*   **Internalization and Downregulation:** A slower, long-term adaptation. The β-arrestin complex targets the receptor for [[endocytosis]] via **clathrin-coated pits**. Internalized receptors are either dephosphorylated and recycled back to the cell membrane (resensitization) or trafficked to [[lysosomes]] for degradation, leading to a net reduction in the total number of surface receptors (downregulation).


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
