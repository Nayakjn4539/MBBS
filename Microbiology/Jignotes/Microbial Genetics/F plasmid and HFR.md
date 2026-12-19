---
status: pending
tags: []
subject: Microbiology
topic: Microbial Genetics
up: 72
---

# F plasmid and HFR

### F Plasmid and Hfr in Microbial Genetics

#### The F Plasmid (Fertility Factor)

In bacterial genetics, `plasmids are extrachromosomal, autonomously replicating circular `DNA molecules. One of the most clinically and genetically significant types is the `F plasmid (Fertility plasmid or F factor).

- **Function:** The `F plasmid` carries genes that code for the expression of sex pili (singular: pilus), which are essential for forming a `conjugation tube or [[cytoplasmic bridge]] during `bacterial conjugation.
- **Classification:** It is classified as a conjugative plasmid (or self-transmissible plasmid) because it has the inherent ability to transfer itself from one `bacterial cell to another.
- **Role as an Episome:** In some instances, the `F plasmid` can integrate directly into the `host chromosome of the bacteria. When a plasmid integrates into `chromosomal DNA and replicates alongside it, it is referred to as an `episome.

> [!warning] Diagram Alert
> simple flowchart showing a circular bacterial chromosome and a smaller circular f plasmid inside a bacterial cell

---

#### Bacterial Conjugation (F+ x F- Mating)

`Bacterial conjugation` is a mechanism of horizontal gene transfer that requires direct cell-to-cell contact.

**Mechanism of Simple Conjugation:**

1.  **Contact:** An F+ cell (donor containing the `F plasmid`) makes contact with an `F- cell (recipient lacking the plasmid) via a `sex pilus.
2.  **Bridge Formation:** The pilus retracts, pulling the cells together to form a `cytoplasmic bridge`.
3.  **DNA Nicking and Transfer:** One strand of the circular `F plasmid` is nicked. Strand elongation at the 3' end displaces the 5' end, driving the single strand into the bridge and toward the `recipient cell.
4.  **Replication:** As the single strand enters the `F- cell`, a complementary strand is synthesized.
5.  **Completion:** The `F- cell` now possesses a complete, double-stranded `F plasmid` and becomes an `F+ cell` capable of further conjugation.

---

#### High Frequency of Recombination (Hfr)

An Hfr cell (High Frequency of Recombination cell) is created when the `F plasmid`becomes fully integrated into the`bacterial chromosome. Because the plasmid is now part of the host genome, the `Hfr cell`can transfer copies of`chromosomal genes to a recipient.

**Mechanism of Hfr x F- Conjugation:**

1.  **Initiation:** The `Hfr cell` connects to an `F- cell` via the `sex pilus`.
2.  **Transfer:** The integrated `F factor initiates replication, but because it is attached to the `chromosomal DNA`, replication continues into the `host chromosome`. The `donor DNA (containing both plasmid and chromosomal sequences) begins transferring into the `recipient cell`.
3.  **Dis-integration/Breakage:** The cytoplasmic connection usually breaks before the entire massive `bacterial chromosome` can be transferred.
4.  **Recombination:** The transferred fragment of `donor DNA` is incorporated into the `recipient chromosome via crossover (homologous recombination).
5.  **Result:** The recipient cell acquires new genetic characteristics (becoming a recombinant F- cell) but generally remains F- because the final segment of the `F plasmid` necessary for fertility is rarely transferred before the connection breaks.

> [!warning] Diagram Alert
> illustration comparing f+ x f- conjugation resulting in two f+ cells versus hfr x f- conjugation resulting in a recombinant f- cell

_Mnemonic for Hfr Conjugation:_
**HFR** = **H**ost **F**ragment **R**ecombines (Reminds you that a fragment of the host's chromosome is transferred and recombines, rather than just the plasmid).

---

#### Variations: The F' (F-prime) Plasmid

Sometimes, the integrated `F plasmid` in an `Hfr cell` improperly excises itself from the `bacterial chromosome`.

- When it disintegrates, it accidentally carries a small piece of the adjacent `chromosomal DNA` with it.
- This modified plasmid is called an **F' (F-prime) plasmid**.
- During conjugation, the `F' plasmid is replicated and transferred to a recipient, delivering both the fertility factor and the attached `bacterial genes.

---

#### Summary Table of Conjugation Cell Types

| **Cell Type** | **Status of F Plasmid**                                     | **Result of Conjugation with F- Cell**                                         |
| :------------ | :---------------------------------------------------------- | :----------------------------------------------------------------------------- |
| **F+ Cell**   | Separate, autonomously replicating `plasmid                 | Recipient becomes an `F+ cell`                                                 |
| **Hfr Cell**  | Integrated into the `bacterial chromosome` (`episome`)      | Recipient becomes a `recombinant F- cell` (acquires new genes but remains F-)  |
| **F' Cell**   | Separate `plasmid` carrying a fragment of `chromosomal DNA` | Recipient becomes an F' cell (acquires plasmid and specific chromosomal genes) |
| **F- Cell**   | Lacks the `F plasmid`                                       | Acts only as a recipient                                                       |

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
