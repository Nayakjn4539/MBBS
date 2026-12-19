---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 166
---

# Mechanism of AutoImmunity

[[Autoimmunity]] refers to immune reactions directed against self-antigens. True pathologic autoimmunity is established when three criteria are met: (1) presence of an immune reaction specific for a self-antigen, (2) evidence that such a reaction is not merely secondary to tissue damage, and (3) absence of another well-defined cause. The fundamental underlying cause of [[autoimmune diseases]] is a breakdown of normal [[Autoimmune Diseases#Immunologic Tolerance|immunologic tolerance]].

### Immunologic Tolerance
Immunologic tolerance is the phenomenon where an individual is incapable of developing an immune response to a specific self-antigen, allowing the immune system to exist in harmony with the body's own cells and tissues. It is broadly divided into two pathways:

**1. Central Tolerance**
*   Develops very early in the life cycle of an immune cell.
*   When developing [[lymphocytes]] encounter self-molecules in the primary lymphoid organs, it initiates a self-destruction pathway ([[apoptosis]]) leading to cell death before maturity.
*   This process, termed **clonal deletion**, ensures that highly self-reactive [[T cells]] and [[B cells]] do not mature to attack healthy tissues.

**2. Peripheral Tolerance**
*   Silences potentially autoreactive T cells and B cells that escape negative selection and reach peripheral tissues.
*   **Anergy:** A state of functional unresponsiveness that occurs when lymphocytes recognize self-antigens without receiving adequate costimulatory signals. Normal activation requires a second signal (e.g., CD28 binding to B7 on [[Antigen Presenting Cells|antigen-presenting cells]]); without it, the cell becomes anergic.
*   **Inhibitory Receptors:** Receptors such as **CTLA-4** and **PD-1** deliver inhibitory signals to T cells to prevent inappropriate activation.
*   **Activation-Induced Cell Death:** Self-reactive cells can undergo apoptosis mediated by Fas/FasL-dependent killing.

> [!warning] Diagram Alert
> Flowchart showing the mechanisms of Central and Peripheral Tolerance, highlighting Clonal Deletion, Anergy, and Activation-Induced Cell Death

---

### Pathogenesis of Autoimmunity

The breakdown of immunologic tolerance is generally multifactorial, involving a complex interplay between inherited genetic factors and environmental triggers. 

**Mnemonic to remember mechanisms:** **M I G S**
*   **M**olecular mimicry
*   **I**nfections upregulating costimulators
*   **G**enetic susceptibility
*   **S**equestered antigens released

#### 1. Role of Genetic Susceptibility
Autoimmune diseases frequently cluster in families and are strongly linked to specific gene loci.
*   ***HLA Alleles (MHC genes):*** A strong association exists between specific HLA antigens and autoimmune conditions.
    *   **[[Ankylosing Spondylitis|HLA-B27]]:** Associated with Ankylosing spondylitis.
    *   **HLA-DR3 / HLA-DR4 / HLA-DQB1:** Associated with [[Type 1 diabetes mellitus]].
    *   **HLA-DR3 / HLA-DR8 / HLA-DR15:** Associated with [[Systemic lupus erythematosus]].
    *   **HLA-DQ2 / HLA-DQ8:** Associated with [[Celiac disease]].
*   ***Non-MHC Genes:*** Polymorphisms in genes regulating immune responses also contribute. 
    *   *PTPN22:* Linked to[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]] and Type 1 diabetes.
    *   *NOD2 & ATG16:* Linked to [[Inflammatory bowel disease]].

#### 2. Role of Infections and Environmental Factors
Microbial agents can trigger autoimmunity through multiple pathways:
*   ***Upregulation of Costimulators:*** Local tissue infection induces [[inflammation]], prompting antigen-presenting cells (APCs) to express high levels of costimulatory molecules (e.g., B7). This can mistakenly activate bystander self-reactive T cells.
*   ***Molecular Mimicry:*** Microbial antigens may share structural similarities (epitopes) with self-antigens. An immune response mounted against the microbe cross-reacts with host tissues.

#### 3. Release of Sequestered Antigens
*   Certain antigens are anatomically hidden from the immune system in immune-privileged sites (e.g., testis, eye, brain). 
*   Because these antigens were sequestered during T cell development, immunologic tolerance against them is never established.
*   Trauma or tissue damage can release these hidden antigens into circulation, eliciting a newly formed pathologic immune response.

> [!warning] Diagram Alert
> Pathogenesis of Autoimmunity showing the interaction between Genetic Susceptibility (HLA/non-HLA genes) and Environmental Triggers (Infections/Tissue damage) leading to breakdown of tolerance

---

### Classification of Autoimmune Diseases

Autoimmune diseases are usually chronic and progressive, and the nature of the tissue injury depends on the underlying immune response. They are broadly classified into organ-specific (localized) and non-organ-specific (systemic) diseases.

| **Category** | **Examples of Diseases** | **Target Organ/System** |
| :--- | :--- | :--- |
| **Organ-Specific (Localized)** | [[Hashimoto thyroiditis]] <br> [[Graves Disease\|Graves disease]] | Endocrine Glands (Thyroid) |
| | Type 1 diabetes mellitus | Endocrine Glands (Pancreas) |
| | Pernicious anaemia <br> [[Crohn's disease]] <br> [[Ulcerative colitis]] | Alimentary Tract |
| | [[Multiple sclerosis]] <br> [[Myasthenia gravis]] | [[Central Nervous System]] / Neuromuscular junction |
| | Autoimmune haemolytic anaemia <br> Autoimmune thrombocytopenia | Blood Cells |
| | [[Goodpasture syndrome]] | [[Kidney]] / Lungs |
| **Systemic (Organ Non-Specific)** | Systemic lupus erythematosus (SLE) | Multiple organs (Skin, Joints, Kidneys, Serosa) |
| | Rheumatoid arthritis | Joints / Systemic |
| | [[Scleroderma]] | Skin / Viscera |
| | SjÃ¶gren syndrome | [[Salivary glands]] / Lacrimal glands / Systemic |
| | [[Polyarteritis nodosa]] | [[Blood vessels]] (Systemic) |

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
