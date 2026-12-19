---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 170
---

# Mechanism of Allograft Recognition

### Overview of Transplantation
*   **Allograft**: A tissue or organ transplanted between genetically non-identical individuals of the same species.
*   **[[Transplant Rejection]]**: The process by which the recipient's immune system recognizes the graft as foreign and mounts an immune attack to destroy it.
*   The fundamental targets for rejection are the **[[Major Histocompatibility Complex]]** (**MHC**) molecules, known in humans as **Human Leukocyte Antigens** (**HLA**).

### Role of the HLA System
*   **HLA Alleles** are highly polymorphic, meaning there are many variants in the population.
*   Unless the donor and recipient are identical twins (syngeneic/isograft), their HLA antigens will differ.
*   The frequency of **[[T cells]]** that can recognize foreign **alloantigens** in a graft is unusually high compared to the frequency of T cells specific for microbial antigens. This leads to a vigorous **immune response** against allografts.

### Pathways of Allorecognition
The recipient's immune system recognizes the foreign HLA molecules on the graft via two main pathways:

#### 1. Direct Pathway of Allorecognition
*   **Mechanism**: The recipient's [[T lymphocytes]] directly recognize intact, unprocessed donor MHC molecules present on the surface of **donor antigen-presenting cells** (**[[Antigen Presenting Cells|APCs]]**) that are transplanted along with the graft (e.g., [[dendritic cells]] within the donor organ).
*   **Process**:
    *   Donor APCs migrate from the graft to the recipient's regional **[[lymph nodes]]**.
    *   Recipient **CD8+ cytotoxic T cells** recognize donor Class I MHC molecules directly and become activated to kill graft cells.
    *   Recipient **CD4+ helper T cells** recognize donor Class II MHC molecules directly and proliferate to produce [[Cytokines|cytokines]] that cause tissue damage.
*   **Clinical Significance**: Primarily responsible for **acute cellular rejection**.

#### 2. Indirect Pathway of Allorecognition
*   **Mechanism**: The recipient's T lymphocytes recognize donor MHC molecules only after they have been shed from the graft, taken up, processed, and presented as peptide fragments by the **recipient's own APCs**.
*   **Process**:
    *   Recipient APCs enter the graft, scavenge donor alloantigens (including HLA proteins), and migrate to lymph nodes.
    *   They process these proteins into peptides and present them bound to the recipient's own Class II MHC molecules.
    *   Recipient **CD4+ T cells** recognize these peptide-MHC complexes, leading to activation and cytokine production.
    *   Recipient **[[B cells]]** are also activated to produce **alloantibodies**.
*   **Clinical Significance**: Plays a major role in **chronic rejection** and **antibody-mediated rejection**.

### Effector Mechanisms of [[Keratoplasty#Graft Rejection|Graft Rejection]]
Once recognition occurs, the immune system deploys effector mechanisms to destroy the graft:

#### Cell-Mediated Rejection (Cellular)
*   **CD8+ Cytotoxic T Lymphocytes** (**CTLs**): Directly kill graft parenchymal cells via the perforin and granzyme pathway or Fas/FasL-dependent killing.
*   **CD4+ Helper T cells**: Secrete cytokines (e.g., **Interferon-gamma**) which activate [[macrophages]] and trigger a **delayed type hypersensitivity** (**[[Type IV Hypersensitivity]]**) reaction. This causes inflammation, increased vascular permeability, and tissue necrosis.

#### Antibody-Mediated Rejection (Humoral)
*   Mediated by **alloantibodies** produced by recipient B cells against donor HLA antigens or endothelial antigens.
*   Antibodies bind to the graft's **vascular endothelium**.
*   This triggers **complement activation** via the classical pathway, leading to severe endothelial injury, **microthrombi** formation, and ischemic necrosis of the graft.
*   Often involves **[[Type II Hypersensitivity]]** and **[[Hypersensitivity|Type III Hypersensitivity]]** reactions.
*   Presence of **C4d** (a complement breakdown product) in the capillaries of the graft is a characteristic marker of humoral rejection.

### Summary Table: Direct vs Indirect Allorecognition

| Feature | Direct Allorecognition | Indirect Allorecognition |
| :--- | :--- | :--- |
| **Source of [[Antigen Presenting Cells\|APC]]** | Donor | Recipient |
| **Antigen Presented** | Intact donor MHC molecule | Processed donor MHC peptide |
| **MHC Restriction** | Donor MHC | Recipient MHC |
| **Primary T-cell Response** | CD8+ T cells and CD4+ T cells | Primarily CD4+ T cells |
| **Primary Role** | Acute Cellular Rejection | Chronic Rejection, Alloantibody production |

> [!warning] Diagram Alert
> Flowchart comparing direct and indirect pathways of allograft recognition showing the interaction between donor/recipient APCs and recipient T cells

> **Mnemonic for Direct Pathway:** 
> **"DIRT"**
> **D**onor APCs
> **I**ntact MHC
> **R**ecognized by T cells
> **T**riggers Acute rejection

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
