---
status: pending
tags: []
subject: Biochemistry
topic: Dna
up: 725
---
# DNA Replication

### Overview of DNA Replication

*   **Definition**: The process by which the base sequence present in the parent DNA strand is copied to a daughter strand, thereby passing genetic information from parent to progeny.
*   **Phase**: Occurs during the [[Cell Cycle|S phase]] of the cell cycle.
*   **Direction**: The new strand is always synthesized in the **5' to 3' direction**.
*   **Template Reading**: The template strand is read in the **3' to 5' direction**.
*   **Semiconservative Nature**: Half of the parent strand is conserved in the daughter DNA. This was famously proved by the Meselson and Stahl experiment.
*   **Bidirectional**: Replication proceeds in both directions simultaneously from the origin of replication.
*   **Semidiscontinuous**: Synthesis is continuous on one strand (the Leading strand) and discontinuous on the other (the Lagging strand).
*   **Primer Requirement**: DNA polymerases cannot initiate synthesis *de novo*; they require a short RNA primer to provide a free 3'-OH group.

> [!warning] Diagram Alert
> semiconservative model of dna replication showing parent strands separating and new daughter strands forming

---

### Enzymes Involved in DNA Replication

| Enzyme/Protein | Function |
| :--- | :--- |
| **Helicase** | ATP-driven processive unwinding of the double-stranded DNA helix. |
| **Single Strand Binding protein (SSB)** | Binds to single-stranded DNA to prevent premature reannealing of the separated strands. In humans, this is called Replication Protein A (RPA). |
| **[[Topoisomerase-1 Inhibitors\|Topoisomerase]]** (e.g., DNA Gyrase) | Relieves torsional strain (supercoiling) that results from helicase-induced unwinding ahead of the replication fork. Acts as a nicking-resealing enzyme. |
| **DNA Primase** | Initiates the synthesis of short RNA primers complementary to the DNA template. It is a DNA-dependent RNA polymerase. |
| **[[DNA Polymerase]]** | Catalyzes the chemical reaction of deoxynucleotide polymerization. Synthesizes DNA only in the 5' to 3' direction and often possesses proofreading (exonuclease) activity. |
| **DNA Ligase** | Seals the single-strand nick between the nascent chain and [[DNA Replication\|Okazaki fragments]] on the lagging strand using energy from ATP. |

*Mnemonic to remember the core replication enzymes:*
**H**elicase, **S**SB, **T**opoisomerase, **P**rimase, **P**olymerase, **L**igase
> "**H**ow **S**mart **T**eachers **P**repare **P**erfect **L**essons"

#### Prokaryotic vs. Eukaryotic DNA Polymerases

**Prokaryotic DNA Polymerases**
*   **DNA Polymerase I**: Removes the RNA primer utilizing its 5' to 3' exonuclease activity and fills the resulting gap with DNA. It also has 3' to 5' proofreading activity. It is often referred to as *Kornberg's enzyme*.
    *   *Note*: The Klenow fragment is DNA Polymerase I with its 5' to 3' exonuclease activity removed, retaining only polymerization and proofreading functions.
*   **DNA Polymerase II**: Primarily involved in high-fidelity DNA repair.
*   **DNA Polymerase III**: The main replicative enzyme. It is highly processive, responsible for synthesizing both the leading strand and Okazaki fragments. It contains 3' to 5' proofreading activity.

**Eukaryotic DNA Polymerases**
*   **DNA Polymerase α**: Contains intrinsic Primase activity. Initiates DNA synthesis by creating an RNA primer followed by a short stretch of DNA.
*   **DNA Polymerase β**: Principally involved in DNA repair (base excision repair).
*   **DNA Polymerase γ**: Responsible for [[Mitochondrial DNA]] replication.
*   **DNA Polymerase δ**: Highly processive enzyme responsible for synthesizing the Lagging strand and Okazaki fragments. Has 3' to 5' proofreading activity.
*   **DNA Polymerase ε**: Highly processive enzyme responsible for synthesizing the Leading strand. Has 3' to 5' proofreading activity.

---

### Steps of DNA Replication

