---
status: pending
tags: []
subject: Physiology
topic: White Blood Cells
up: 483
---

# Monocytes

### Morphology and Structure
Monocytes are the largest type of leucocytes (white blood cells) found in the peripheral blood. They are traditionally classified as agranulocytes, though they contain fine, specific enzymatic granules.

*   **Size:** 12 to 25 μm in diameter (largest leukocyte in circulation).
*   **Normal Count:** 2–8% of the total white blood cell count. 
*   **Nucleus:** Large, eccentrically placed, and typically **kidney-shaped**, **oval**, or **horseshoe-shaped**. The nuclear chromatin is loosely arranged and pale, with one or two nucleoli.
*   **Cytoplasm:** Abundant and exhibits a characteristic **"ground glass" appearance** or turbid look. 
*   **Granules:** About 40% of monocytes contain fine pink-purple azurophil granules. These granules contain hydrolytic enzymes such as [[acid phosphatase]] and lysozyme (note: [[alkaline phosphatase]] is notably absent).
*   **Surface Receptors:** 
    *   Fc receptors for [[IgG]], [[IgA]], and [[IgE]].
    *   [[Complement receptors]].
    *   [[Cytokine receptors]] and hormone receptors (e.g., [[insulin]], glucocorticoid, and [[angiotensin]]).
    *   HLA class II receptors (crucial for [[antigen presentation]]).

> [!warning] Diagram Alert
> Diagram showing the morphological features of a monocyte, highlighting the kidney-shaped nucleus, abundant ground-glass cytoplasm, and fine azurophilic granules

### Development (Monopoiesis)
Monocytes develop in the bone marrow from the myeloid lineage. 
*   **Lineage Pathway:** Pluripotent hemopoietic stem cell ➔ Myeloid stem cell (trilineage) ➔ CFU-GM (Granulocyte-Monocyte Colony Forming Unit) ➔ CFU-M ➔ Monoblast ➔ Promonocyte ➔ Mature Monocyte.
*   **Growth Factors:** Development and differentiation are primarily regulated by Macrophage colony-stimulating factor (M-CSF) and Granulocyte-macrophage colony-stimulating factor (GM-CSF).

### Functions of Monocytes
After spending a brief period (hours to a few days) in the bloodstream, monocytes migrate into the peripheral tissues where they enlarge and transform into [[tissue macrophages]].

1.  **Phagocytosis:** Actively phagocytic and highly amoeboid. They serve as the **second line of defense** against microbial invasion, specifically taking over during chronic infections and parasitic infections (whereas [[Leukocyte Classification#Neutrophils|neutrophils]] act as the first line of defense for acute pyogenic infections).
2.  **Antigen Presentation:** By expressing HLA class II molecules, monocytes and their derivative [[macrophages]] act as [[Antigen Presenting Cells|antigen-presenting cells]] (APCs). They ingest antigens, process them, and present peptide fragments to [[T lymphocytes]] to initiate [[cellular immunity]] and [[humoral immunity]].
3.  **Secretion of Cytokines:** They synthesize and release powerful inflammatory mediators, including Interleukin-1 (IL-1), Interleukin-6 (IL-6), and Tumor necrosis factor-α (TNF-α), which play pivotal roles in the [[Termination of Acute Inflammatory Response|inflammatory response]], fever generation, and recruitment of other leucocytes.

### The Mononuclear Phagocyte System (MPS)
Once monocytes enter various tissues, they differentiate into fixed or wandering macrophages. This widespread network of cells is collectively called the [[mononuclear phagocyte system]] (formerly known as the reticuloendothelial system).

| Tissue / Organ | Specific Name of Macrophage |
| :--- | :--- |
| **Liver** | [[Kupffer cells]] |
| **Lungs** | Alveolar macrophages |
| **Brain / Central Nervous System** | Microglia |
| **Bone** | [[Osteoclasts]] |
| **Skin** | [[Langerhans Cell Histiocytosis\|Langerhans cells]] / Histiocytes |
| **Kidney** | Mesangial cells |
| **Spleen / Lymph Nodes** | Red pulp macrophages / Tissue macrophages |
| **Connective Tissue** | Histiocytes |

### Applied Physiology: Monocytosis
An abnormal increase in the peripheral monocyte count is known as **monocytosis**. Because monocytes are the primary defense against chronic conditions, their count rises in specific prolonged or intracellular infections.

**Common Causes of Monocytosis:**
*   **Bacterial Infections:** [[Tuberculosis]], [[Syphilis]], Subacute bacterial endocarditis.
*   **Viral Infections:** [[Infectious mononucleosis]], Cytomegalovirus infection.
*   **Parasitic Infections:** [[Malaria]], [[Leishmaniasis|Kala-azar]].
*   **Hematological Disorders:** Monocytic leukemia, [[Polycythemia vera]], [[Auto-immune hemolytic anemia|Hemolytic anemia]].
*   **Other Conditions:** Collagen diseases, postsplenectomy state, and during prolonged glucocorticoid therapy.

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
