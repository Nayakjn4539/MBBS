---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 147
---

### Dendritic Cells

Dendritic cells are highly specialized immune cells whose primary function is to process antigen material and present it to other cells of the immune system. They are widely considered the most efficient and potent [[Antigen Presenting Cells|antigen-presenting cells]] (APCs) in the human body, acting as the critical bridge between [[innate immunity]] and [[adaptive immunity]]. They derive their name from the characteristic branched, tree-like projections called dendrites that they grow during their lifecycle.

#### Core Functions and Mechanism of Action
*   **Antigen Capture:** They possess pattern recognition receptors, such as Toll-like receptors (TLRs) and lectins, which allow them to detect and capture microbial antigens from the epithelia and peripheral tissues.
*   **Migration and Maturation:** Once they capture an [[antigen]], they migrate via lymphatic vessels to the regional [[lymph nodes]]. During this transit, they undergo maturation, losing their phagocytic ability but markedly increasing their expression of MHC molecules and costimulators (such as B7 proteins).
*   **Antigen Presentation:** In the lymph nodes, they present processed extracellular peptides in conjunction with MHC class II molecules to CD4+ helper T cells, and intracellular/cross-presented peptides via MHC class I molecules to CD8+ cytotoxic T cells. 
*   **Activation of Adaptive Immunity:** This antigen presentation, combined with the delivery of costimulatory signals, strongly initiates T cell responses against protein antigens, shaping the subsequent adaptive immune response.

> [!warning] Diagram Alert
> Flowchart illustrating the capture of antigens by dendritic cells in the peripheral tissues, their maturation and migration through lymphatic vessels, and the subsequent presentation of MHC-peptide complexes to naive T cells in the lymph node

#### Types of Dendritic Cells
Dendritic cells are heterogeneous and can be classified based on their anatomical location, morphology, and specific immunological roles.

| Type of Dendritic Cell | Primary Location | Key Characteristics & Functions |
| :--- | :--- | :--- |
| **Interdigitating dendritic cells** | Epithelium (inner lining of nose, lung, stomach, intestine) and T-cell zones of lymphoid tissues | Nonphagocytic in their mature state; express high levels of MHC class II and T cell costimulatory molecules. They interact with [[T cells]] and [[B cells]] to initiate adaptive responses. |
| **[[Langerhans Cell Histiocytosis\|Langerhans cells]]** | [[Epidermis]] of the skin and mucosal surfaces | A specialized immature dendritic cell type. They capture mucosal and cutaneous antigens and transport them to regional lymph nodes. |
| **Follicular dendritic cells** | Germinal centers of lymphoid follicles in the [[spleen]] and lymph nodes | They do not present antigen to T cells but trap immune complexes to present to B cells. They act as a major cellular reservoir for [[human immunodeficiency virus]] (HIV). |
| **Plasmacytoid dendritic cells** | Circulation and lymphoid organs | Morphologically resemble plasma cells. They are the body's primary producers of [[Interferons\|interferon-alpha]] (IFN-α) in response to viral infections and play a pathogenic role in [[systemic lupus erythematosus]] (SLE). |

#### Role in Human Diseases

**1. HIV Infection and [[AIDS]]**
*   **Viral Transport:** Mucosal Langerhans cells capture human immunodeficiency virus (HIV) shortly after exposure and transport the intact virus to regional lymph nodes, effectively delivering the pathogen directly to its target CD4+ T cells.
*   **Viral Reservoir:** Follicular dendritic cells in the germinal centers of lymph nodes trap HIV virions on their surface, serving as persistent, hidden reservoirs for the virus during the clinical latency phase of the disease.

**2. Tumor Immunity**
*   Dendritic cells can phagocytose tumor antigens from necrotic or apoptotic cancer cells. 
*   Through a process called cross-presentation, they present these tumor peptides to tumor-specific CD8+ T cells, activating them into potent cytotoxic T lymphocytes (CTLs) capable of killing tumor cells.

**3. [[Langerhans Cell Histiocytosis]] (LCH)**
*   A neoplastic disorder characterized by the abnormal clonal proliferation of immature dendritic cells (Langerhans cells).
*   *Microscopic hallmarks:* Neoplastic cells display distinctive grooved coffee bean nuclei on light microscopy.
*   *Ultrastructural hallmarks:* Under electron microscopy, they contain pathognomonic rod-like tubular structures with a dilated terminal end called Birbeck granules, which resemble a tennis racquet.
*   *Genetics:* Frequently associated with the [[Malignant Melanoma|BRAF V600E mutation]].

> **Mnemonic for Remembering Dendritic Cell Features:**
> **L-I-F-E** of a Dendritic Cell:
> **L**angerhans cells (in the epidermis)
> **I**nterdigitating cells (in mucosal surfaces & T-cell zones)
> **F**ollicular cells (in B-cell germinal centers; HIV reservoir)
> **E**xcellent at antigen presentation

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
