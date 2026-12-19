---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 163
---

# Immunological Tolerance

### [[Autoimmune Diseases#Immunologic Tolerance|Immunologic Tolerance]]

**Definition**
Immunologic tolerance is the phenomenon where an individual’s immune system is incapable of developing an immune response against a specific self-antigen. This state of unresponsiveness ensures that the body can live in harmony with its own cells and tissues, preventing the destruction of healthy tissue. Failure of these protective mechanisms leads to the development of [[autoimmune diseases]].

**Classification of Immunologic Tolerance**
Tolerance is broadly classified into two main types based on the site of occurrence and the maturation stage of the lymphocytes involved:
1. Central tolerance
2. [[Immunological tolerance#Peripheral Tolerance|Peripheral tolerance]]

> [!warning] Diagram Alert
> Flowchart illustrating the pathways of central and peripheral tolerance in T and B lymphocytes

---

### 1. Central Tolerance
This process occurs very early in the life of an immune cell during its development in the primary lymphoid organs (the [[thymus]] for T cells and the bone marrow for B cells).

*   **Mechanism:** When developing, immature lymphocytes encounter self-antigens with high affinity, a self-destruction pathway is initiated.
*   **Clonal Deletion:** The highly self-reactive lymphocytes undergo programmed cell death ([[apoptosis]]) before reaching maturity. This ensures that potentially dangerous self-reactive [[T lymphocytes]] and [[B lymphocytes]] are eliminated from the repertoire and cannot attack healthy tissues. 
*   **Receptor Editing (B cells only):** Some self-reactive B cells may undergo further genetic rearrangement of their antigen receptors to create a new receptor that is no longer self-reactive.

### 2. Peripheral Tolerance
Because central tolerance is not perfect, some self-reactive lymphocytes invariably escape into the peripheral circulation. Peripheral tolerance consists of several fallback mechanisms that silence or eliminate these potentially autoreactive cells in the peripheral tissues.

#### Key Mechanisms of Peripheral Tolerance
*   **Anergy (Functional Unresponsiveness):**
    *   Activation of antigen-specific T cells typically requires *two signals*:
        1.  **Signal 1:** Recognition of the peptide antigen bound to [[Major histocompatibility complex]] (MHC) molecules on the surface of [[Antigen Presenting Cells|antigen-presenting cells]] (APCs).
        2.  **Signal 2 (Costimulation):** Provided by the binding of the CD28 receptor on T cells to costimulatory molecules (B7-1 and B7-2) on APCs.
    *   Normal resting APCs in healthy tissues do not express high levels of costimulators. If a T cell recognizes a self-antigen without the adequate costimulatory 'second signal', it becomes functionally unresponsive (anergic).
    *   **Inhibitory Receptors:** Self-reactive T cells also receive inhibitory signals from receptors such as CTLA-4 (which competitively binds B7 molecules) and PD-1 (which binds to ligands PD-L1 and PD-L2).
*   **Suppression by Regulatory T cells (Tregs):**
    *   A specific subpopulation of CD4+ T cells prevents the activation of self-reactive lymphocytes.
    *   They secrete immunosuppressive cytokines (like IL-10 and TGF-β) that downregulate immune responses.
*   **Activation-Induced Cell Death (Deletion):**
    *   Repeated activation of mature T cells by abundant self-antigens triggers apoptosis, often mediated by the Fas-FasL (CD95) pathway.
*   **Antigen Sequestration (Clonal Ignorance):**
    *   Some self-antigens are hidden (sequestered) from the immune system in immunologically privileged sites (e.g., the eye, brain, and testis). Because lymphocytes never normally encounter them, tolerance is maintained by "ignorance".

> **Mnemonic for Peripheral Tolerance Mechanisms:**
> Remember **SAD**
> *   **S**uppression (by Regulatory T cells)
> *   **A**nergy (functional unresponsiveness)
> *   **D**eletion (Activation-induced cell death)

---

### Differences Between Central and Peripheral Tolerance

| Feature | Central Tolerance | Peripheral Tolerance |
| :--- | :--- | :--- |
| **Site of occurrence** | Primary lymphoid organs (Thymus, Bone marrow) | Secondary lymphoid organs and peripheral tissues |
| **Stage of cell maturation** | Immature developing lymphocytes | Mature, circulating lymphocytes |
| **Primary mechanism** | Clonal deletion (Apoptosis), Receptor editing | Anergy, Regulatory T cells suppression, Apoptosis |
| **Function** | Eliminates highly self-reactive clones before they mature | Silences or deletes self-reactive cells that escaped central tolerance |

---

### Clinical Significance
*   **Autoimmune Diseases:** A breakdown in either central or peripheral tolerance leads to the immune system attacking self-tissues, resulting in conditions such as [[Systemic lupus erythematosus]] (SLE), [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]], and [[Myasthenia gravis]].
*   **Cancer Immunotherapy:** Tumors often exploit peripheral tolerance mechanisms (like the PD-1/PD-L1 pathway) to evade immune destruction. Checkpoint inhibitor drugs that block CTLA-4 or PD-1 effectively remove the "brakes" on the immune response, promoting immune responses against the tumor.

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
