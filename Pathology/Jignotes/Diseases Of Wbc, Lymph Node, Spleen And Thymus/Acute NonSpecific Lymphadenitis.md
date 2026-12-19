---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 442
---

# Acute NonSpecific Lymphadenitis

# Acute Non-Specific Lymphadenitis (Reactive Lymphadenitis)

## Etiopathogenesis
Acute non-specific lymphadenitis is an inflammatory condition of the [[lymph nodes]] that occurs as a secondary response to a primary infection or inflammatory process elsewhere in the body. 
*   **Drainage of Mediators**: The lymphatic vessels and lymph nodes that drain an inflamed tissue undergo reactive inflammatory changes.
*   **Immune Response**: This manifestation represents either a nonspecific reaction to inflammatory mediators released from the injured tissue or a direct immunologic response to a foreign antigen (such as microbes or cellular debris).

*(Disclaimer: While the fundamental patterns of reactive lymphadenitis are derived from the provided texts, specific clinical presentations of the strictly acute phase—such as acute nodal tenderness and focal suppuration—are supplemented by external medical knowledge for completeness and should be independently verified.)*

## Clinical Features
*   **Nodal Enlargement**: The affected lymph nodes are grossly enlarged and firm.
*   **Acute Phase Symptoms** *(External Knowledge)*: In strictly acute presentations, the nodes are typically swollen, engorged, painful, and tender. The overlying skin may appear red and feel hot. 
*   **Chronic Phase Symptoms**: As the acute phase subsides and becomes chronic reactive hyperplasia, the lymph nodes typically remain enlarged and firm, but become non-tender.

## Morphologic Features

### Gross Pathology
*   The affected lymph nodes are usually enlarged, firm, and non-tender (in subacute/chronic reactive stages). 
*   The cut surface is typically grey-red and fleshy. 

### Microscopic Pathology: Patterns of Reactive Lymphoid Hyperplasia
The microscopic features of reactive lymph nodes can be categorized into three distinct patterns depending on which compartment of the [[lymph node]] is predominantly stimulated. 

> [!warning] Diagram Alert
> schematic representation of a lymph node showing the B-cell follicular zone, T-cell paracortical zone, and medullary sinusoids, highlighting the specific areas of cellular hyperplasia

#### 1. Follicular Hyperplasia
This is the most frequent pattern of reactive hyperplasia and is particularly common in children. It represents the activation of the B-cell compartments.
*   **Primary Feature**: Marked enlargement and prominence of the germinal centres of the lymphoid follicles.
*   **Cellular Composition**: The expanded centers contain numerous mitotically active [[lymphocytes]] and a proliferation of phagocytic cells containing phagocytosed cellular debris.
*   **Surrounding Tissue**: The parafollicular and medullary regions exhibit increased cellularity, containing a mix of plasma cells, histiocytes, [[Leukocyte Classification#Neutrophils|neutrophils]], and [[Neutrophil Structure and Function|eosinophils]].
*   **Specific Causes**: Besides nonspecific stimulation, this pattern is notably seen in [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]], [[toxoplasmosis]], [[syphilis]], and [[acquired immunodeficiency syndrome]] (AIDS).

#### 2. Paracortical Hyperplasia
This pattern reflects reactive changes primarily localized to the T-cell regions of the lymph node.
*   **Cellular Composition**: Expansion of the interfollicular zones by activated [[T lymphocytes]] and [[macrophages]].
*   **Common Causes**: Frequently encountered in viral infections such as [[Epstein-Barr virus]] (EBV), following vaccinations (e.g., smallpox), and in specific drug reactions like [[phenytoin]] hypersensitivity.

#### 3. [[Sinus Histiocytosis]] (Reticular Hyperplasia)
This pattern is characterized by the prominent expansion of the histiocytic (macrophage) compartment within the nodal sinuses.
*   **Primary Feature**: Marked distension of the lymphatic sinusoids.
*   **Cellular Composition**: Hypertrophy of the lining [[Mechanisms maintining Fluidity of Blood|endothelial cells]] accompanied by a significant increase in the number of macrophages (mononuclear phagocytic cells) within the sinuses.
*   **Common Causes**: Often observed in lymph nodes draining adjacent cancers, representing an active immune response to the tumour and its metabolic products.

---

### Summary Table: Patterns of Reactive Lymphadenitis

| Pattern of Hyperplasia | Predominant Cell Type | Affected Lymph Node Region | Classic Associated Conditions |
| :--- | :--- | :--- | :--- |
| **Follicular Hyperplasia** | B-cells & Phagocytes | Germinal centres (Follicles) | Nonspecific infections, rheumatoid arthritis, syphilis, toxoplasmosis, [[HIV  AIDS\|HIV]]/AIDS |
| **Paracortical Hyperplasia** | T-cells | Paracortex (Interfollicular zone) | Viral infections (Epstein-Barr virus), post-vaccination, phenytoin reaction |
| **Sinus Histiocytosis** | Macrophages & Endothelial cells | Lymphatic sinusoids | Draining zones of malignant tumours |

> **Mnemonic to remember the patterns:**
> **F**ast **P**aced **S**inuses (**FPS**)
> * **F**ollicular (B-cells)
> * **P**aracortical (T-cells)
> * **S**inus histiocytosis (Macrophages)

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
