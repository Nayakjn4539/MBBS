---
status: pending
tags: []
subject: Pathology
topic: Inflammation And Repair
up: 45
---

# Interleukins

### General Features of Interleukins
Interleukins (ILs) are a major class of [[Cytokines|cytokines]]—soluble polypeptides that act as critical messengers in the immune system and mediate the complex processes of [[acute inflammation]] and [[chronic inflammation]]. They are primarily secreted by [[Functions of Blood\|leukocytes]] (such as [[macrophages]], [[T lymphocytes]], [[dendritic cells]], and mast cells), as well as [[Mechanisms maintining Fluidity of Blood\|endothelial cells]] and [[Scleroderma\|fibroblasts]].

*   **Action Mechanism:** Interleukins usually act in a paracrine or autocrine manner, binding to specific receptors on target cells to alter gene expression, regulate leukocyte recruitment, and modulate microbicidal activity.
*   **Redundancy and Pleiotropy:** Multiple interleukins can have overlapping functions (redundancy), and a single interleukin can affect multiple different cell types (pleiotropy).

### Inflammasome Activation of Interleukins
The generation of highly potent pro-inflammatory interleukins, specifically Interleukin-1 (IL-1β) and Interleukin-18 (IL-18), relies on a specialized multiprotein cytosolic complex called the inflammasome.

1.  **Sensor Activation:** NOD-like receptors (NLRs), such as NLRP3, act as sensors that recognize damage-associated molecular patterns (DAMPs) and pathogen-associated molecular patterns (PAMPs). These include uric acid, extracellular ATP, cholesterol crystals, and bacterial products.
2.  **Complex Assembly:** Once activated, the sensors recruit adapter proteins to form the inflammasome.
3.  **Enzymatic Cleavage:** The complex activates caspase-1, an enzyme that cleaves the inactive precursor proteins (pro-IL-1β and pro-IL-18) into their biologically active secreted forms.

> [!warning] Diagram Alert
> Flowchart illustrating the activation of the NLRP3 inflammasome by DAMPs/PAMPs, leading to the conversion of pro-caspase-1 to active caspase-1, and subsequent cleavage of pro-IL-1 beta into active IL-1 beta

### Major Interleukins in Inflammation and Repair

#### Pro-inflammatory Interleukins
*   **Interleukin-1 (IL-1):** A primary mediator of the acute-phase response.
    *   *Endothelial Effects:* Increases leukocyte adherence by upregulating adhesion molecules, stimulates [[prostacyclin]] (PGI) synthesis, and induces a procoagulant state.
    *   *Fibroblast Effects:* Promotes [[tissue repair]] by stimulating fibroblast proliferation and collagen synthesis.
    *   *Systemic Effects:* Acts as an endogenous pyrogen to cause [[fever]], increases sleep, decreases appetite, and stimulates the hepatic release of acute-phase proteins.
*   **Interleukin-6 (IL-6):** Produced by macrophages and T lymphocytes. It is a potent pyrogen and the primary stimulant for the liver to synthesize acute-phase reactants (e.g., [[C-Reactive Protein#C-Reactive Protein|C-reactive protein]], [[fibrinogen]]). Interestingly, it possesses both pro-inflammatory and anti-inflammatory properties depending on the context.

#### Anti-inflammatory Interleukins
*   **[[Interleukins|Interleukin-10]] (IL-10):** The quintessential anti-inflammatory cytokine. It suppresses [[macrophage activation]], inhibits their microbicidal activity, and downregulates Th1 immune responses.
*   **Interleukin-4 (IL-4):** Produced by TH2 cells. It primarily limits the classical macrophage activation pathway, favoring an alternative anti-inflammatory profile, and stimulates [[IgE]] production in allergic responses.

#### Chemotactic Interleukins (Chemokines)
*   **Interleukin-8 (IL-8):** Belongs to the CXC [[chemokines]] group. It is a highly specific and potent chemoattractant that directs [[Leukocyte Classification#Neutrophils|neutrophils]] toward the site of tissue injury or microbial invasion.

#### Interleukins Regulating Specific Leukocyte Responses
*   **Interleukin-5 (IL-5):** Secreted by TH2 cells. It functions as a specialized growth factor and powerful activator for [[Neutrophil Structure and Function|eosinophils]], making it central to the pathogenesis of allergic reactions (like [[bronchial asthma]]) and defenses against helminthic infestations.
*   **Interleukin-12 (IL-12):** Secreted by macrophages and dendritic cells. It stimulates the differentiation of naive T cells into TH1 cells, subsequently promoting granuloma formation via interferon-gamma production.
*   **Interleukin-13 (IL-13):** Produced by TH2 cells, it cooperates with IL-4 in allergic inflammation and plays a notable role as an autocrine stimulator for Reed-Sternberg cells in [[Hodgkin lymphoma]], promoting fibrogenesis.

### Summary of Key Interleukins

| Interleukin | Primary Source | Principal Actions |
| :--- | :--- | :--- |
| **IL-1** | Macrophages, endothelial cells | Fever, acute-phase response, fibroblast proliferation, increased endothelial adhesion |
| **IL-4** | TH2 cells, mast cells | Anti-inflammatory, stimulates IgE, alternative macrophage activation |
| **IL-5** | TH2 cells | Recruitment, growth, and activation of eosinophils |
| **IL-6** | Macrophages, T lymphocytes | Fever, massive stimulation of hepatic acute-phase proteins |
| **IL-8** | Macrophages, endothelial cells | Potent chemotaxis for neutrophils |
| **IL-10** | Macrophages, [[T cells]] | Potent anti-inflammatory; suppresses Th1 cells and macrophage function |
| **IL-12** | Macrophages, dendritic cells | Differentiation of TH1 cells, stimulation of [[Cell Mediated Immunity#Cell-Mediated Immunity\|cell-mediated immunity]] |

### 💡 Mnemonic for High-Yield Interleukins
To easily recall the primary functions of the most frequently tested interleukins in inflammation:
**"1, 6 Fever Mix; 8 Navigates; 4, 5 Allergies Create; 10 Terminates"**
*   **1, 6 Fever Mix:** **IL-1** and **IL-6** cause fever and acute-phase reactions.
*   **8 Navigates:** **IL-8** navigates/attracts neutrophils.
*   **4, 5 Allergies Create:** **IL-4** and **IL-5** drive Th2 responses, eosinophils, and allergies.
*   **10 Terminates:** **IL-10** terminates the inflammatory response (anti-inflammatory).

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
