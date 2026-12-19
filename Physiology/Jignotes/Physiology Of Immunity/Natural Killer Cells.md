---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 489
---

# Natural Killer Cells

### Overview & Characteristics of Natural Killer (NK) Cells

Natural Killer (NK) cells are large, granular [[lymphocytes]] that play a pivotal role in [[innate immunity]] (nonspecific immunity). Unlike [[B cells]] and [[T cells]], they do not require prior sensitization or specific [[antigen presentation]] to mount an immune response. 

*   **Morphology:** They are classified as large granular lymphocytes. In a peripheral blood smear, they appear as large cells containing coarse, pink-staining cytoplasmic granules.
*   **Proportion:** Together with other lymphocytes, they make up 20–40% of total [[Functions of Blood|leukocytes]] in the blood.
*   **Primary Targets:** They act as the first line of defense primarily against viruses (such as herpesvirus) and tumor cells.

### Origin & Distribution

*   **Origin:** They originate in the bone marrow from the common lymphoid progenitor lineage.
*   **Distribution:** After maturation, NK cells are widely distributed throughout the body. They are abundantly found in the [[blood]], bone marrow, [[spleen]], [[lymph nodes]], and various mucosal sites (e.g., lung interstitium and gastrointestinal mucosa).

### Receptors & Target Recognition

NK cells lack the specific antigen receptors found on T cells (TCR) and B cells (BCR). Instead, they distinguish self from non-self by utilizing a complex system of receptors:

1.  **Pattern Recognition Receptors (PRRs):** NK cells recognize Pathogen-Associated Molecular Patterns (PAMPs) expressed by invading microbes. 
2.  **Toll-Like Receptors (TLRs):** They heavily express specific TLRs tailored for viral detection:
    *   **TLR-3:** Recognizes double-stranded viral RNA.
    *   **TLR-7 & TLR-8:** Recognize single-stranded viral RNA.
3.  **Missing Self Hypothesis:** NK cells constantly survey host cells for the presence of Major Histocompatibility Complex class I (MHC-I) molecules. Normal host cells express MHC-I, which binds to inhibitory receptors on the NK cell, preventing an attack. Viruses and malignant cells often downregulate MHC-I to evade cytotoxic T cells; this "missing self" signal removes the inhibition, prompting the NK cell to destroy the abnormal cell.

### Functions & Mechanism of Action

NK cells utilize two primary mechanisms to eliminate threats and amplify the immune response:

| Mechanism | Description |
| :--- | :--- |
| **Osmotic Lysis / Direct Cytotoxicity** | Upon target recognition, NK cells degranulate and release pore-forming proteins called **perforins** into the target cell membrane. This creates channels that lead to osmotic lysis and allows granzymes (toxic enzymes) to enter and trigger [[apoptosis]] (programmed cell death). |
| **Cytokine Secretion** | NK cells are potent secretors of [[Cytokines\|cytokines]], particularly **Interferon-gamma (IFN-γ)**. IFN-γ potently activates tissue **[[macrophages]]**, greatly enhancing their capacity for [[Phagocytosis\|phagocytosis]] and intracellular killing of microbes. |

> [!warning] Diagram Alert
> mechanism of Natural Killer cell mediated cytotoxicity showing perforin release, pore formation, and induction of apoptosis in a target virus-infected cell

### Antibody-Dependent Cell-Mediated Cytotoxicity (ADCC)

Although NK cells are part of the innate immune system, they successfully bridge to the adaptive immune system through a mechanism known as **Antibody-Dependent Cell-Mediated Cytotoxicity (ADCC)**:
1. When the adaptive immune system generates IgG antibodies against a specific viral antigen or tumor antigen, these antibodies coat the target cell surface.
2. NK cells possess surface receptors (like CD16) that recognize and bind to the **Fc portion** of these attached IgG antibodies.
3. This cross-linking activates the NK cell, causing it to release its cytotoxic granules (perforins and granzymes) directly onto the antibody-coated target, destroying it efficiently.

### Invariant Natural Killer T (iNKT) Cells

A specialized subpopulation of cells known as **Invariant Natural Killer T (iNKT) cells** exists at the interface of innate and adaptive immunity.
*   **Characteristics:** These "innate-like lymphocytes" share properties of both T cells and NK cells. They express an invariant T cell receptor alpha chain with very limited diversity.
*   **Location:** They frequently reside in mucosal tissues alongside gamma-delta T cells.
*   **Function:** They respond much faster than classical adaptive immune cells. Upon activation, iNKT cells rapidly secrete immunoregulatory cytokines such as **Interleukin-10 (IL-10)** and **Interferon-gamma (IFN-γ)**, limiting early tissue damage while a stronger adaptive response mobilizes.

---
**💡 Mnemonic for NK Cell Functions:**
Remember **"NK cells are VIPs"**!
*   **V** - Target **V**iruses and tumor cells.
*   **I** - Release **I**nterferons (IFN-γ) to activate macrophages.
*   **P** - Punch holes using **P**erforins.
*   **S** - Monitor "**S**elf" (MHC-I) vs. Non-self.

### Clinical Significance

*   **Herpesvirus Infections:** Individuals with genetic deficiencies or a complete lack of NK cells are exceptionally prone to recurrent and severe herpesvirus infections.
*   **Tumor Surveillance:** Because tumor cells actively mutate and downregulate MHC-I to escape standard T cell detection, NK cells act as a crucial fail-safe to detect and eradicate these developing [[Xeroderma Pigmentosum#Malignancies|malignancies]].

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
