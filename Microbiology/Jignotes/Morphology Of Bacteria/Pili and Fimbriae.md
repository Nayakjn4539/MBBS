---
status: pending
tags: []
subject: Microbiology
topic: Morphology Of Bacteria
up: 41
---

# Pili and Fimbriae

### Chemical Nature and Structure

Pili and fimbriae are fine, hair-like, proteinaceous surface appendages that extend from the [[cell membrane]] through the cell wall into the external environment. They are structurally distinct from [[flagella]], being shorter, straighter, and significantly thinner.

*   **Chemical Composition:** They are composed of a structural protein called pilin.
*   **Antigenicity:** The pilin protein is highly antigenic and stimulates the production of specific [[Antibody]] by the host immune system.
*   **Dimensions:** They typically measure about 0.5 µm in length and less than 10 nm in thickness.

> [!warning] Diagram Alert
> structure of a typical bacterial cell showing short, numerous fimbriae and a longer, single sex pilus extending from the bacterial cell surface

### Types of Pili and Fimbriae

Based on their function, morphology, and number, these appendages are classified into two major categories:

| Feature | Common Pili (Fimbriae) | Sex Pili (F Pili) |
| :--- | :--- | :--- |
| **Quantity per cell** | Hundreds per cell (typically 100-500) | Only 1 to 10 per cell |
| **Size** | Shorter and thinner | Longer, larger, and thicker |
| **Genetic Control** | Encoded by the bacterial chromosome | Encoded by extrachromosomal genetic elements like the F plasmid (fertility factor) |
| **Primary Function** | Mediate adhesion to host cells and environmental surfaces | Mediate bacterial conjugation (transfer of genetic material) |
| **Presence** | Found on both "male" and "female" bacteria | Found only on "male" bacteria (F+ bacteria) |

### Functions

*   **Adhesion (Colonization):** This is the most crucial function of fimbriae. They act as colonization antigens by binding to specific receptor molecules (such as [[glycolipids]] and [[glycoproteins]]) on host cells. This prevents the bacteria from being washed away by mucosal secretions or urine flow.
*   **Bacterial Conjugation:** Sex pili form a hollow conjugation tube connecting a donor bacterium to a recipient bacterium, facilitating the horizontal transfer of [[DNA]] (usually plasmids).
*   **Evasion of Phagocytosis:** Similar to a bacterial capsule, the presence of pili can inhibit the phagocytic ability of polymorphonuclear leukocytes (white blood cells).
*   **Hemagglutination:** Many fimbriated bacteria (e.g., [[Escherichia coli]], [[Klebsiella]]) strongly agglutinate the red blood cells of specific animals like guinea pigs and fowl. 
*   **Twitching Motility:** Specifically, Type IV pili are capable of retracting and extending, producing a jerky, twitching movement across solid surfaces.

*Mnemonic to remember the functions of Pili:* **PILI**
*   **P** - **P**lasmid transfer (via Conjugation by Sex Pili)
*   **I** - **I**nfection and colonization (Adhesion to host tissues)
*   **L** - **L**eukocyte evasion (Inhibits phagocytosis)
*   **I** - **I**mmunogenicity (Antigenic variation to escape antibodies)

### Demonstration Techniques

Because they are extremely thin, pili cannot be visualized using standard light microscopy. 
*   **Electron Microscopy:** The definitive method for direct visualization of the structure and arrangement of pili.
*   **Hemagglutination Test:** An indirect method used for detecting fimbriae. Mixing fimbriated bacteria with specific [[Red Cells|erythrocytes]] causes visible clumping. This reaction can often be specifically inhibited by adding carbohydrates like D-mannose (mannose-sensitive hemagglutination).

### Clinical Significance

*   **Crucial Virulence Factor:** Without pili, many pathogenic bacteria lose their ability to establish an infection. For example, the virulence of [[Neisseria gonorrhoeae]] depends entirely on its pili, which allow it to adhere to the urogenital mucosa and resist flushing by urine.
*   **Enteropathogenic infections:** Strains of Escherichia coli use specific colonization antigens (a type of pili) to adhere to the intestinal epithelium and subsequently secrete enterotoxins causing diarrhea. Both the pili and the toxins are genetically determined by transmissible plasmids.
*   **Antigenic Variation:** To evade the host's immune response, some bacteria (like *Neisseria gonorrhoeae*) can repeatedly change the antigenic structure of their pilin proteins. Antibodies produced against the initial type of pili will not protect against the new variant, making vaccine development very difficult and allowing chronic or repeated infections.

### Exceptions or Special Cases

*   **Gram-negative dominance:** Pili and fimbriae are predominantly and classically found on Gram-negative bacteria (e.g., *E. coli*, *Neisseria*, *Pseudomonas*). 
*   **Gram-positive exceptions:** They are virtually absent in most Gram-positive bacteria. However, rare exceptions exist where specialized pili-like structures are present, such as in [[Streptococcus pyogenes]] (which uses M protein and lipoteichoic acid on fimbria-like structures for adhesion) and some species of Corynebacterium (like *Corynebacterium renale*).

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
