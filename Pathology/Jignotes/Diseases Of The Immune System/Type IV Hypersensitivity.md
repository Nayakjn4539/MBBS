---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 155
---


# Type IV Hypersensitivity (Delayed-Type Hypersensitivity)

Type IV hypersensitivity (also known as delayed-type hypersensitivity or cell-mediated hypersensitivity) is a distinct class of immune response that is mediated entirely by [[T lymphocytes]] rather than circulating [[antibodies]]. It develops in response to an antigenic exposure in a previously sensitized individual. The reaction is classically delayed, typically peaking 48 to 72 hours after exposure to the specific [[antigen]].

### Pathogenesis and Mechanisms
The pathogenesis of Type IV hypersensitivity relies on the activation of specifically sensitized [[T cells]] and can be broadly divided into two interrelated mechanisms:

**1. CD4+ T-Cell-Mediated Inflammation (Delayed-Type Hypersensitivity)**
*   Upon initial exposure, [[Antigen Presenting Cells|antigen-presenting cells]] present the antigen via MHC class II molecules to naive CD4+ T cells.
*   These cells differentiate into specific subsets, primarily TH1 cells and TH17 cells.
*   Upon subsequent exposure, TH1 cells secrete potent [[Cytokines|cytokines]], most notably Interferon-gamma (IFN-γ).
*   Interferon-gamma activates [[macrophages]], converting them into highly phagocytic epithelioid cells.
*   TH17 cells secrete [[Psoriasis|IL-17]], which recruits [[Leukocyte Classification#Neutrophils|neutrophils]] and [[monocytes]] to the site of inflammation.
*   The continuous activation of macrophages leads to granuloma formation and subsequent tissue destruction.

**2. CD8+ T-Cell-Mediated Cytotoxicity**
*   Intracellular antigens are presented by MHC class I molecules to CD8+ T cells.
*   Activated cytotoxic T lymphocytes (CTLs) directly target and kill the antigen-bearing cells.
*   This cytotoxicity is mediated through pore formation via perforin, the release of granzymes, and Fas/FasL-dependent killing pathways.

> [!warning] Diagram Alert
> flowchart showing the activation of cd4+ th1 cells and cd8+ cytotoxic t cells leading to macrophage activation and tissue destruction in type 4 hypersensitivity

### Morphologic and Histopathologic Features
The tissue changes in Type IV hypersensitivity reflect the underlying cell-mediated immune attack:
*   **Cellular Infiltrates:** Characterized by prominent perivascular cellular infiltrates consisting primarily of [[lymphocytes]] and macrophages (perivascular "cuffing").
*   **Tissue Changes:** Significant [[edema]] and fibrin deposition are observed in the affected dermis or tissue stroma.
*   **Granulomatous Inflammation:** Chronic exposure leads to granuloma formation, appearing as collections of epithelioid cells often surrounded by a rim of lymphocytes and multinucleate giant cells.
*   **Necrosis:** Advanced or severe reactions may show central caseous necrosis (as seen in [[tuberculosis]]) or cell destruction driven by cytotoxic T lymphocytes.

### Clinical Examples and Associated Diseases
Several diagnostic tests and pathological conditions are primarily driven by Type IV hypersensitivity mechanisms:
*   **Diagnostic Skin Tests:** 
    *   Tuberculin test (Mantoux reaction).
    *   [[Lepramin test#Lepromin Test|Lepromin test]].
*   **Cutaneous Reactions:** 
    *   [[Acute Eczematous Dermatitis|Contact dermatitis]] (e.g., severe reactions to poison ivy or topical chemicals).
*   **Autoimmune Diseases:** 
    *   [[Multiple sclerosis]].
    *   [[Type 1 diabetes mellitus]].
    *   [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]] (has overlapping features with [[Hypersensitivity|Type III hypersensitivity]]).
*   **Transplant Pathology:** 
    *   Acute graft rejection and chronic graft rejection.
*   **Granulomatous Diseases:** 
    *   Tuberculosis.
    *   [[Sarcoidosis]].
    *   [[Crohn's disease]].
*   **Other Conditions:** 
    *   Hypersensitivity pneumonitis (begins as Type III hypersensitivity but progresses to Type IV hypersensitivity with granuloma formation).

### Summary of Hypersensitivity Differences
To properly contextualize Type IV hypersensitivity, it is essential to distinguish it from the other classifications:

| Feature | Type I | Type II | Type III | Type IV |
| :--- | :--- | :--- | :--- | :--- |
| **Reaction Type** | Anaphylactic | Cytotoxic / Cell surface | Immune complex | Cell-mediated / Delayed |
| **Primary Immune Element** | IgE antibodies | IgG antibodies or IgM antibodies | Antigen-antibody complexes | T lymphocytes (CD4+ and CD8+) |
| **Onset of Action** | Minutes (Immediate) | Hours to Days | Hours to Days | 48–72 hours (Delayed) |
| **Key Cells Involved** | Mast cells, [[basophils]], [[Neutrophil Structure and Function\|eosinophils]] | Macrophages, neutrophils | Neutrophils, macrophages | Macrophages, CD4+ T cells, CD8+ T cells |

*Table data compiled from.*

### Mnemonic for Type IV Hypersensitivity
**The 4 T's of Type IV:**
1. **T** cells (It is the only hypersensitivity mediated purely by T lymphocytes).
2. **T**ransplant rejection ([[Keratoplasty#Graft Rejection|Graft rejection]]).
3. **T**B skin test (Tuberculin test).
4. **T**ouching (Contact dermatitis).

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
