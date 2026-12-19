---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 441
---

# Lymphadenitis

Lymphadenitis refers to the inflammatory involvement of the [[lymph nodes]] in response to infections, tissue injury, or foreign antigens. It is a common clinical finding that can be broadly classified into acute and chronic forms.

### Acute Nonspecific Lymphadenitis
This form represents an acute inflammation of the lymph node, usually secondary to the drainage of microbes or inflammatory mediators from a localized site of infection.
*   **Gross Appearance:** The affected lymph nodes are swollen, engorged, and clinically present as painful and tender masses.
*   **Microscopic Features:** 
    *   The germinal centers appear large and prominent, displaying numerous mitotic figures.
    *   [[Macrophages]] are frequently seen containing particulate debris derived from dead bacteria or necrotic cells.
    *   In lymphadenitis caused by pyogenic (pus-forming) organisms, [[Leukocyte Classification#Neutrophils|neutrophils]] are prominent, and the centers of the follicles may undergo frank necrosis.

### Chronic Nonspecific Lymphadenitis (Reactive Lymphoid Hyperplasia)
Chronic antigenic stimulation leads to reactive changes in different functional compartments of the lymph node. Depending on the causative agent and the specific immune response, three main morphological patterns are recognized:

#### 1. Follicular Hyperplasia
This pattern represents the reactive proliferation of the **B-cell compartment**.
*   **Common Causes:** It is the most frequent pattern, particularly encountered in children. Specific causes can be remembered using the mnemonic **RATS**: **R**heumatoid arthritis, **A**IDS (early stage), **T**oxoplasmosis, and **S**yphilis.
*   **Microscopic Features:**
    *   Marked enlargement and prominence of the germinal centers of lymphoid follicles.
    *   Presence of numerous mitotically active [[lymphocytes]] and proliferating phagocytic cells containing phagocytosed material.
    *   The parafollicular and medullary regions become highly cellular, containing plasma cells, histiocytes, and some neutrophils and eosinophils. 
*   **Variant:** Castleman's disease (angiofollicular lymphoid hyperplasia) is a specific clinicopathologic variant of this pattern.

#### 2. Paracortical Hyperplasia
This pattern represents the reactive proliferation of the **T-cell compartment**.
*   **Common Causes:** Viral infections (such as [[Epstein-Barr virus]] causing infectious mononucleosis), following vaccinations (e.g., smallpox), and drug reactions (e.g., phenytoin).
*   **Microscopic Features:**
    *   The T-cell regions (paracortex) are markedly expanded by proliferating T-cells.
    *   The enlarged paracortical region may encroach upon and compress the adjacent lymphoid follicles.
    *   Hyperplasia of mononuclear phagocytic cells is often seen in the lymphatic sinuses.

#### 3. [[Sinus Histiocytosis]] (Reticular Hyperplasia)
This pattern is characterized by the reactive proliferation of macrophages within the lymphatic sinuses.
*   **Common Causes:** Often seen in lymph nodes draining cancers (e.g., [[Breast Carcinoma#Carcinoma of the Breast|carcinoma of the breast]]) and inflammatory or infectious foci. It represents an immune response directed against tumor antigens or their products.
*   **Microscopic Features:**
    *   Expansion and distension of the subcapsular and trabecular sinuses.
    *   Hypertrophy of the lining lymphatic [[Mechanisms maintining Fluidity of Blood|endothelial cells]].
    *   Marked increase in the number of macrophages (histiocytes) packing the sinuses.

#### Summary of Reactive Lymphadenitis Patterns
| Pattern of Hyperplasia | Proliferating Compartment | Associated Causes | Key Microscopic Features |
| --- | --- | --- | --- |
| **Follicular Hyperplasia** | B-cell area (Germinal centers) | [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]], [[Toxoplasmosis]], [[Syphilis]], [[AIDS]] | Enlarged germinal centers with mitotic figures and macrophages |
| **Paracortical Hyperplasia** | T-cell area (Paracortex) | Viral infections (e.g., Epstein-Barr virus), drug reactions | Expanded paracortex encroaching on lymphoid follicles |
| **Sinus Histiocytosis** | Lymphatic Sinuses | Lymph nodes draining cancers (e.g., breast cancer) | Distended sinuses filled with hypertrophied endothelial cells and histiocytes |

---

### Specific Granulomatous Lymphadenitis: [[extra-thoracic Tuberculosis#Tuberculous Lymphadenitis|Tuberculous Lymphadenitis]]
Lymph nodes are the most common extrapulmonary site of [[tuberculosis]] infection. It usually involves the cervical and mediastinal lymph node groups.

*   **Clinical Presentation:** 
    *   Usually presents as a painless, initially mobile swelling that eventually becomes matted together due to periadenitis (inflammation of the capsule and surrounding structures).
    *   With progressive caseation and liquefaction, the swelling becomes fluctuant. 
    *   The necrotic material may discharge through the overlying skin, forming a 'collar-stud' abscess and a chronic discharging sinus tract, a condition clinically termed as **scrofula**.
*   **Gross Appearance:**
    *   The lymph nodes are enlarged and matted.
    *   The cut surface shows characteristic map-like areas of yellowish, granular, opaque, and soft necrotic material resembling dry cheese (caseous necrosis).
*   **Microscopic Features:**
    *   The architectural hallmark is the presence of a tuberculous granuloma (tubercle).
    *   The center of the granuloma features structureless, eosinophilic caseous necrosis.
    *   This is surrounded by a zone of epithelioid cells (which are transformed, modified macrophages).
    *   Multinucleated giant cells are present, predominantly Langhans giant cells (characterized by nuclei arranged in a horseshoe or necklace pattern at the periphery) and occasional foreign body-type giant cells.
    *   A peripheral rim of lymphocytes and [[Scleroderma|fibroblasts]] encloses the entire granulomatous lesion.
    *   Acid-fast bacilli can be definitively demonstrated within the lesion using the Ziehl-Neelsen (ZN) stain.

> [!warning] Diagram Alert
> Microscopic structure of a tuberculous granuloma showing central pink structureless caseous necrosis, surrounded by pale plump epithelioid cells, multinucleated Langhans giant cells with horseshoe nuclei, and a peripheral rim of blue lymphocytes.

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
