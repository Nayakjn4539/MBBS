---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 389
---

### Type IV Hypersensitivity Reaction

Type IV hypersensitivity reaction is commonly referred to as delayed hypersensitivity or cell-mediated hypersensitivity. Unlike Type I, II, and III hypersensitivity reactions which are mediated by humoral antibodies, Type IV reactions are exclusively mediated by specifically sensitized [[T-lymphocytes]]. This immunological response is distinctly characterized by its delayed onset, typically taking 48 to 72 hours to manifest after exposure to the specific antigen.

#### Pathogenesis and Mechanism
The development of a Type IV hypersensitivity reaction occurs in two distinct phases: the sensitization phase and the effector phase.

**1. Sensitization Phase**
*   **Antigen Processing:** Upon initial entry of an intracellular pathogen or foreign antigen, [[Antigen Presenting Cells|antigen-presenting cells]] (APCs)—most notably [[macrophages]] and [[dendritic cells]]—capture and process the antigen.
*   **Presentation:** The processed antigenic peptides are presented on the surface of the APCs via MHC class II molecules to naive T helper cells (CD4+ T cells).
*   **Clonal Expansion:** This interaction triggers the activation and differentiation of the T cells into specifically sensitized memory T cells, predominantly of the Th1 cells subset. 

**2. Effector Phase**
*   **Activation:** When the host is subsequently re-exposed to the same antigen, the sensitized memory T cells recognize the antigen and become highly activated.
*   **Cytokine Release:** The activated T cells secrete a vast array of [[Cytokines|cytokines]] (lymphokines), including interferon-gamma (IFN-γ), interleukin-2 (IL-2), and tumor necrosis factor-beta (TNF-β).
*   **Macrophage Recruitment:** These cytokines serve to attract, recruit, and highly activate macrophages at the site of exposure, leading to marked fluid exudation and localized cellular infiltration.
*   **Tissue Damage:** The activated macrophages exhibit enhanced microbicidal potency, releasing large amounts of oxygen radicals and [[nitric oxide]]. If the infectious agent (like intracellular bacteria) cannot be easily eradicated, the continuous release of these lytic enzymes and radicals results in non-specific tissue destruction.

> [!warning] Diagram Alert
> Flowchart illustrating the Sensitization Phase (APC presenting antigen to a naive T-cell leading to Th1 differentiation) transitioning into the Effector Phase (Memory T-cells releasing cytokines like IFN-γ upon re-exposure, leading to severe macrophage activation and subsequent tissue damage)

#### Clinical Types and Manifestations
Type IV reactions present in several clinically significant forms, largely depending on the route of exposure and the nature of the antigen.

**1. Tuberculin (Infection) Type**
*   This is the classic example utilized in the tuberculin test (Mantoux test) to determine prior exposure to *Mycobacterium tuberculosis*.
*   When a small dose of purified protein derivative (PPD) is injected intradermally into a previously sensitized individual, a localized erythema and swelling (induration) appears within 48–72 hours.
*   The induration is caused by a dense infiltration of [[lymphocytes]] and macrophages at the injection site.

**2. Contact Dermatitis Type**
*   Triggered by contact with sensitizing environmental agents that act as haptens, such as heavy metals, dyes, drugs, poison ivy, and cosmetics.
*   Presents cutaneously as localized erythema, papules, or blisters.
*   Clinical detection is commonly achieved through a patch test, where the suspected allergen is applied under a dressing, and the skin is evaluated for a reaction after 24-48 hours.

**3. Granuloma Formation**
*   When macrophages fail to destroy an intracellular pathogen, they undergo transformation into epithelioid cells and fuse to form multinucleated giant cells, creating a protective wall known as a granuloma.
*   Commonly seen in chronic infections such as [[tuberculosis]], [[leprosy]], [[sarcoidosis]], and [[schistosomiasis]].

#### Clinical Significance and Associated Diseases
*   **Protection against Intracellular Pathogens:** Provides vital [[Cell Mediated Immunity]] against organisms that reside inside host cells, such as *Mycobacterium tuberculosis*, *Mycobacterium leprae*, *Leishmania*, *Plasmodium*, and various fungi.
*   **Transplant Rejection:** Plays a primary role in [[immunosuppression and rejection following Heart transplantation#Allograft Rejection|allograft rejection]] and the pathogenesis of [[Hematopoetic Stem cell Transplantation|graft-versus-host disease]] (GVHD).
*   **Tumor Immunity:** Essential for immunological surveillance and the destruction of altered or malignant tumor cells.
*   **Autoimmune Diseases:** Responsible for the tissue destruction seen in specific [[autoimmune diseases]] such as [[Hashimoto Thyroiditis|Hashimoto's thyroiditis]], [[multiple sclerosis]], and forms of [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]].

#### Mnemonic for Type IV Hypersensitivity
**The "4 T's" of Type 4:**
*   **T** cells (Mediated solely by T-lymphocytes, not antibodies)
*   **T**ransplant rejection (Mechanism behind graft rejections)
*   **T**B test (Tuberculin/Mantoux skin test)
*   **T**ouching (Contact dermatitis from touching poison ivy/metals)

#### Summary Table: Type IV Hypersensitivity

| Feature | Description |
| :--- | :--- |
| **Alternative Names** | Delayed hypersensitivity, Cell-mediated hypersensitivity, |
| **Primary Immune Mediators** | T-lymphocytes (Th1 cells) and macrophages, |
| **Antibody Involvement** | None (Independent of humoral immunity), |
| **Onset of Reaction** | 48 to 72 hours post-exposure |
| **Key Cytokines** | Interferon-gamma, Interleukin-2, Tumor necrosis factor-beta |
| **Diagnostic Tests** | Tuberculin test (Mantoux), Patch test, |
| **Classic Examples** | Tuberculosis granulomas, [[Acute Eczematous Dermatitis\|Contact dermatitis]], Allograft rejection,, |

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
