---
status: pending
tags: []
subject: Biochemistry
topic: Dna
up: 732
---

# Base Excision Repair

### Base Excision Repair (BER)

Base Excision Repair is a highly conserved cellular mechanism that continuously protects the genome by repairing damaged DNA. It is specifically responsible for identifying and removing small, non-helix-distorting base lesions that occur throughout the cell cycle.

#### Indications for Base Excision Repair

This pathway is activated in response to single-base damage resulting from spontaneous alteration, chemicals, or radiation. Common triggers that necessitate BER include:

- **Deamination:** Spontaneous loss of an amino group, converting normal bases into abnormal forms. For example, cytosine deaminates to uracil, adenine to hypoxanthine, and guanine to xanthine.
- **Alkylation and Methylation:** Inappropriate addition of methyl or alkyl groups to bases.
- **Oxidation:** Damage caused by reactive oxygen species (ROS) modifying the bases.
- **Depurination:** Spontaneous hydrolytic cleavage of a purine base from the sugar-phosphate backbone, occurring approximately 10,000 times per cell per day.

#### Step-by-Step Mechanism of BER

The repair pathway is a highly coordinated, sequential multi-enzyme process:

1.  **Base Removal:** A lesion-specific DNA glycosylase recognizes the altered base and hydrolytically cleaves the `N-glycosyl bond that links the base to the deoxyribose sugar.
    - _Note:_ The sugar-phosphate backbone remains intact during this initial step.
2.  **Creation of an AP Site:** The removal of the base leaves behind an abasic sugar, which is known as an `AP site (apurinic or apyrimidinic site).
3.  **Incision of the Backbone:** An AP endonuclease recognizes the missing base and makes an endonucleolytic cut just to the 5'-side of the `AP site`.
4.  **Sugar Removal:** An AP lyase (or `deoxyribose phosphate lyase) cleaves the 3'-side of the `AP site` to remove the residual base-free sugar phosphate molecule. This leaves a single-nucleotide gap with a free 3'-hydroxyl group.
5.  **Gap Filling:** A [[DNA polymerase]] (such as `DNA polymerase I in prokaryotes) utilizes the free 3'-hydroxyl end to synthesize and insert the correct complementary nucleotide into the gap.
6.  **Ligation:** Finally, `DNA ligase seals the remaining nick by forming a new phosphodiester bond, fully restoring the integrity of the `DNA double helix.

> [!warning] Diagram Alert
> flowchart showing the sequential steps of base excision repair from damaged base recognition by dna glycosylase to final sealing by dna ligase

#### Key Enzymes in Base Excision Repair

| Enzyme                          | Specific Function                                                                     |
| :------------------------------ | :------------------------------------------------------------------------------------ |
| **DNA glycosylase**             | Recognizes the damaged base and cleaves the `N-glycosyl bond` to form an `AP site`.   |
| **AP endonuclease**             | Cuts the sugar-phosphate backbone at the 5'-side of the `AP site`.                    |
| **Deoxyribose phosphate lyase** | Removes the single, base-free sugar residue (acts at the 3'-side).                    |
| **DNA polymerase**              | Fills the resulting single-nucleotide gap with the correct, complementary nucleotide. |
| **DNA ligase**                  | Seals the remaining nick in the sugar-phosphate backbone.                             |

#### Mnemonic to Remember the Sequence of Enzymes

_Remember:_ **G**reat **E**nzymes **P**rotect **L**ife

- **G** = `DNA Glycosylase` (Removes the defective base)
- **E** = `AP Endonuclease` (Cuts the backbone)
- **P** = `DNA Polymerase` (Fills the gap)
- **L** = `DNA Ligase` (Seals the nick)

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
