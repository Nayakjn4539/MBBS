---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 165
---

# Immunological Tolerance - Peripheral Tolerance

# [[Autoimmune Diseases#Immunologic Tolerance|Immunologic Tolerance]]: [[Immunological tolerance#Peripheral Tolerance|Peripheral Tolerance]]

### Definition and Overview
Immunologic tolerance is the functional unresponsiveness of the immune system to a specific [[antigen]]. A normal individual is incapable of developing an immune response against their own cells and tissues, a state known as self-tolerance. Breakdown of this vital protective mechanism results in [[autoimmune diseases]]. 

While central tolerance eliminates most self-reactive lymphocytes during their maturation in the [[central lymphoid organs]] (the [[thymus]] for [[T cells]] and the bone marrow for [[B cells]]), some autoreactive lymphocytes inevitably escape negative selection. **Peripheral tolerance** comprises the failsafe mechanisms that silence or destroy these potentially dangerous self-reactive [[lymphocytes]] once they enter peripheral tissues.

> [!warning] Diagram Alert
> Flowchart illustrating the three main mechanisms of peripheral tolerance: Anergy, Suppression by Regulatory T cells, and Deletion by Apoptosis

---

### Mechanisms of Peripheral Tolerance in [[T Lymphocytes]]

There are three primary mechanisms that silence potentially autoreactive T cells in the periphery: **Anergy**, **Suppression by Regulatory T cells**, and **Deletion by [[Apoptosis]]**.

> **Mnemonic:** Remember the mechanisms of peripheral tolerance with the acronym **S A D**!
> * **S** – **S**uppression (by Tregs)
> * **A** – **A**nergy (functional inactivation)
> * **D** – **D**eletion (via Apoptosis)

#### 1. Anergy (Functional Unresponsiveness)
Anergy refers to the prolonged or irreversible functional inactivation of lymphocytes when they encounter self-antigens under specific conditions.
*   **Normal T-cell Activation:** Requires two signals. 
    *   *Signal 1:* Recognition of the peptide antigen bound to MHC molecules on [[Antigen Presenting Cells|antigen-presenting cells]] (APCs).
    *   *Signal 2:* Costimulatory signals (e.g., CD28 on the T cell binding to B7 molecules on the APC).
*   **Induction of Anergy:** Resting [[dendritic cells]] (DCs) in normal, uninflamed tissues do not express high levels of costimulators. If an autoreactive T cell encounters a self-antigen presented by these resting DCs, it receives Signal 1 without Signal 2. This leads to anergy.
*   **Role of Coinhibitors (Inhibitory Receptors):** Autoreactive T cells can also be rendered anergic through the engagement of inhibitory receptors that are structurally homologous to CD28 but serve opposite functions.
    *   **CTLA-4**: Binds to B7 molecules on APCs with higher affinity than CD28, delivering an inhibitory signal.
    *   **PD-1**: Binds to its ligands, **PD-L1** and **PD-L2**, which are expressed on a wide variety of cells, transmitting an inhibitory signal to the T cell.

*Clinical Correlation:* Certain tumors and viruses upregulate ligands like PD-L1 to exploit these pathways and evade immune attack. Modern cancer [[immunotherapy]] utilizes checkpoint inhibitors (antibodies blocking CTLA-4 or PD-1) to "remove the brakes" and restore anti-tumor immunity. 

#### 2. Suppression by Regulatory T Cells (Tregs)
Regulatory T cells are a specialized subpopulation of CD4+ T cells whose primary function is to prevent immune reactions against self-antigens.
*   **Key Markers:** They express high levels of **CD25** (the alpha chain of the IL-2 receptor) and the master transcription factor **FOXP3**.
*   **Survival Requirements:** The generation and maintenance of functional Tregs strictly depend on the cytokine **IL-2** and the transcription factor **FOXP3**.
*   **Mechanism of Action:** Tregs can suppress the activation and effector functions of autoreactive T lymphocytes through direct cell-to-cell contact or the secretion of immunosuppressive cytokines (such as TGF-beta and [[Interleukins|IL-10]]).
*   *Pathological Correlation:* Inherited mutations in the *FOXP3* gene result in a severe, systemic autoimmune disorder in humans.

#### 3. Deletion by Apoptosis
Mature lymphocytes that strongly recognize self-antigens in peripheral tissues may undergo programmed cell death (apoptosis).
*   **Mechanism:** Repeated stimulation of T cells by persistent self-antigens leads to the co-expression of death receptors (like Fas) and their ligands (FasL). 
*   Engagement of Fas by FasL on the same or adjacent cells triggers the extrinsic apoptotic pathway, leading to clonal deletion of the autoreactive cell.

---

### Mechanisms of Peripheral Tolerance in [[B Lymphocytes]]

While T cell tolerance is heavily emphasized, peripheral tolerance also heavily regulates mature B cells that escape the bone marrow.

*   **Anergy in B cells:** If a mature B cell encounters a self-antigen in the peripheral blood or tissues, especially in the absence of specific [[helper T cells]] (which are usually deleted or anergic themselves), the B cell becomes functionally unresponsive.
*   **Exclusion and Death:** These anergic B cells are competitively excluded from entering lymphoid follicles. Deprived of necessary survival signals (like BAFF), they undergo apoptosis and are eliminated.

---

### Key Comparisons in Immunologic Tolerance

| Feature | Central Tolerance | Peripheral Tolerance |
| :--- | :--- | :--- |
| **Site of Action** | Central/Generative lymphoid organs (Thymus, Bone Marrow) | Peripheral tissues and secondary lymphoid organs |
| **Stage of Maturation** | Immature lymphocytes | Mature lymphocytes |
| **Primary Mechanisms** | Clonal deletion (Apoptosis), Receptor editing (in B cells), Development of natural Tregs | Anergy, Suppression by Regulatory T cells, Apoptosis (Activation-induced cell death) |
| **Purpose** | Eradicate high-affinity self-reactive clones before they mature | Catch and muzzle/eliminate self-reactive clones that escaped central tolerance |

| Inhibitory Receptor | Ligand on APC/Target Cell | Key Function in Tolerance |
| :--- | :--- | :--- |
| **CTLA-4** | B7 molecules (CD80/CD86) | Outcompetes CD28 for B7 binding, terminating T-cell activation in [[lymph nodes]]. |
| **PD-1** | PD-L1, PD-L2 | Delivers inhibitory signals upon binding to tissue cells, preventing peripheral tissue damage. |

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
