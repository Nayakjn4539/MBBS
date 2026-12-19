---
status: pending
tags: []
subject: Microbiology
topic: General Bacteriology
up: 109
---

# Bacterial Exotoxins

### General Properties of Bacterial Exotoxins

[[Mechanisms of Bacterial Injury#Exotoxins|Exotoxins]] are highly potent, heat-labile [[Protein|proteins]] or polypeptides with molecular weights ranging from 10,000 to 900,000. They are primarily produced and actively secreted into the surrounding medium by living Gram-positive bacteria, although some Gram-negative bacteria also produce them. 

**Key Characteristics:**
*   **High Potency:** They are among the most poisonous substances known and are lethal even in minute amounts. For example, a single microgram of tetanus exotoxin can kill an adult human.
*   **Tissue Specificity:** They possess highly specific pharmacological actions on particular tissues, such as neurotoxins affecting the [[central nervous system]].
*   **Antigenicity:** Exotoxins are highly antigenic and vigorously stimulate the immune system to produce neutralizing [[Antibody]] called antitoxins.
*   **Toxoid Conversion:** Treatment with dilute formaldehyde, acidic pH, or prolonged storage can convert them into toxoids. A toxoid has lost its toxicity but retains its antigenicity, making it highly useful for formulating vaccines (e.g., tetanus toxoid and diphtheria toxoid).
*   **Fever:** Unlike [[Mechanisms of Bacterial Injury#Endotoxins|endotoxins]], exotoxins typically do not produce [[fever]] in the host.

> [!warning] Diagram Alert
> General structure of an A-B bacterial exotoxin showing the Active and Binding subunits interacting with a host cell membrane receptor

### Structure and Genetic Control

**A-B Subunit Structure:**
Most exotoxins possess a binary structure composed of two polypeptide fragments:
*   **Fragment B (Binding):** Responsible for recognizing and binding to specific glycolipid or glycoprotein receptors on the host cell membrane, facilitating the entry of the active subunit.
*   **Fragment A (Active):** The subunit containing the enzymatic activity responsible for the intracellular toxic effect.

**Genetic Elements:**
The genes encoding exotoxin production are often located on extrachromosomal mobile genetic elements rather than the main bacterial chromosome:
*   **Plasmids:** e.g., [[Tetanus (General and Neonatal)|Tetanospasmin]] produced by *[[Clostridium tetani]]* is encoded by a plasmid.
*   **Temperate Bacteriophages:** e.g., [[Diphtheriae toxin|Diphtheria toxin]] is produced only by strains of *[[Corynebacterium diphtheriae]]* that are lysogenized with a specific $\beta$-corynephage carrying the *tox* gene.

---

### IMPORTANT EXCEPTIONS in Exotoxins

While exotoxins generally follow the rules of being heat-labile and actively secreted, there are critical exceptions heavily tested in medical examinations:

1.  **Exceptions to Heat Lability (Heat-Stable Exotoxins):**
    *   While most exotoxins are destroyed by heating at 60°C, **staphylococcal enterotoxin** (produced by *[[Staphylococcus aureus]]*) and the **heat-stable toxin (ST)** (produced by *[[Escherichia coli]]*) are highly resistant to heat.
    *   *Note:* The enterotoxin of *S. aureus* resists boiling for 30 minutes, allowing it to easily cause [[food poisoning]] even in cooked foods.

2.  **Exceptions to Active Secretion:**
    *   Most exotoxins are actively secreted by living bacteria into the extracellular environment.
    *   **[[Botulinum toxin]]** (produced by *[[Clostridium botulinum]]*) is a major exception. It is synthesized as an intracellular protoxin and is only released into the surrounding environment upon the autolysis and death of the bacterial cell.

---

### Important Bacterial Exotoxins and Their Mechanisms

| Bacterial Species | Exotoxin Name | Mechanism of Action / Clinical Effect |
| :--- | :--- | :--- |
| *Staphylococcus aureus* | [[Clostridium Perfringens#Enterotoxin\|Enterotoxin]], Toxic shock syndrome toxin (TSST) | Act as [[superantigens]]; non-specifically stimulate T cells to release massive amounts of [[Cytokines\|cytokines]]. |
| *[[Streptococcus pyogenes]]* | Streptococcal pyrogenic exotoxin | Acts as a superantigen leading to massive cytokine release. |
| *Corynebacterium diphtheriae* | Diphtheria toxin | Inhibits protein synthesis by transferring an ADP-ribosyl group to elongation factor-2 (EF-2), inactivating it. |
| *[[Bacillus anthracis]]* | Anthrax toxin (Lethal factor & Edema factor) | Increases intracellular cAMP causing severe [[edema]]; lethal factor causes [[tissue necrosis]] and [[cell death]]. |
| *Clostridium tetani* | Tetanospasmin | A powerful neurotoxin that inhibits the release of inhibitory neurotransmitters ([[Gamma-Aminobutyric Acid\|GABA]] and [[glycine]]), leading to spastic paralysis. |
| *Clostridium botulinum* | Botulinum toxin | A neurotoxin that prevents the release of excitatory neurotransmitters ([[acetylcholine]]) at the neuromuscular junction, leading to flaccid paralysis. |

---

### Mnemonic for Phage-Mediated Toxins

To remember which vital bacterial exotoxins are encoded by a bacteriophage (via lysogenic conversion), use the mnemonic **ABCDE**:

*   **A** = **A** (Shiga) toxin / A-like toxins
*   **B** = **B**otulinum toxin (Types C and D)
*   **C** = **C**holera toxin
*   **D** = **D**iphtheria toxin
*   **E** = **E**rythrogenic toxins (produced by *Streptococcus pyogenes*)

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
