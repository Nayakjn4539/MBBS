---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 168
---

# Association of Non-MHC Genes with Autoimmune Diseases

While alleles of the [[Major Histocompatibility Complex]] (MHC) or Human Leukocyte Antigen (HLA) system are classically linked to autoimmunity, genome-wide association studies and family analyses have established that multiple **non-MHC genes** also play a critical role in disease susceptibility. These genetic polymorphisms can be strictly disease-specific, or they can be shared across multiple autoimmune disorders.

#### Pathogenesis and General Mechanisms

The proteins encoded by these susceptibility genes are fundamentally involved in the maintenance of [[Autoimmune Diseases#Immunologic Tolerance|immunologic tolerance]] and the overall regulation of the immune system. Genetic alterations or polymorphisms in these targets typically lead to:
*   *Defective regulation* of lymphocyte signaling pathways.
*   *Impaired negative selection* or inappropriate activation of self-reactive T cells.
*   *Altered survival* and proliferation of regulatory T cells.
*   *Aberrant responses* to commensal microorganisms or impaired microbial [[autophagy]].

> [!warning] Diagram Alert
> Flowchart demonstrating how polymorphisms in non-MHC genes (e.g., PTPN22, CTLA4, and NOD2) disrupt immune tolerance pathways, leading to the survival and activation of self-reactive lymphocytes and subsequent autoimmune tissue damage.

#### Key Non-MHC Genes and Their Disease Associations

The following table summarizes the major non-MHC genes, their immune functions, and the specific [[autoimmune diseases]] they are linked to:

| Gene | Associated Diseases | Function and Role in Pathogenesis |
| :--- | :--- | :--- |
| **PTPN22** | [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]] (RA), Type 1 diabetes (T1D), [[Inflammatory bowel disease]] (IBD) | Encodes a protein tyrosine phosphatase that affects signaling in [[lymphocytes]]. Polymorphisms may alter the negative selection or facilitate the activation of self-reactive T cells. |
| **IL23R** | Inflammatory bowel disease (IBD), [[Psoriasis]] (PS), [[Ankylosing spondylitis]] (AS) | Encodes the receptor for the Th17-inducing cytokine IL-23. Mutations may inappropriately affect the differentiation of CD4+ T cells into pathogenic Th17 effector cells. |
| **IL2RA** | [[Multiple sclerosis]] (MS) | Encodes the $\alpha$-chain of the receptor for Interleukin-2 (IL-2). It is crucial for the proper growth, survival, and function of activated and regulatory T cells. |
| **CTLA4** | Rheumatoid arthritis (RA) | Normal function terminates activation and promotes regulatory T cells. Defects inhibit proper T cell responses and directly interfere with the maintenance of self-tolerance. |
| **NOD2** | Inflammatory bowel disease (IBD) | Regulates host immune responses and may control resistance to gut commensals. |
| **ATG16** | Inflammatory bowel disease (IBD) | Postulated to be critically involved in the autophagy of microbes within the gastrointestinal tract. |

#### 🧠 Mnemonic for Key Non-MHC Genes:
To remember the major non-MHC genes associated with autoimmunity, use the acronym **"P I N C A"**:
*   **P** - **PTPN22** (RA, T1D, IBD)
*   **I** - **IL23R** & **IL2RA** (IBD, PS, AS / MS)
*   **N** - **NOD2** (IBD)
*   **C** - **CTLA4** (RA)
*   **A** - **ATG16** (IBD)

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
