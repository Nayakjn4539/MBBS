---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 93
---

# MALT

### Mucosa-Associated Lymphoid Tissue (MALT)

Mucosa-associated lymphoid tissue (MALT) refers to the specialized, unencapsulated accumulations of lymphoid tissue located strategically within the mucosal linings of various tracts in the body. It serves as the primary line of immunological defense against pathogens that attempt to enter the body via mucosal surfaces.

> [!warning] Diagram Alert
> schematic representation of MALT showing the overlying M cells, intraepithelial lymphocytes, underlying lymphoid follicles, and high endothelial venules

#### Key Histological Characteristics
*   **Lack of a Capsule:** Unlike [[lymph nodes]] or the [[spleen]], MALT is diffuse or organized into nodules but lacks a defined, true connective tissue capsule.
*   **Lymphatic Drainage:** MALT lacks afferent lymphatic vessels (antigens arrive directly from the mucosal surface). However, it does possess efferent lymphatic vessels which drain lymph away from the tissue.
*   **Vascular Supply:** [[Lymphocytes]] enter the MALT from the systemic circulation primarily through specialized post-capillary venules called high endothelial venules (HEVs).
*   **Structural Framework:** The lymphocyte populations are mechanically supported by a fine network of reticular fibers (type III collagen) and associated fibroblasts.
*   **Cellular Composition:** 
    *   **[[B lymphocytes]]:** Predominantly located in the lymphoid follicles (nodules). Upon antigenic stimulation, these can develop active germinal centers.
    *   **[[T lymphocytes]]:** Primarily populate the parafollicular zones.
    *   **Antigen-presenting cells (APCs):** Include [[macrophages]], [[dendritic cells]], and specialized epithelial cells.

#### Anatomical Classification of MALT
MALT is subdivided based on its anatomical location into several major groups:

| Subtype of MALT | Anatomical Location | Notable Structures / Examples |
| :--- | :--- | :--- |
| **GALT** (Gut-associated lymphoid tissue) | Gastrointestinal tract | Peyer's patches (in the [[ileum]]), [[appendix]], isolated lymphoid follicles |
| **BALT** (Bronchus-associated lymphoid tissue) | Respiratory tract | Lymphoid aggregates in the walls of the bronchi and bronchioles |
| **NALT** (Nose-associated lymphoid tissue) | Upper airway and pharynx | Waldeyer's lymphatic ring (includes various tonsils) |
| **VALT** / **CALT** | Genitourinary tracts | Lymphoid tissue in the [[vagina]], cervix, and urinary tract |

***Mnemonic to remember the tonsils making up Waldeyer's Ring:***
> **"PPLT (People) have tonsils"** 
> * **P**haryngeal tonsil (Adenoids)
> * **P**alatine tonsils
> * **L**ingual tonsils
> * **T**ubal tonsils

#### Specialized Overlying Epithelium: The M Cell
The epithelium covering MALT (especially in Peyer's patches) is highly specialized to facilitate antigen sampling. 

*   **M cells (Microfold cells):** These are specialized epithelial cells interspersed among the regular columnar enterocytes.
*   **Morphology:** They lack normal [[microvilli]] on their apical surface and instead possess microfolds. They also lack a thick glycocalyx.
*   **Deep Recesses:** The basal surface of an M cell is deeply invaginated, creating a pocket-like recess that houses and nurtures lymphocytes, macrophages, and dendritic cells.
*   **Function:** M cells act as antigen-transporting cells. They capture intact antigens or bacteria from the intestinal lumen via endocytosis, transport them across the cell body (transcytosis), and deliver them directly to the underlying antigen-presenting cells to initiate an immune response.

#### Immunological Function of MALT
1.  **Antigen Sampling:** Continuous monitoring of the mucosal environment via M cells.
2.  **Lymphocyte Activation:** Provides centers for the activation and clonal proliferation of both T lymphocytes and B lymphocytes upon exposure to an antigen.
3.  **IgA Production:** Antigen-stimulated [[B cells]] in MALT mature into plasma cells that synthesize and secrete Immunoglobulin A (IgA). Secretory IgA is the most abundant immunoglobulin in the body, exported across the mucosal epithelium to neutralize pathogens in the lumen before they can breach the mucosal barrier.

#### Comparative Histology: MALT vs. Lymph Node

| Feature | MALT | [[Lymph Node]] |
| :--- | :--- | :--- |
| **Encapsulation** | Unencapsulated (or partially covered by epithelium) | Distinct fibrous capsule |
| **Afferent Lymphatics** | Absent (antigens enter directly from mucosa) | Present (antigens arrive via lymph) |
| **Efferent Lymphatics** | Present | Present |
| **Antigen Uptake** | Via specialized M cells from the luminal surface | Via lymph fluid processed by subcapsular macrophages |
| **Location** | Lamina propria and submucosa of mucosal tracts | Along the course of lymphatic vessels |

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
