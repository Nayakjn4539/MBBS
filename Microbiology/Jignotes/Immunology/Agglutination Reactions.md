---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 355
---

# Agglutination Reactions

### Definition and Principle

An agglutination reaction occurs when a particulate antigen (such as an entire bacterial cell, red blood cell, or latex bead) reacts with a specific [[Antibody]], resulting in visible clumping or aggregation. 

*   **Most Efficient Antibody:** [[IgM]] (IgM) is the most efficient antibody class for producing agglutination reactions due to its pentameric structure and high valency.
*   **Prozone Phenomenon:** A false-negative result that occurs due to antibody excess. In high concentrations of Antibody, the lattice network fails to form properly, preventing visible agglutination. This is overcome by performing serial dilutions of the patient serum.

> [!warning] Diagram Alert
> Schematic comparing normal agglutination lattice formation with the prozone phenomenon (antibody excess) showing unlinked antigen-antibody complexes

---

### Classification of Agglutination Reactions

Agglutination reactions are broadly classified based on the nature of the antigen and the method of demonstration.

#### 1. Direct Agglutination
In direct agglutination, the [[antigen]] naturally exists on the surface of the particle (e.g., bacterial cells or host cells).

*   **Slide Agglutination:** 
    *   Used for rapid, presumptive identification of a pathogen or blood typing.
    *   A drop of antiserum is added to a bacterial suspension on a glass slide. A positive result shows visible clumping.
    *   **Examples:** Bacterial serotyping (e.g., [[Enteric Fever|Salmonella]] or [[Shigella]] typing) and [[ABO blood group system]] testing.
*   **Tube Agglutination:** 
    *   A quantitative method where serial dilutions of patient serum are mixed with a standardized antigen suspension in test tubes.
    *   Provides the antibody titer, which is the highest dilution showing visible agglutination.
*   **Microscopic Agglutination:**
    *   Agglutination is observed under a microscope rather than by the naked eye.
    *   **Example:** Microscopic agglutination test (MAT) used specifically for diagnosing [[Leptospirosis]] caused by [[Leptospirosis\|Leptospira interrogans]].

#### 2. Passive Agglutination (Particle Agglutination)
In passive agglutination, a soluble antigen is artificially coated onto a carrier particle to make the reaction visible.

*   **Latex Agglutination Test:** 
    *   Uses latex beads coated with specific Antibody to detect soluble microbial antigens in body fluids (like [[cerebrospinal fluid]]).
    *   **Applications:** Rapid detection of capsular antigens for pyogenic meningitis agents.
    *   *Mnemonic for organisms detected:* **CHaMP** 
        *   **C** - [[Cryptococcus neoformans]]
        *   **H** - [[Haemophilus influenzae]]
        *   **M** - Meningococcus ([[Neisseria meningitidis]])
        *   **P** - Pneumococcus (Streptococcus pneumoniae)
*   **Coagglutination:** 
    *   Utilizes [[Staphylococcus aureus]] cells rich in Protein A.
    *   Protein A binds the Fc portion of IgG antibodies, leaving the Fab regions free to capture specific antigens.

#### 3. Hemagglutination
Reactions involving the clumping of red blood cells ([[Red Cells|RBCs]]).

*   **Direct Hemagglutination:**
    *   Paul-Bunnell test: Detects heterophile antibodies that agglutinate sheep or horse erythrocytes in patients with [[Infectious mononucleosis]] caused by [[Epstein-Barr virus]] (EBV).
    *   **Cold Agglutinins Test:** Detects IgM autoantibodies that agglutinate human RBCs at 4°C but not at 37°C. Used in diagnosing [[Atypical pneumonia]] caused by [[Mycoplasma pneumoniae]].
*   **Hemagglutination Inhibition (HAI) Test:**
    *   Certain viruses possess hemagglutinin antigens that naturally clump RBCs. 
    *   If specific antiviral Antibody are present in the patient serum, they neutralize the virus, *inhibiting* the expected viral hemagglutination.
    *   **Example:** Used for the diagnosis of [[Influenza virus]] and [[Rubella virus]] infections.

> [!warning] Diagram Alert
> Flowchart detailing the steps of a Hemagglutination Inhibition Assay (HAI) showing the virus, antibody, red blood cells, and the resulting inhibition vs. agglutination

---

### Key Clinical Tube Agglutination Tests

| **Test Name** | **Target Disease / Pathogen** | **Diagnostic Highlights / Reaction Appearance** |
| :--- | :--- | :--- |
| **Widal test** | Enteric fever ([[Typhoid fever]]) caused by Salmonella Typhi | Uses **TO** and **TH** antigens. <br>• **O agglutination:** Produces compact, granular, chalky clumps (disc-like pattern).<br>• **H agglutination:** Produces large, loose, fluffy cotton-woolly clumps. |
| **Weil-Felix test** | [[Rickettsial infections]] (e.g., [[Typhus]], [[Rocky Mountain spotted fever]]) | A heterophile agglutination test using non-motile strains of Proteus vulgaris (OX19, OX2) and Proteus mirabilis (OXK) antigens that cross-react with Rickettsia antibodies. |
| **Standard agglutination test (SAT)** | [[Brucellosis]] (Undulant fever) caused by Brucella species | A titer of > 1:160 is considered significant. Serial dilutions must be performed to avoid false negatives from the prozone phenomenon. |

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
