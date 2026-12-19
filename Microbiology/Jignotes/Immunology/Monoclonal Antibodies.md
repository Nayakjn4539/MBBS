---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 349
---

# Monoclonal Antibodies

### Definition and General Properties
A monoclonal antibody (mAb) is a highly specific [[Immunoglobulins|immunoglobulin]] derived from a single clone of a plasma cell or [[B Lymphocytes|B lymphocyte]]. Unlike polyclonal antibodies, all molecules of a monoclonal antibody have identical antigen specificity and are directed against a single epitope of an [[antigen]]. 

### Production: Hybridoma Technology
Hybridoma technology is the gold-standard method for producing monoclonal antibodies in the laboratory. This technique fuses mortal, antibody-producing cells with immortal cancer cells to create a cell line capable of indefinite antibody production. 

> [!warning] Diagram Alert
> flowchart showing the steps of hybridoma technology including mouse immunization, spleen cell extraction, fusion with myeloma cells, selection on HAT medium, and antibody harvesting

#### Steps of Hybridoma Technology
1. **Immunization**: A mouse is injected with the target antigen containing the desired epitope.
2. **Cell Harvesting**: Activated splenic B cells are harvested from the mouse spleen. These cells produce the specific [[Antibody]] but have a short lifespan in culture and possess the enzyme hypoxanthine phosphoribosyl transferase (HGPRT).
3. **Fusion**: The splenic B cells are fused with immortal myeloma cells (cancerous plasma cells) using polyethylene glycol as a fusing agent. The myeloma cells are genetically modified to be deficient in the HGPRT enzyme and lack the ability to produce their own antibodies.
4. **Selection on HAT Medium**: The fused mixture is cultured on HAT medium (containing hypoxanthine, aminopterin, and thymidine). 
   * *Unfused B cells*: Can utilize the salvage pathway but die naturally after a short time because they are not immortal.
   * *Unfused myeloma cells*: Die because aminopterin blocks the *de novo* pathway of purine synthesis, and they lack the HGPRT enzyme required to use the salvage pathway.
   * *Hybridoma cells*: Survive and multiply indefinitely. They inherit the HGPRT enzyme from the splenic B cells (allowing them to bypass the aminopterin block) and immortality from the myeloma cells.
5. **Screening**: The surviving hybridoma cells are isolated and screened using [[radioimmunoassay]] or [[enzyme-linked immunosorbent assay]] (ELISA) to select the specific clone producing the desired monoclonal antibody.
6. **Maintenance & Harvesting**: Selected hybridomas are maintained either by culturing in vitro (yielding 10–60 µg/mL of mAb) or by injecting them into the peritoneal cavity of a mouse to multiply and produce ascitic fluid (yielding higher concentrations of 1–10 mg/mL).

> **Mnemonic for HAT Medium Survival:**
> **H**ybridomas **A**lways **T**hrive! 
> **H**ypoxanthine + **A**minopterin + **T**hymidine. *Aminopterin blocks the main pathway, so cells must use the salvage pathway requiring HGPRT. Only the hybridoma has both the HGPRT (from B-cell) and the immortality (from myeloma cell) to survive.*

### Types of Monoclonal Antibodies
Early mAbs were entirely mouse-derived, which led to a strong immune rejection in humans known as the human anti-mouse antibody (HAMA) response. To minimize this, genetic engineering is used to combine human and mouse proteins. 

| **Type of mAb** | **Composition** | **Nomenclature Suffix** | **Characteristics** |
| :--- | :--- | :--- | :--- |
| **Mouse mAb** | 100% mouse protein | *-omab* | Highly immunogenic in humans; fast clearance. |
| **Chimeric mAb** | 34% mouse (variable region), 66% human (constant region) | *-ximab* | Reduced immunogenicity; combines mouse antigen-binding specificity with human effector functions. |
| **Humanized mAb** | 10% mouse (only the complementarity determining region/CDR), 90% human | *-zumab* | Highly tolerable in humans; mostly human-derived. |
| **Human mAb** | 100% human-derived amino acids | *-mumab* or *-umab* | Best accepted in humans; lowest risk of immune rejection. |

