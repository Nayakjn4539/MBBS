---
status: pending
tags: []
subject: Pathology
topic: Infectious Diseases
up: 255
---

# Mechanisms of Bacterial Injury

Bacterial damage to host tissues is a complex process dependent on the pathogen's ability to adhere to host cells, invade tissues, and deliver destructive toxins. These capabilities are dictated by specific virulence genes that encode disease-causing proteins.

### 1. Bacterial Adherence
Before causing injury, bacteria must successfully attach to host surfaces to avoid mechanical clearance.
*   **Adhesins:** Pathogens utilize surface proteins called adhesins to bind specifically to host receptors.
*   **Pili and Fimbriae:** Many bacteria possess pili, which are filamentous, hair-like projections on the bacterial surface that function as potent adhesins to establish initial contact.

### 2. Cellular Invasion and Intracellular Survival
Following adherence, many pathogens forcibly enter host cells or disrupt normal cellular machinery to facilitate survival and replication.
*   **Intracellular Parasitism:** Obligate intracellular bacteria (such as *Chlamydia trachomatis*) must replicate inside host cells, heavily relying on the host for [[adenosine triphosphate]] and [[amino acids]]. Facultative intracellular bacteria (such as *Listeria monocytogenes*) can escape the phagolysosome using pore-forming proteins like listeriolysin O to survive in the [[cytoplasm]].
*   **Type III Secretion Systems:** Certain Gram-negative bacteria employ a needle-like structure to inject bacterial proteins directly into the host cytoplasm. For example, *Yersinia pestis* possesses a plasmid-borne Yop virulon encoding a type III secretion system that injects Yops into the host, thereby paralyzing actin polymerization and preventing [[Phagocytosis|phagocytosis]].

### 3. Toxin-Mediated Injury
Toxins are major determinants of bacterial virulence and are broadly categorized into endotoxins and exotoxins.

#### Exotoxins
[[Mechanisms of Bacterial Injury#Exotoxins|Exotoxins]] are secreted bacterial proteins that directly mediate cellular injury and disease. They operate via several distinct mechanisms:
*   **Tissue-Degrading Enzymes:** Bacteria secrete proteases, hyaluronidases, coagulases, and fibrinolysins that break down the [[Pathogenesis of Atherosclerosis|extracellular matrix]] and host tissues to promote bacterial spread. 
    *   *Staphylococcus aureus* secretes exfoliative toxins that degrade proteins holding [[keratinocytes]] together, causing [[staphylococcal scalded skin syndrome]].
    *   *Clostridium perfringens* secretes collagenase and hyaluronidase to rapidly degrade tissue in gangrene.
*   **A-B Toxins:** These bimolecular toxins contain a binding (B) subunit that dictates cellular tropism and an active (A) subunit that alters intracellular pathways. 
    *   *Corynebacterium diphtheriae* releases a phage-encoded A-B toxin that causes the ADP-ribosylation of elongation factor-2 (EF-2), permanently blocking protein synthesis and killing the cell. 
    *   *Bacillus anthracis* secretes anthrax toxins functioning via an edema factor and lethal factor.
*   **Membrane-Damaging Toxins:** These exotoxins disrupt cellular integrity by forming pores or enzymatically cleaving membrane lipids. 
    *   *Streptococcus pneumoniae* secretes pneumolysin, which inserts into host cell membranes and triggers cell lysis.
    *   *Clostridium perfringens* produces alpha-toxin, a potent phospholipase that degrades lecithin in cell membranes, destroying [[Red Cells|erythrocytes]] and muscle cells leading to myonecrosis.

> [!warning] Diagram Alert
> flowchart illustrating the mechanism of A-B exotoxins entering a host cell via receptor-mediated endocytosis and the A-subunit actively inhibiting cellular protein synthesis

#### Endotoxins
[[Mechanisms of Bacterial Injury#Endotoxins|Endotoxins]] are structural components of the bacterial cell wall, most notably the lipopolysaccharide found in Gram-negative bacteria.
*   **Immune Hyperactivation:** Microbial cell wall constituents engage Toll-like receptors on cells of the [[Natural Killer Cells|innate immune system]].
*   **Cytokine Storm:** Ligation of these receptors activates the transcription factor nuclear factor-kappa B, resulting in the massive systemic release of proinflammatory cytokines such as tumor necrosis factor and [[Cytokines|interleukin-1]].
*   **Systemic Collapse:** The overwhelming systemic inflammatory response leads to widespread endothelial injury, disseminated intravascular coagulation, and ultimately [[septic shock]].

### 4. Host-Mediated Immune Injury
In many bacterial infections, the pathogen itself causes minimal direct toxicity; instead, the robust host immune response is responsible for the associated tissue destruction.
*   **Suppurative Inflammation:** Pyogenic bacteria secrete chemoattractants that recruit dense infiltrates of [[Leukocyte Classification#Neutrophils|neutrophils]]. Enzymes and [[reactive oxygen species]] released from dying neutrophils cause massive collateral tissue damage, resulting in liquefactive necrosis and the formation of pus.
*   **Autoimmune Cross-Reactivity:** The immune system may generate antibodies against bacterial antigens that inadvertently attack normal host structures. For example, antibodies against the streptococcal M protein of *Streptococcus pyogenes* cross-react with cardiac proteins, leading to [[rheumatic heart disease]].
*   **Immune Complex Deposition:** Circulating antigen-antibody complexes can deposit in sensitive vascular beds. In poststreptococcal glomerulonephritis, immune complexes lodge in the renal glomeruli, inciting a severe inflammatory response.

### Summary of Key Bacterial Exotoxins

| Bacterium | Toxin Name | Primary Mechanism of Action |
| :--- | :--- | :--- |
| *Corynebacterium diphtheriae* | [[Diphtheriae toxin\|Diphtheria toxin]] | ADP-ribosylation of EF-2, blocking protein synthesis |
| *Clostridium perfringens* | Alpha-toxin | Phospholipase action degrading lecithin in cell membranes |
| *Streptococcus pneumoniae* | Pneumolysin | Inserts into cell membranes, leading to direct cell lysis |
| *Staphylococcus aureus* | Exfoliative toxins | Cleavage of epidermal adhesive proteins causing blistering |
| *Bacillus anthracis* | Anthrax toxins | Edema factor and lethal factor causing tissue necrosis and fluid extravasation |

### Mnemonic for Bacterial Virulence Factors
To remember the mechanisms bacteria use to establish infection and cause injury, use the acronym **A TIE**:
*   **A**dherence (via pili and adhesins)
*   **T**oxins (release of exotoxins and endotoxins)
*   **I**nvasion (intracellular replication and type III secretion systems)
*   **E**vasion of host immunity (capsules, disrupting phagocytosis)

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
