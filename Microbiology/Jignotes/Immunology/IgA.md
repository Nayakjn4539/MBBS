---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 343
---

# Immunoglobulin A

### IgA (IgA)

IgA (IgA) is the second major serum immunoglobulin (constituting about 10-13% of total serum immunoglobulins) and is the predominant antibody found in mucosal secretions. It plays a critical role in [[B Cells#Mucosal Immunity|mucosal immunity]], acting as the first line of defense against pathogens entering through mucosal surfaces.

#### General Properties
*   **Heavy Chain:** Alpha heavy chain ($\alpha$)
*   **Light Chain:** Kappa chain ($\kappa$) or Lambda chain ($\lambda$)
*   **Half-life:** 6 to 8 days
*   **Normal Serum Concentration:** 0.6 - 4.2 mg/mL
*   **Molecular Weight:** ~160,000 Daltons (monomeric form)
*   **Sedimentation Coefficient:** 7S (for serum monomer)
*   **Complement Fixation:** Does *not* activate the classical complement pathway, but aggregated IgA can activate the alternative complement pathway.
*   **Placental Transfer:** Does *not* cross the placenta.

---

#### Forms of IgA
IgA exists in the human body in two distinct forms based on its location and structure:

**1. Serum IgA**
*   Predominantly exists as a **monomer**.
*   Circulates in the blood and body fluids.
*   Functions similarly to IgG in neutralizing circulating pathogens but is less abundant.

**2. Secretory IgA (sIgA)**
*   Exists primarily as a **dimer** (two monomeric units joined together).
*   Found in abundant quantities in mucosal secretions such as tears, sweat, saliva, colostrum, breast milk, and secretions of the gastrointestinal, respiratory, and genitourinary tracts.
*   **Structural Components of sIgA:**
    *   **J chain (Joining chain):** A polypeptide synthesized by plasma cells that physically links the Fc regions of two IgA monomers together.
    *   **Secretory component (Secretory piece):** A polypeptide synthesized by mucosal epithelial cells. As the dimeric IgA passes through the epithelial cell (via transcytosis), it acquires this component. 
    *   *Function of Secretory Component:* It protects the IgA molecule from denaturation and cleavage by bacterial proteases and harsh tissue enzymes present in the mucosal environment (e.g., stomach acid, intestinal enzymes).

> [!warning] Diagram Alert
> schematic structure of secretory iga showing two y-shaped immunoglobulin monomers linked at their fc regions by a j chain, with an s-shaped secretory component wrapped around the joining site

---

#### Subclasses of IgA
Based on minor structural differences in the amino acid sequences of their heavy chains, IgA is divided into two subclasses:

1.  **IgA1**: 
    *   Predominant subclass found in the serum.
    *   Susceptible to cleavage by specific **IgA1 proteases** produced by certain pathogens (e.g., *Streptococcus pneumoniae*, *[[Haemophilus influenzae]]*, *[[Neisseria gonorrhoeae]]*, and *[[Neisseria meningitidis]]*).
2.  **IgA2**:
    *   Predominant subclass in mucosal secretions (makes up about 60% of secretory IgA).
    *   Devoid of interchain disulfide bonds between the heavy and light chains.
    *   Resistant to IgA1 proteases, making it highly effective in the harsh microbial environment of the gut and respiratory tract.

---

#### Functions and Clinical Significance

*   **Mucosal Immunity (Local Defense):** By coating the mucosal surfaces of the respiratory, gastrointestinal, and urogenital tracts, sIgA prevents the attachment, colonization, and invasion of microbes (viruses, bacteria, and parasites) into the host epithelial cells—a process known as **immune exclusion**.
*   **Neonatal Protection:** High concentrations of IgA are present in [[colostrum]] and [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]]. When ingested by the infant, it coats the newborn's gastrointestinal tract, providing crucial passive local immunity against enteric pathogens.
*   **Neutralization:** Efficiently neutralizes bacterial toxins and viruses.
*   **Activation of Complement:** Aggregated IgA can trigger the alternative complement pathway, aiding in the clearance of pathogens.

#### Comparison: Serum IgA vs. Secretory IgA

| Feature | Serum IgA | Secretory IgA |
| :--- | :--- | :--- |
| **Location** | Blood and tissue fluids | Mucosal surfaces, saliva, tears, breast milk |
| **Structure** | Monomer (mostly) | Dimer |
| **J chain** | Absent | Present |
| **Secretory component** | Absent | Present |
| **Primary Subclass** | IgA1 | IgA2 |
| **Primary Function** | Systemic defense | Local mucosal defense, immune exclusion |

---

**Mnemonic to remember the locations of Secretory IgA:**
**"M-I-L-K-S"**
*   **M**ucosa (GI, genitourinary, respiratory)
*   **I**ntestine (intestinal secretions)
*   **L**acrimal glands (Tears)
*   **K**ids' primary defense (Colostrum/Breast milk)
*   **S**aliva / Sweat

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
