---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 326
---

# Types of Immunity

> [!warning] Diagram Alert
> Flowchart classifying Immunity into Innate and Acquired, further dividing Acquired into Active and Passive, and those further into Natural and Artificial

## [[Innate Immunity]] (Non-specific Immunity)
Innate immunity acts as the first line of defense and is present from birth. It is non-specific, provides an immediate response (within minutes), and does not require prior contact with the [[antigen]]. It lacks immunological memory. 

**Mediators and Barriers of Innate Immunity:**
To remember the barriers, use the mnemonic **4 P**s: **P**hysical, **P**hysiological, **P**hagocytic, and **P**rotein/Inflammatory mediators.
*   **Physical/Anatomical Barriers:** Intact skin and mucous membranes prevent microbial entry.
*   **Physiological Barriers:** Gastric juice (HCl kills microbes via low pH), and Lysozyme (hydrolyzes bacterial protein) in tears, saliva, and semen. 
*   **Phagocytic/Cellular Barriers:** Phagocytes such as [[Leukocyte Classification#Neutrophils|neutrophils]], [[monocytes]], and [[macrophages]] rapidly recruit to the infection site to engulf and destroy microbes. Natural Killer (NK) cells destroy virus-infected cells and tumor cells. 
*   **Protein/Inflammatory Mediators:** 
    *   *[[Complement system]]:* Activation leads to target cell lysis, stimulated inflammation, and clearance of immune complexes.
    *   *[[Cytokines]]:* Including [[interferons]] (IFN-$\alpha$, $\beta$, $\gamma$), Tumor necrosis factor (TNF-$\alpha$), and [[interleukins]] (IL-1, IL-6) mediate cellular reactions.
    *   *[[Acute phase reactant proteins]] (APRs):* Synthesized by the liver during acute inflammatory conditions.

## [[Acquired Immunity]] (Adaptive Immunity)
Acquired immunity develops during a person's lifetime following exposure to a specific antigen. It requires a lag period to become active, is highly specific, and possesses long-lasting immunological memory. 

### Classification of Acquired Immunity
It is broadly classified into [[Active immunity]] and [[Passive immunity]].

**1. Active Immunity**
Developed when the host's own immune system produces [[Antibody]] and activates [[T lymphocytes]] in response to an antigen. It is long-lasting but takes time to develop.
*   *Natural Active Immunity:* Develops following clinical or subclinical microbial infections (e.g., lifelong immunity after acquiring [[Measles]]).
*   *Artificial Active Immunity:* Induced intentionally by [[Rubella and CRS#Vaccination|vaccination]] using live, killed, or toxoid preparations (e.g., [[BCG vaccine]], [[Poliomyelitis|Oral polio vaccine]]).

**2. Passive Immunity**
Developed when pre-formed Antibody are directly transferred to the host. It provides immediate protection but is short-lived as there is no active involvement of the host's immune system and no memory cells are formed.
*   *Natural Passive Immunity:* Transfer of maternal Antibody to the fetus across the placenta (specifically [[IgG]]), or to the infant via [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]]/colostrum (specifically Secretory IgA).
*   *Artificial Passive Immunity:* Administration of pre-formed antiserum or immunoglobulin preparations (e.g., Tetanus immune globulin, Anti-rabies serum).

### Table: Differences between Active and Passive Immunity

| Feature | Active Immunity | Passive Immunity |
| :--- | :--- | :--- |
| **Source of Antibody** | Produced actively by the host's own immune system | Received passively from an external source |
| **Onset of Action** | Slow (requires a lag phase for antibody production) | Immediate |
| **Duration of Protection** | Long-lasting (years to lifelong) | Short-lived (days to weeks) |
| **Immunological Memory** | Present (Subsequent exposure elicits a faster response) | Absent |
| **Use in Immunodeficiency** | Not effective (host cannot mount a response) | Highly effective and frequently utilized |
| **Application** | [[Mycobacterium Tuberculosis#Prophylaxis\|Prophylaxis]] to prevent future infections | Post-exposure prophylaxis and acute treatment |

## Divisions of Acquired Immune Response
When the immune system encounters an antigen, it mounts two main types of specific responses:

**1. [[Humoral Immunity]] (Antibody-Mediated Immunity - AMI)**
*   Mediated by [[B lymphocytes]] which differentiate into Plasma cells.
*   Plasma cells secrete specific Antibody ([[Immunoglobulins]] like IgG, IgA, IgM, IgE, IgD) into the body fluids.
*   Provides primary defense against extracellular bacteria, toxins, and viruses before they enter host cells.

**2. [[Cell Mediated Immunity]] (CMI)**
*   Mediated by sensitized T lymphocytes.
*   [[Helper T cells]] ($T_H$) secrete lymphokines/cytokines that activate macrophages and [[B cells]].
*   Cytotoxic T lymphocytes ($T_C$) directly destroy target cells.
*   Essential for defense against intracellular pathogens (e.g., [[Mycobacterium tuberculosis]], Viruses, [[Leishmaniasis|Leishmania]]), tumor cells, and mediates [[immunosuppression and rejection following Heart transplantation#Allograft Rejection|allograft rejection]] and delayed hypersensitivity.

## Other Specific Types of Immunity

*   **[[Tetanus (General and Neonatal)|Herd Immunity]]:** The overall level of resistance within a community or population. It prevents the spread of infectious diseases and is typically achieved following effective mass vaccination programs (e.g., against [[Poliomyelitis\|Polio]], [[Diphtheria]], and [[Pertussis]]).
*   **Adoptive Immunity:** A special type of Cell Mediated Immunity that is passively transferred by injecting immunologically competent [[T-lymphocytes]] or their extracts, known as transfer factor. It is utilized for therapeutic purposes when the host's CMI is low, such as in cases of lepromatous leprosy.
*   **Local Immunity:** Defense mechanisms functioning at mucosal surfaces (e.g., respiratory, intestinal, and urogenital tracts). The primary mediator is Secretory IgA, which neutralizes pathogens locally before they can invade the deeper tissues.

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
