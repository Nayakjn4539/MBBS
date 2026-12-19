---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 487
---

# Innate Immunity

Innate immunity (also known as non-adaptive or nonspecific immunity) represents the evolutionarily conserved, primitive, and immediate defense mechanism of the body. Unlike [[acquired immunity]], it does not require prior exposure to an antigen, lacks specific memory, and responds to stereotypical microbial components. 

#### Classification of Innate Defense Mechanisms

The innate immune system defends the host through a multi-layered approach involving physical barriers, chemical mediators, and specialized innate cells.

**1. Physical and Chemical Barriers**
These form the first line of defense, preventing the entry and colonization of pathogens.
*   **Skin:** Provides a tough physical barrier. The acidic pH of skin inhibits the growth of microorganisms.
*   **Sebum:** Secretions from [[sebaceous glands]] contain bactericidal substances, such as unsaturated fatty acids, that kill microbes.
*   **Body Secretions (Saliva, Tears, Sweat):** Contain lysozyme, an antimicrobial enzyme that destroys bacterial cell walls.
*   **Gastrointestinal and Vaginal Tracts:** The strongly acidic pH of gastric juice and vaginal secretions destroys ingested toxins and prevents microbial entry.
*   **Mechanical Washout:** The forceful flow of urine during [[micturition]] and the evacuation of feces during defecation physically wash microbes away from the urinary and lower gastrointestinal tracts, respectively.

**2. Cellular Defenses**
When barriers are breached, various Innate Lymphoid Cells (ILCs) and phagocytes are mobilized. These cells lack specific antigen recognition but can rapidly identify and attack foreign agents.
*   **[[Leukocyte Classification#Neutrophils|Neutrophils]]:** Highly motile and phagocytic cells that serve as the primary defense against acute bacterial infections.
*   **[[Mononuclear Phagocyte System]] (MPS):** Includes circulating [[monocytes]] and tissue-fixed [[macrophages]] (e.g., [[Kupffer cells]] in the liver, alveolar macrophages in the lungs, and microglia in the brain). They perform vigorous [[Phagocytosis|phagocytosis]] and clear chronic infections.
*   **Natural Killer (NK) cells:** Large granular lymphocytes that mediate natural and nonspecific immunity by recognizing and destroying virus-infected cells and tumor cells without prior sensitization.
*   **[[Dendritic cells]] (DCs):** Serve as sentinels in the submucosa. They capture and process antigens, acting as a crucial bridge between innate and [[adaptive immunity]].
*   **TCRγδ T cells:** Intraepithelial lymphocytes that localize to mucosal sites and respond rapidly to limit early tissue damage.

**3. Soluble and Secretory Defenses**
*   **Complement Proteins:** Plasma proteins activated upon microbial entry. They destroy organisms by forming a membrane attack complex, facilitating opsonization, and promoting phagocytosis.
*   **[[Interferons]]:** Antiviral substances secreted by activated lymphocytes and infected cells that inhibit viral replication in neighboring healthy cells.
*   **[[Cytokines]]:** Inflammatory mediators (e.g., Interleukin-1, Tumor Necrosis Factor-α) that recruit immune cells and induce systemic responses like [[fever]].

---

#### Molecular Recognition in Innate Immunity

Unlike the highly specific antigen receptors of B and T cells, innate immune cells distinguish self from non-self through a genetically hardwired system utilizing Pattern Recognition Receptors (PRRs) that bind to Pathogen-Associated Molecular Patterns (PAMPs).

**Pathogen-Associated Molecular Patterns (PAMPs)**
These are highly conserved molecular structures unique to microbes and absent in host cells. Examples include:
*   Lipopolysaccharides (LPS) from gram-negative bacteria.
*   Peptidoglycans and lipoteichoic acids from gram-positive bacteria.
*   Flagellin from bacterial flagella.
*   Unmethylated CpG DNA from bacteria.

**Pattern Recognition Receptors (PRRs)**
PRRs are expressed on the surface or in the cytoplasm of innate immune cells (like macrophages and dendritic cells). 
*   **Toll-like Receptors (TLRs):** Transmembrane PRRs with different specificities:
    *   *TLR-2:* Recognizes microbial lipoproteins and lipoteichoic acids (gram-positive bacteria).
    *   *TLR-4:* Binds to bacterial lipopolysaccharide (LPS) along with CD14.
    *   *TLR-5:* Recognizes bacterial flagellin.
    *   *TLR-6:* Cooperates with TLR-2 to recognize certain peptidoglycans.
    *   *TLR-9:* Recognizes bacterial DNA.
*   **NOD proteins:** Intracellular PRRs expressed in the cytoplasm that recognize intracellular pathogens.

**Signaling Cascade:**
Binding of PAMPs to PRRs triggers intracellular signaling cascades that ultimately activate NF-κB (Nuclear Factor kappa B), a crucial transcription factor. NF-κB migrates to the nucleus and stimulates the transcription of genes for pro-inflammatory cytokines and antiviral Type I interferons (IFN-α and IFN-β).

> [!warning] Diagram Alert
> Flowchart illustrating a Pathogen-Associated Molecular Pattern (PAMP) such as LPS binding to a Toll-Like Receptor (TLR-4) on a macrophage, triggering an intracellular signaling cascade that activates NF-κB, which then enters the nucleus to initiate the transcription and release of pro-inflammatory cytokines.

---

#### Key Effector Mechanisms

**1. Phagocytosis**
The process by which cells (mainly neutrophils and macrophages) engulf and destroy invading microbes. 
*   Pathogens with rough surfaces or lacking protective protein coats are easily targeted.
*   **Opsonization:** The process by which bacteria are coated with [[antibodies]] or complement proteins (like C3b), making them highly susceptible to phagocytosis. The phagocyte forms a phagosome around the microbe, which fuses with a lysosome to form a phagolysosome for enzymatic and oxidative destruction.

**2. [[Inflammation]]**
A localized tissue response to injury or infection characterized by increased local blood flow, increased capillary permeability, and the recruitment of inflammatory cells. Cytokines and vasoactive mediators drive the mobilization of immune cells to the affected area to clear the infection and initiate wound healing.

**3. Fever**
A systemic innate response. Endogenous pyrogens (such as cytokines released by macrophages) act on the Adrenal Gland to raise the body's temperature set-point. High temperatures can kill specific organisms and facilitate the actions of interferons and body enzymes that inhibit microbial growth.

> **Mnemonic for Innate Immunity Components:**
> **"N-A-T-U-R-A-L"**
> **N**eutrophils & NK cells
> **A**cidic pH (skin, stomach)
> **T**oll-like receptors (TLRs)
> **U**n-specific (Nonspecific response)
> **R**apid response (Immediate)
> **A**lternative & Classical Complement
> **L**ysozyme (tears, saliva)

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