> **Mnemonic for Monoclonal Antibody Suffixes:**
> **O**nly **X**-rays **Z**ap **M**icrobes.
> **O**mab = 100% m**O**use.
> **X**imab = Chimeric (Mi**X**ed).
> **Z**umab = Humanized.
> **M**umab = 100% hu**M**an.

### Clinical Applications of Monoclonal Antibodies

#### 1. Diagnostic Applications
Monoclonal antibodies are heavily utilized in in-vitro diagnostics due to their high specificity.
*   **Infectious Disease Detection**: Used in kits for detecting infections like [[hepatitis B]].
*   **Pregnancy Detection**: Detects [[human chorionic gonadotropin]] (hCG) in urine.
*   **Blood Grouping**: Anti-A and anti-B mAbs are used for ABO typing.
*   **Tumor Detection and Imaging**: Used to detect specific tumor antigens like [[prostate specific antigen]] (PSA).
*   **Cell Identification**: Identifying leukocyte subsets, such as utilizing anti-CD4 and anti-CD8 mAbs to detect T helper cells and cytotoxic T cells.
*   **Tissue Typing**: Anti-HLA mAbs are used for testing compatibility prior to transplantation.

#### 2. Purification & Isolation
Used in chromatography to purify individual molecules from complex mixtures, such as [[Interferons|interferon]] and coagulation factor VIII.

#### 3. Prophylaxis and Passive Immunity
Administered for [[Measles containing vaccine#Post-Exposure Prophylaxis|post-exposure prophylaxis]] to provide immediate, specific [[passive immunity]] against infections like hepatitis B, [[rabies]], and [[Microbiology/Jignotes/Cns/Tetanus|Tetanus]].

#### 4. Therapeutic Applications
Monoclonal antibodies are widely used to treat cancers, autoimmune diseases, and inflammatory conditions by suppressing the immune system, killing malignant cells, or inhibiting angiogenesis. 

*Specialized forms include:*
*   **Immunotoxin**: A mAb conjugated to a bacterial or chemical toxin (e.g., diphtheria toxin or tetanus toxin). The mAb binds to target cell receptors (like cancer cells), delivering the lethal toxin directly to the targeted cell.
*   **Abzyme**: A monoclonal antibody engineered to possess catalytic (enzyme-like) activity.

**Important Therapeutic Monoclonal Antibodies**

| **Monoclonal Antibody** | **Target Antigen** | **Clinical Indication / Disease** |
| :--- | :--- | :--- |
| **[[Adalimumab]]** | Tumor necrosis factor-alpha (TNF-α) | [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]] |
| **[[Infliximab]]** | Tumor necrosis factor-alpha (TNF-α) | [[Crohn's disease]] |
| **Omalizumab** | [[IgE]] (IgE) | [[Asthma]] |
| **[[Daclizumab]]** | Interleukin-2 receptor (IL-2R) | Rejection of kidney transplant |
| **Muromonab-CD3** | CD3 molecule | Transplant rejection |
| **[[Trastuzumab]]** | HER-2 receptor | [[Breast cancer]] |
| **[[Rituximab]]** | CD20 molecule | [[Lymphoma]] / [[Chronic lymphocytic leukemia]] (CLL) |
| **Alemtuzumab** | CD52 molecule | Chronic lymphocytic leukemia (CLL) |
| **[[Cetuximab]]** | Epidermal growth factor receptor | [[Colorectal cancer]], head and neck cancer |
| **[[Bevacizumab]]** | Vascular endothelial growth factor (VEGF) | Colorectal cancer, lung/renal cell cancer (inhibits angiogenesis) |
| **Abciximab** | Glycoprotein IIb/IIIa receptor | Coronary artery disease |
| **[[Target Anticancer Drugs\|Ipilimumab]]** | CTLA4 | Metastatic [[melanoma]] |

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
