---
status: pending
tags: []
subject: Pathology
topic: Inflammation And Repair
up: 53
---

# Lymphocytes in Inflammation

### Role of Lymphocytes in Inflammation

[[Lymphocytes]] are the principal cells involved in [[chronic inflammation]] and the adaptive immune response. While [[Leukocyte Classification#Neutrophils|neutrophils]] dominate the early stages of acute inflammation, lymphocytes predominate in chronic inflammatory states and the late stages of [[acute inflammation]]. They comprise 20% to 45% of the circulating [[Functions of Blood|leukocytes]] in a healthy individual. 

Lymphocytes are divided into three major functional categories: [[T lymphocytes]], [[B lymphocytes]], and Natural killer (NK) cells.

#### 1. T Lymphocytes (T Cells)
T lymphocytes (thymus-dependent lymphocytes) comprise 60% to 70% of the circulating lymphocytes in peripheral blood. They are primarily responsible for [[Cell Mediated Immunity#Cell-Mediated Immunity|cell-mediated immunity]] and regulation of the humoral immune response. In lymphoid organs, they are mostly located in the paracortex of [[lymph nodes]] and the periarteriolar lymphoid sheaths in the [[spleen]].

Based on their surface markers and functions, T lymphocytes differentiate into several vital subsets:
*   **CD4+ T helper cells (TH cells):** These cells direct the inflammatory response by secreting specific [[Cytokines|cytokines]]. They are further subclassified into:
    *   **TH1 cells:** Produce Interferon-gamma (IFN-γ) which activates [[macrophages]] via the classical pathway. They are critical for defense against intracellular pathogens and play a central role in the pathogenesis of [[granulomatous inflammation]].
    *   **TH2 cells:** Secrete [[Interleukins|Interleukin-4]] (IL-4), IL-5, and IL-13. These cytokines recruit and activate [[Neutrophil Structure and Function|eosinophils]] and stimulate macrophages through the alternate pathway. They are pivotal in defense against helminthic infestations and in mediating allergic reactions.
    *   **TH17 cells:** Secrete [[Psoriasis|IL-17]] and other cytokines to actively recruit neutrophils and [[monocytes]] to the site of inflammation.
*   **CD8+ Cytotoxic T cells (CTLs):** Responsible for the direct targeting and killing of infected or altered host cells.
*   **T suppressor cells (Regulatory T cells):** Modulate and suppress the immune response to prevent excessive tissue damage and maintain tolerance.

> **Mnemonic for T-Helper Cell Functions:**
> **TH1** = **1**nterferon-gamma (Macrophage activation & Granulomas)
> **TH2** = **2** things: Worms & Wheezes (Helminths & Allergies via IL-4, IL-5)

#### 2. B Lymphocytes (B Cells) and Plasma Cells
B lymphocytes (bone marrow-dependent lymphocytes) make up 10% to 20% of circulating peripheral blood lymphocytes. They localize in the germinal centers and mantle zones of lymph nodes, splenic follicles, and mucosa-associated lymphoid tissue (MALT).

*   **Function:** They are the key mediators of [[humoral immunity]].
*   **Plasma Cells:** Upon antigenic stimulation, B lymphocytes differentiate into plasma cells. Plasma cells are larger cells characterized by abundant basophilic cytoplasm (rich in RNA) and an eccentric nucleus with a characteristic cart-wheel chromatin pattern. They are highly active factories for the synthesis and secretion of [[immunoglobulins]] ([[antibodies]]).

#### 3. Natural Killer (NK) Cells
[[Natural killer cells]] comprise approximately 10% to 15% of circulating lymphocytes. 
*   **Function:** They provide an innate immune defense by attacking and destroying virus-infected cells and certain neoplastic cells without the need for prior sensitization.
*   **Markers:** They typically express CD16 and CD56 surface antigens.

---

### Macrophage-Lymphocyte Interactions
In chronic inflammation, there is a powerful, bidirectional, and continuous interaction between macrophages and T lymphocytes that fuels the inflammatory cycle. 

1.  **Antigen Presentation:** Macrophages and other [[Antigen Presenting Cells|antigen-presenting cells]] phagocytose microbes and present processed peptide fragments to naïve T cells.
2.  **T-cell Activation:** Along with antigen presentation, macrophages secrete cytokines like IL-12 that stimulate the [[T cells]].
3.  **Macrophage Activation:** The activated T cells (specifically TH1 cells) secrete IFN-γ, which is a potent activator of macrophages.
4.  **Amplification:** Activated macrophages then secrete more cytokines (like Tumor Necrosis Factor and [[chemokines]]), further recruiting more lymphocytes and leukocytes to the site, driving a chronic feedback loop. 
5.  **Granuloma Formation:** This sustained interaction is the foundational mechanism for the development of granulomatous inflammation.

> [!warning] Diagram Alert
> flowchart illustrating the bidirectional activation cycle between macrophages and T lymphocytes in chronic inflammation, highlighting IL-12 and IFN-gamma release

---

### Comparison of T and B Lymphocytes

| Feature | T Lymphocytes | B Lymphocytes |
| :--- | :--- | :--- |
| **Origin / Maturation** | Thymus | Bone marrow |
| **Peripheral Blood %** | 60–70% | 10–20% |
| **Primary Immunity Type** | Cell-mediated immunity | Humoral immunity (Antibodies) |
| **Surface Receptor** | T cell receptor (TCR) | Immunoglobulin |
| **Lymph Node Location** | Paracortex | Germinal centers of follicles, medullary cords |
| **Spleen Location** | Periarteriolar lymphoid sheaths | Germinal centers of follicles |
| **Electron Microscopy** | Smooth surface | Microvilli |
| **Immunological Markers** | CD1, CD2, CD3, CD4, CD8, CD5, CD7 | CD19, CD20, CD21, CD22 |

---

### Pathologic Variations (Lymphocytosis)
An absolute increase in the number of circulating lymphocytes is known as lymphocytosis. This laboratory finding is classically associated with:
*   **Viral Infections:** Such as [[infectious mononucleosis]], [[cytomegalovirus]], infective hepatitis, [[mumps]], and [[measles]].
*   **Specific Bacterial Infections:** Chronic infections such as [[tuberculosis]] and [[pertussis]] (whooping cough).
*   **Protozoal Infections:** Such as [[toxoplasmosis]].
*   **Neoplastic Disorders:** Including [[acute lymphoblastic leukemia]], [[chronic lymphocytic leukemia]], and various [[Lymphoma|lymphomas]].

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
