---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 341
---
### Overview of Enzymatic Digestion of Antibodies

Immunoglobulin (antibody) molecules are somewhat resistant to general proteolytic digestion but are extremely sensitive to enzymatic cleavage at the _hinge region_. The hinge region is a flexible junction located between the CH1 and CH2 domains of the heavy chains, allowing the molecule to assume different positions to reach antigens. When subjected to specific enzymatic digestion or chemical reduction, the immunoglobulin molecule breaks down into distinct, well-characterized fragments.

![Enzymatic digestion of an immunoglobulin molecule by papain and pepsin showing the formation of Fab, Fc, and F(ab')2 fragments|671](https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTIZQTZ-FUkJnETtO63TocObF0_YPdpGh-Wqg&s)

### 1. Papain Digestion
Papain is a proteolytic enzyme derived from papaya that cleaves the immunoglobulin molecule at a precise location _above_ the interchain disulfide bonds of the hinge region (towards the N-terminal).

This specific cleavage results in **three fragments** of similar size:
- **Two Fab Fragments (Fragment Antigen Binding):**
    - These are soluble fragments that retain the ability to specifically bind to the antigen.
    - Each Fab fragment consists of an entire light (L) chain bound to the N-terminal half of a heavy (H) chain (the variable region and the CH1 domain, collectively called the Fd region).
    - Since the original molecule is cleaved into two separate Fab fragments, each has a valency of one (univalent) and a sedimentation coefficient of 3.5 S.
- **One Fc Fragment (Fragment Crystallizable):**
    - This is an insoluble fraction that readily crystallizes in the cold.
    - It is composed of the C-terminal halves of the two heavy chains (the CH2 and CH3 domains) held together by disulfide bonds.
    - The Fc fragment completely lacks antigen-binding capacity but is responsible for determining the secondary biological (effector) properties of the antibody, such as complement fixation, placental transfer, skin fixation, and catabolic rate.

### 2. Pepsin Digestion
Pepsin is a proteolytic enzyme that cleaves the immunoglobulin molecule at a point _below_ the interchain disulfide bonds of the hinge region (towards the C-terminal).

This cleavage yields:
- **One F(ab')2 Fragment:**
    - This is a single, large fragment with a sedimentation coefficient of 5 S.
    - It is composed of two Fab-like subunits that remain covalently bound together by the intact disulfide bonds of the hinge region.
    - Because it contains two antigen-binding sites, the F(ab')2 fragment is _bivalent_ and can still effectively cross-link and precipitate with antigens.
- **Multiple Smaller Peptides:**
    - Unlike papain, pepsin extensively degrades the Fc portion of the heavy chains into multiple smaller, inactive peptide fragments.

### 3. Mercaptoethanol Reduction
Mercaptoethanol is a chemical reducing agent rather than a proteolytic enzyme. Its primary mechanism of action involves the selective reduction and cleavage of the **disulfide bonds** that hold the immunoglobulin chains together, while completely sparing the peptide bonds.

- This treatment separates the intact immunoglobulin molecule into its constituent fundamental units, generating **four distinct fragments**: two identical heavy (H) chains and two identical light (L) chains.

### Summary of Enzymatic Cleavage

| Feature                          | Papain Digestion                                   | Pepsin Digestion                                        | **Mercaptoethanol**                        |
| :------------------------------- | :------------------------------------------------- | :------------------------------------------------------ | ------------------------------------------ |
| **Site of Cleavage**             | Above the disulfide bridge of the hinge region     | Below the disulfide bridge of the hinge region          | Disulfide bonds exclusively                |
| **Primary Products**             | Two Fab fragments and one Fc fragment              | One large F(ab')2 fragment + small degraded Fc peptides | 2 heavy chains + 2 light chains            |
| **Fate of Fc Region**            | Remains intact as a single crystallizable fragment | Extensively degraded into smaller peptide fragments     | Separated into heavy chain components [^1] |
| **Valency of Binding Fragments** | Univalent (two separate Fab fragments)             | Bivalent (one connected F(ab')2 fragment)               | None [^2]                                  |
| **Precipitation Ability**        | Cannot precipitate antigen (univalent)             | Can precipitate antigen (bivalent)                      | Cannot precipitate antigen [^3]            |
| **Antigen Binding Capability**   | Yes (in Fab fragments)                             | Yes (bivalent binding)                                  | No (structure completely dissociated)      |
[^1]: Because mercaptoethanol breaks disulfide bonds without cleaving the peptide backbone, the Fc region isn't degraded like in pepsin digestion; instead, the two heavy chains that form the Fc region are simply separated from each other
[^2]: The standard answer is **None** or **Not applicable** because the actual antigen-binding site requires the specific pairing of a full heavy and light chain. Since they completely dissociate into individual chains, stable bivalent or univalent Fab-like binding is lost
[^3]: Precipitation requires a multivalent/bivalent structure to form a cross-linked lattice network with the antigen. Because mercaptoethanol destroys the structural integrity and valency of the antibody, it completely lacks precipitation ability

---
### Easy to Remember Mnemonic

**"PApain cuts ABOVE, PEpsin cuts PErfectly BElow"**

- **PA**pain = Cuts **ABOVE** the hinge. Gives you **3 separate gifts** (2 Fabs + 1 Fc).
- **PE**psin = Cuts **BElow** the hinge. Leaves **1 big connected piece** (F(ab')2) and shreds the rest.
- **ME**rcaptoethanol = **ME**lts all the disulfide links, leaving the 4 core chains separate (2 Heavy, 2 Light).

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
