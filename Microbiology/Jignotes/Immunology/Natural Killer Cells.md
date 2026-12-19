---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 375
---

# Natural Killer Cells

### Natural Killer (NK) Cells

Natural Killer Cells (NK cells) are a specialized class of [[lymphocytes]] that play a vital role in providing [[innate immunity]] against virus-infected cells and tumor cells. They serve as the first line of defense against many tumors and intracellular pathogens. 

#### 1. Key Characteristics
*   **Origin & Lineage:** They are derived from a separate lymphoid lineage, distinct from T and B lymphocytes. 
*   **Morphology:** They are large granular lymphocytes that contain abundant cytoplasmic granules.
*   **Distribution:** They constitute approximately 10–15% of the peripheral blood lymphocytes.
*   **Surface Markers:** They lack conventional antigen-recognition receptors, meaning they do not possess a T cell receptor (TCR) or surface [[immunoglobulins]] (Ig). 
*   **Constitutive Activity:** Unlike Cytotoxic T cells, the lytic enzymes inside Natural Killer Cells are constitutively expressed in their cytoplasm; this means they are cytotoxic all the time, even without prior exposure to an antigen.

#### 2. Mechanisms of Target Cell Recognition
Natural Killer Cells do not exhibit [[Antigen Presentation#MHC Restriction|MHC restriction]] and are not antigen-specific. Instead, they recognize abnormal cells through a delicate balance of activating and inhibitory signals on their cell surface.

*   **Inhibitory Receptors:** These receptors recognize and bind to normal MHC Class I molecules expressed on the surface of healthy nucleated host cells. This binding delivers an inhibitory signal that prevents the Natural Killer Cells from attacking the healthy cell.
*   **Activating Receptors:** These receptors recognize stress-induced ligands on the surface of infected or malignant cells.
*   **The "Missing Self" Hypothesis:** Many virus-infected cells and tumor cells attempt to evade the immune system by downregulating their surface MHC Class I molecules. This loss of MHC Class I molecules removes the inhibitory signal to the Natural Killer Cells. The unopposed activating signals then trigger the Natural Killer Cells to destroy the abnormal target cell.

> [!warning] Diagram Alert
> interaction of a natural killer cell with a normal host cell displaying MHC class I (inhibition) versus a tumor or virus-infected cell lacking MHC class I (activation and cell lysis)

#### 3. Effector Functions and Mechanisms of Killing
Natural Killer Cells utilize three primary mechanisms to mediate immunity:

**A. Direct Cytotoxicity (Perforin/Granzyme Pathway)**
The mechanism of target cell lysis by Natural Killer Cells is highly similar to that of Cytotoxic T cells.
*   Upon activation, Natural Killer Cells release cytolytic granules containing perforins and granzymes.
*   **Perforins:** These proteins insert into the target cell's membrane and polymerize to form pores or channels.
*   **Granzymes:** These are proteolytic enzymes that enter the target cell through the perforin-created pores and induce [[apoptosis]] (programmed cell death).

**B. Antibody-Dependent Cellular Cytotoxicity (ADCC)**
Natural Killer Cells are key mediators of Antibody-Dependent Cellular Cytotoxicity. 
*   They bear surface Fc receptors that bind to the Fc portion of IgG antibodies.
*   When antibodies coat the surface antigens of a target cell (e.g., a tumor cell or virus-infected cell), the Natural Killer Cells bind to these antibodies via their Fc receptors.
*   This cross-linking strongly activates the Natural Killer Cells to release their lytic granules, destroying the antibody-coated target.

**C. Cytokine Secretion**
*   Activated Natural Killer Cells secrete several [[Cytokines|cytokines]], most notably Interferon-gamma (IFN-γ).
*   Interferon-gamma potently stimulates and activates [[macrophages]], enhancing their phagocytic and microbicidal capabilities against intracellular pathogens.

#### 4. Comparison: Natural Killer Cells vs. Cytotoxic T Cells

| Feature | Natural Killer Cells | Cytotoxic T cells (Tc Cells) |
| :--- | :--- | :--- |
| **Immunity Type** | Innate immunity (Non-specific) | Adaptive / Cell-Mediated Immunity (Specific) |
| **Antigen Receptor** | Absent (No TCR) | Present (TCR complex) |
| **MHC Restriction** | Not restricted; inhibited by MHC Class I molecules | MHC Class I restricted (CD8 binds to MHC I) |
| **Prior Sensitization** | Not required (constitutively active) | Required (requires antigen presentation) |
| **Killing Mechanism** | Perforins and granzymes, ADCC | Perforins and granzymes, Fas/FasL pathway |

> **💡 Mnemonic for NK Cell Functions:**
> Remember **"NK PUNCH & GRENADE"**
> *   **NK** = **N**atural **K**iller targets: **N**on-self/altered self (**N**eoplasms and **K**idnapped by viruses).
> *   **PUNCH** = **P**erforins punch holes in the target membrane.
> *   **GRENADE** = **G**ranzymes are thrown inside to blow up the cell via apoptosis.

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
