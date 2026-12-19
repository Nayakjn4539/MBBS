---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 89
---

# Proline

### Chemistry and Structure of Proline
* **Unique Identity:** Proline is structurally unique among the 20 standard [[amino acids]] because it is an imino acid.
* **Ring Structure:** The alpha-amino nitrogen forms a rigid five-membered pyrrolidine ring with its own aliphatic side chain. 
* **Amino Group:** Because the nitrogen is part of a ring, it possesses a secondary amino group rather than a primary amino group.
* **Chemical Nature:** It is a highly nonpolar, hydrophobic, and uncharged aliphatic [[amino acid]].

> [!warning] Diagram Alert
> chemical structure of proline showing the five-membered pyrrolidine ring

### Classification
* **Nutritional Requirement:** **Non-essential amino acid** (the human body can synthesize it adequately).
* **Metabolic Fate:** **Glucogenic amino acid**. Its carbon skeleton yields alpha-ketoglutarate, an intermediate of the [[Citric Acid Cycle|TCA cycle]], allowing for the net synthesis of [[glucose]].

### Role in Protein Structure
The rigid geometry of proline greatly influences the three-dimensional conformation of [[Protein|proteins]]:
* **Alpha-Helix Breaker:** In globular proteins, proline disrupts or breaks the alpha helix and beta pleated sheet structures. Its fixed ring limits rotation around the peptide bond, creating "kinks" or bends in the polypeptide chain. 
* **Beta Turns:** It is frequently found in beta-turns (reverse turns), where the polypeptide chain sharply reverses its direction.
* **Collagen Stabilizer:** The restricted geometry perfectly accommodates and stabilizes the unique left-handed triple helix structure of [[Alveolar-Capillary Membrane|collagen]]. Collagen is exceptionally rich in proline and its derivative hydroxyproline.

> **Mnemonic:** 
> **PRO**line makes alpha-helices **PRO**ne to kinks (breaks the helix) but provides the **PRO**per structure for collagen.

### Metabolism of Proline
Proline does not undergo standard [[transamination]] due to its secondary amino group. Its synthesis and degradation revolve around glutamate.

#### 1. Biosynthesis
It is synthesized primarily from glutamate in a pathway that involves reduction and spontaneous cyclization:
1. Glutamate is phosphorylated and then reduced to glutamate 5-semialdehyde.
2. Glutamate 5-semialdehyde spontaneously cyclizes to form **pyrroline-5-carboxylate**.
3. This intermediate is reduced by [[NADPH]] to form proline.

#### 2. Catabolism
The degradation pathway is essentially a reversal of the synthesis pathway, occurring in the [[mitochondria]]:
1. Proline is oxidized by proline dehydrogenase (also called proline oxidase) to **pyrroline-5-carboxylate**.
2. The ring opens non-enzymatically to yield glutamate 5-semialdehyde.
3. Glutamate semialdehyde dehydrogenase oxidizes this intermediate to glutamate.
4. Glutamate is then transaminated or oxidatively deaminated to form alpha-ketoglutarate, which enters the TCA cycle.

> [!warning] Diagram Alert
> flowchart showing the reversible metabolic pathway between glutamate and proline via pyrroline-5-carboxylate

### Post-Translational Modification: Hydroxyproline
After proline is incorporated into a polypeptide chain (specifically procollagen), it undergoes critical post-translational modification.

* **Hydroxylation:** Proline is converted to hydroxyproline by the enzyme prolyl hydroxylase.
* **Cofactors Required:** This reaction strictly requires molecular oxygen, [[Vitamin C|ascorbic acid]] (Vitamin C), [[iron]] ($Fe^{2+}$), and alpha-ketoglutarate.
* **Physiological Importance:** Hydroxyproline maximizes interchain hydrogen bonding, conferring immense tensile strength and stability to collagen fibers. 
* **Clinical Correlation:** A deficiency in Vitamin C impairs prolyl hydroxylase activity. The resulting collagen is un-hydroxylated, structurally unstable, and easily degraded, leading to [[scurvy]] (characterized by bleeding gums, fragile capillaries, and poor wound healing).

### Metabolic Disorders of Proline
Disorders of proline metabolism are rare, autosomal recessive, and generally benign conditions.

| Disorder | Enzyme Defect | Clinical Features |
| :--- | :--- | :--- |
| **Hyperprolinemia Type I** | Proline dehydrogenase (Proline oxidase) | Characterized by elevated blood proline levels. It is mostly a benign condition, though sometimes associated with mild neurological symptoms or renal anomalies. |
| **Hyperprolinemia Type II** | Glutamate semialdehyde dehydrogenase | Leads to high levels of proline and excretion of pyrroline-5-carboxylate in urine. Also considered largely benign but may present with mild intellectual disability or seizures in some cases. |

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
