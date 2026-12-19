---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 140
---

# Reactions of Innate Immunity

[[Innate immunity]] (also known as natural or native immunity) is the initial, rapid, and non-specific line of defense against infectious pathogens and tissue injury. Unlike [[adaptive immunity]], it does not require prior sensitization and lacks immunologic memory. 

### Principal Reactions of Innate Immunity
The innate immune system defends the host primarily through two major tissue reactions:

1. **[[Inflammation]]**: The process by which circulating [[Functions of Blood|leukocytes]] (predominantly [[Leukocyte Classification#Neutrophils|neutrophils]] and [[macrophages]]) and plasma proteins are recruited to sites of infection or tissue damage. These cells and proteins work together to destroy the offending agents and clear necrotic debris.
2. **Antiviral defense**: A specialized tissue reaction focused on combating viral infections. It is primarily mediated by the secretion of type I interferons (which block viral replication within host cells) and the cytotoxic action of [[natural killer cells]] (NK cells), which destroy virally infected cells.

> [!warning] Diagram Alert
> flowchart showing the parallel pathways of innate immunity leading either to inflammation via phagocytes/complement or antiviral defense via interferons and NK cells

---

### Recognition Systems: Cellular Receptors
The innate immune system relies on a preset array of receptors called pattern recognition receptors (PRRs). These receptors identify specific molecular signatures:
*   **Pathogen-associated molecular patterns (PAMPs):** Microbial structures shared by various pathogens (e.g., bacterial endotoxin/lipopolysaccharide, viral double-stranded RNA).
*   **Damage-associated molecular patterns (DAMPs):** Molecules released by injured or necrotic host cells (e.g., extracellular ATP, uric acid).

#### 1. Toll-like Receptors (TLRs)
*   **Location:** Found on the plasma membrane and within endosomes of host cells (especially macrophages and [[dendritic cells]]).
*   **Mechanism:** Binding of a PAMP to a TLR activates intracellular signaling cascades.
*   **Effect:** Leads to the upregulation of NF-κB (nuclear factor kappa B), a master transcription factor that stimulates the production of inflammatory [[Cytokines|cytokines]] and endothelial adhesion molecules.

#### 2. NOD-like Receptors (NLRs) and the Inflammasome
*   **Location:** Cytosolic receptors that act as intracellular sensors.
*   **Mechanism:** NLRs recognize DAMPs such as uric acid, extracellular ATP, reactive oxygen species, or intracellular $K^+$ efflux. 
*   **The Inflammasome:** Upon activation, NLRs assemble into a multiprotein complex called the inflammasome. 
*   **Effect:** The inflammasome activates caspase-1, an enzyme that cleaves the precursor form of interleukin-1 (IL-1) into its biologically active form, thereby triggering robust acute inflammation.

> **Mnemonic:** To remember the function of the Inflammasome: 
> **I**nflammasome **I**nitiates **I**nterleukin-**1** (IL-1).

> [!warning] Diagram Alert
> drawing of a macrophage showing plasma membrane TLRs recognizing extracellular microbes and cytosolic NLRs assembling into the inflammasome to secrete IL-1

---

### Key Cellular Components of Innate Immunity

| Cell Type | Core Characteristics and Functions in Innate Immunity |
| :--- | :--- |
| **Neutrophils** | First responders in acute inflammation; specialized in direct phagocytosis and oxygen-dependent microbial killing via [[reactive oxygen species]]. |
| **Macrophages** | Tissue-resident phagocytes (e.g., [[Kupffer cells]] in liver, microglia in brain). They phagocytose microbes, clear dead cells, secrete inflammatory cytokines, and present antigens to T cells. |
| **Dendritic cells** | Sentinel cells with long cytoplasmic processes. They capture antigens and migrate to lymph nodes to present them, acting as the critical bridge between innate and adaptive immunity. |
| **Natural killer cells** | Granular lymphocytes that directly lyse stressed, injured, or virally infected cells without prior sensitization. They also secrete interferon-gamma (IFN-γ) to powerfully activate macrophages. |
| **Mast cells** | Subepithelial and perivascular cells that degranulate upon injury or stimulation, releasing [[histamine]] and lipid mediators to induce vasodilation and increased vascular permeability. |

---

### Soluble Proteins and Mediators
The liquid phase of innate immunity involves plasma-derived and cell-derived soluble factors:

*   **[[Complement system]]:** A cascade of circulating plasma proteins. Activation leads to three main outcomes:
    1.  **Opsonization:** Coating microbes with C3b to enhance phagocytosis.
    2.  **Inflammation:** Release of anaphylatoxins (C3a, C5a) that recruit and activate leukocytes.
    3.  **Lysis:** Formation of the membrane attack complex (MAC, C5b-9) that punches holes in microbial cell walls.
*   **Cytokines and Chemokines:** Secreted primarily by activated macrophages and dendritic cells. Key players include tumor necrosis factor (TNF), interleukin-1 (IL-1), and interleukin-6 (IL-6), which collectively orchestrate local inflammation and systemic acute-phase reactions (like fever).

---

### Link to Adaptive Immunity (The "Two-Signal" Hypothesis)
Innate immune reactions are not isolated; they are an absolute prerequisite for the activation of adaptive immunity. 
*   **Signal 1 (Antigen):** The specific microbial peptide presented to [[T lymphocytes]] or [[B lymphocytes]].
*   **Signal 2 (Costimulation):** The innate immune response to PAMPs causes [[Antigen Presenting Cells|antigen-presenting cells]] (like dendritic cells) to express costimulatory molecules (e.g., B7/CD80 and CD86) and secrete specific cytokines. 

*Without the innate immune "Signal 2," lymphocytes fail to respond to the antigen, ensuring that the powerful adaptive immune system is only unleashed against genuine infectious threats and not harmless environmental proteins.*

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