#### 1. Identification of the Origin of Replication (ori)
*   Replication begins at fixed points on the chromosome called the **origin of replication** (ori).
*   Prokaryotes typically have a single circular origin (e.g., *oriC* in *E. coli*), while Eukaryotes have multiple origins to speed up the process across massive linear chromosomes (e.g., Autonomous Replicating Sequence or ARS in yeast).
*   An AT-rich sequence (which contains only 2 hydrogen bonds per base pair) adjacent to the ori facilitates initial DNA unwinding/melting.

#### 2. Unwinding of DNA and Formation of Replication Fork
*   **Helicase** binds and unwinds the double helix, separating the two strands.
*   This unwinding creates a "replication bubble" containing two Y-shaped structures called **replication forks** that move in opposite directions (bidirectionally).
*   **Single Strand Binding protein** binds to the newly separated single strands to prevent them from snapping back together.
*   The unwinding introduces positive supercoils ahead of the fork, which are relieved by **Topoisomerase** (by making transient nicks in the DNA backbone).

> [!warning] Diagram Alert
> dna replication fork showing helicase unwinding the dna, topoisomerase ahead of the fork, and single strand binding proteins attached to separated strands

#### 3. Synthesis of RNA Primer
*   DNA Polymerase cannot initiate DNA synthesis *de novo*; it requires a free 3'-OH group to add the first nucleotide.
*   **DNA Primase** (or DNA Polymerase α in eukaryotes) synthesizes a short RNA primer (about 10-200 nucleotides long) complementary to the DNA template.

#### 4. Initiation and Elongation
Because DNA synthesis strictly occurs in the 5' to 3' direction, the two antiparallel template strands must be replicated differently:

*   **Leading strand synthesis**:
    *   The template strand oriented 3' to 5' allows continuous synthesis advancing toward the replication fork.
    *   Requires only one initial RNA primer.
    *   Synthesized continuously by **DNA Polymerase III** (prokaryotes) or **DNA Polymerase ε** (eukaryotes).
*   **Lagging strand synthesis**:
    *   The template strand oriented 5' to 3' must be replicated discontinuously, moving away from the replication fork.
    *   Requires multiple RNA primers as the fork opens.
    *   Synthesized as short segments called **Okazaki fragments** by **DNA Polymerase III** (prokaryotes) or **DNA Polymerase δ** (eukaryotes).

#### 5. Proofreading
*   As DNA Polymerase adds nucleotides, it checks for proper base pairing. If a mismatch occurs, the enzyme utilizes its **3' to 5' exonuclease activity** to pause, excise the incorrect nucleotide, and replace it with the correct one before proceeding.

#### 6. Removal of RNA Primers and Gap Filling
*   **Prokaryotes**: DNA Polymerase I removes the RNA primers using its unique 5' to 3' exonuclease activity and immediately fills the resulting gaps with deoxynucleotides.
*   **Eukaryotes**: The RNA primer is removed by RNase H and Flap endonuclease (FEN1), and the gap is filled by DNA Polymerase δ.

#### 7. Sealing the Nick
*   After the RNA primer is replaced by DNA, a missing phosphodiester bond (a "nick") remains between the adjacent DNA fragments.
*   **DNA Ligase** seals this nick, covalently joining the Okazaki fragments into a continuous, unbroken strand.

---

### [[Telomere]] and [[Telomerase]]

#### The "End Replication Problem"
*   In linear eukaryotic chromosomes, the removal of the extreme 5'-terminal RNA primer on the lagging strand leaves a gap that cannot be filled by DNA polymerase (since there is no upstream 3'-OH available to build upon).
*   Without a compensatory mechanism, chromosomes would progressively shorten with each cell division, eventually leading to cellular senescence (the Hayflick limit).

#### Telomeres
*   To protect essential genetic information, the ends of linear chromosomes are capped with Telomeres.
*   These are non-coding, tandemly repeated sequences (in humans, the repeat sequence is **TTAGGG**).

#### Telomerase
*   **Telomerase** (Telomere Terminal Transferase) is the enzyme tasked with maintaining telomere length.
*   It is a specialized ribonucleoprotein that contains its own internal RNA template.
*   It functions as a **[[Reverse Transcriptase]]** (an RNA-dependent DNA polymerase), extending the 3' end of the parent DNA strand using its internal RNA template.
*   **Presence/Absence**:
    *   Highly active in germline cells, embryonic stem cells, and many [[Molecualr Basis of Cancer|cancer cells]] (contributing to their replicative immortality).
    *   Generally absent or completely inactive in most normal adult somatic cells.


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
