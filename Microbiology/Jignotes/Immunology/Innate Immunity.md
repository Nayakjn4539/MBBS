---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 327
---

# Innate Immunity

### Definition and Properties of Innate Immunity
Innate immunity is the natural resistance to infections that an individual possesses by birth, by virtue of their genetic and constitutional makeup. It serves as the body's first line of defense against invading microbes.

**Key Characteristics:**
*   **Rapid Onset:** Immune response occurs within minutes to hours of microbial entry.
*   **Non-specific:** Provides generalized resistance against a wide variety of pathogens rather than targeting a specific [[antigen]].
*   **No Immunological Memory:** Subsequent exposures to the same pathogen do not result in an enhanced or faster response.
*   **No Prior Contact Needed:** Does not depend on prior exposure to the microorganism.

---

### Components and Mediators of Innate Immunity

To remember the broad categories of innate immunity, use the mnemonic **CAMP**:
*   **C**ellular & **C**hemical mediators
*   **A**natomical barriers
*   **M**icrobial flora
*   **P**hysiological barriers

#### 1. Anatomical and Physiological Barriers
These serve to physically and chemically prevent the entry and survival of microbes.
*   **Skin and Mucosa:** Act as physical barriers.
*   **Hydrochloric acid (HCl):** Kills microbes in the stomach via extremely low pH.
*   **Lysozyme:** An enzyme that hydrolyses bacterial [[Protein|protein]] and degrades the bacterial cell wall.
*   **Lactoferrin:** An iron-binding protein that interferes with the acquisition of iron by bacteria, depriving them of essential nutrients.

#### 2. Normal Resident Flora
The indigenous microbiota lining the intestinal, respiratory, and genital tracts provides defense through:
*   **Nutritional Competition:** Competing directly with pathogenic microbes for available nutrients.
*   **Antibacterial Substances:** Producing inhibitory substances (e.g., bacteriocins) that destroy incoming pathogens.

#### 3. Cellular Mediators
When microbes breach anatomical barriers, they encounter specialized [[Functions of Blood|leukocytes]] that destroy them via direct interaction.
*   **Phagocytes:** Rapidly recruited to the site of infection. Divided into two main groups:
    *   **Microphages:** e.g., [[Leukocyte Classification#Neutrophils|Neutrophils]] (polymorphonuclear leukocytes).
    *   **[[Macrophages]]:** Derived from circulating [[Monocytes]].
    *   *Mechanism of [[Phagocytosis]] (3 sequential steps):* 
        1. Engulfment of the microbe into a vacuole called a **phagosome**.
        2. Fusion of a lysosome with the phagosome to form a **phagolysosome**.
        3. Intracellular microbial killing via lysosomal enzymes and free radicals.
*   **[[Natural Killer cells]] (NK cells):** Large granular lymphocytes that recognize and destroy virus-infected cells and tumor cells without prior sensitization.
*   **[[Dendritic cells]]:** Possess long cytoplasmic extensions; they respond to microbes by producing [[Cytokines|cytokines]] and act as crucial [[Antigen presenting cells]] (APCs). They transport antigens to [[lymph nodes]] to activate T cells, serving as a vital bridge between innate and acquired immunity.
*   **Rare Lymphocytes:** Such as **Gamma delta T cells** (intraepithelial lymphocytes) present in the epithelial lining of the skin and mucosa.

> [!warning] Diagram Alert
> Flowchart demonstrating the 3 sequential steps of Phagocytosis: Engulfment (Phagosome formation) -> Fusion with Lysosome (Phagolysosome formation) -> Intracellular Microbial Killing

#### 4. Humoral and Chemical Mediators
*   **[[Complement system]]:** A cascade of proteins playing a central role in innate defense.
    *   *Pathways:* Innate immunity primarily utilizes the **Alternative complement pathway** (triggered by bacterial [[Septic Shock|endotoxin]]/lipopolysaccharide) and the **Mannose-binding lectin pathway** (triggered by mannose carbohydrate residues on microbial surfaces).
    *   *Functions:* Leads to target cell lysis by forming the **Membrane attack complex** (MAC) which creates pores in the pathogen. Complements also stimulate inflammation and opsonization.
*   **Cytokines:** Secreted by macrophages, dendritic cells, and other innate cells to mediate cellular reactions. Examples include:
    *   Tumor necrosis factor-alpha (TNF-$\alpha$).
    *   [[Interleukins]] (IL-1, IL-6, IL-8, IL-12, IL-16, IL-18).
    *   [[Interferons]] (IFN-$\alpha$, $\beta$, $\gamma$).
    *   Transforming growth factor-beta (TGF-$\beta$).
*   **[[Acute phase reactant proteins]] (APRs):** Proteins synthesized primarily by the liver whose concentrations increase exponentially during acute inflammatory conditions to assist in microbial clearance.

#### 5. Inflammatory Response
Inflammation is the biological response of vascular tissues to harmful stimuli. 
*   **Mechanism:** Tissue damage releases mediators that induce capillary permeability and extravasation. 
*   **Result:** Leakage of fluid (exudate) and migration of phagocytes into the tissue to destroy bacteria.

> [!warning] Diagram Alert
> Schematic diagram showing the major events of an inflammatory response: Tissue damage -> Release of mediators -> Increased capillary permeability -> Extravasation of exudate and Phagocytes -> Microbial destruction

---

### Innate Immunity vs. Acquired Immunity

| Feature | Innate Immunity | [[Acquired Immunity]] (Adaptive) |
| :--- | :--- | :--- |
| **Onset of Action** | Immediate (Minutes to hours) | Delayed (Takes 5-7 days for primary response) |
| **Specificity** | Non-specific | Highly specific to particular antigens |
| **Immunological Memory**| Absent | Present (Mediated by memory T and B cells) |
| **Prior Contact** | Not required | Essential for activation |
| **Major Cell Types** | Phagocytes (Neutrophils, Macrophages), NK cells | [[T lymphocytes]], [[B lymphocytes]] |
| **Soluble Mediators** | Complement proteins, Acute phase reactant proteins | [[Antibody]] (Immunoglobulins) |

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
