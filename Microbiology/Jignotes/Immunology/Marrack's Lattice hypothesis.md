---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 353
---

### Marrack's Lattice Hypothesis

Marrack's Lattice hypothesis explains the fundamental mechanism behind an observable antigen-antibody reaction, such as precipitation and agglutination. It describes how multivalent antigens and [[Antibody]] interact to form large, cross-linked, visible immune complexes (the "lattice"). 

According to this hypothesis, when a fixed quantity of [[antigen]] is added to a series of test tubes containing serially diluted sera (where the Antibody level gradually decreases), the best visible Ag-Ab reaction occurs only in the middle test tubes. This happens because optimal lattice formation requires an equivalent proportion of both molecules.

> [!warning] Diagram Alert
> A graph or visual representation of Marrack's Lattice hypothesis showing the curve of immune complex formation across the three zones: Zone of antibody excess, Zone of equivalence, and Zone of antigen excess.

#### The Three Zones of Antigen-Antibody Reaction

The interaction between antigens and antibodies can be distinctly categorized into three zones based on their relative concentrations:

| Zone Name | Concentration Ratio | Lattice Formation | Visual Result (Precipitation/Agglutination) |
| :--- | :--- | :--- | :--- |
| **Prozone (Zone of Antibody excess)** | High Antibody, Low antigen | Poor. Each antigen molecule is rapidly saturated by individual antibodies, preventing cross-linking. | Negative or very weak |
| **Zone of equivalence** | Optimal proportion of antigen and Antibody | Excellent. Extensive cross-linking occurs, forming a large, stable lattice network. | Maximum (Best visible reaction) |
| **Postzone (Zone of Antigen excess)** | High antigen, Low Antibody | Poor. Every antibody binding site is occupied by a separate antigen, preventing cross-linking. | Negative or very weak |

#### Clinical Significance and Application

*   **Prevention of False-negative results:** If the number of antigen or antibody molecules in the reaction is highly disproportionate (either in extreme excess), the lattice will not form. This leads to a false-negative result, even if the patient truly has the disease or the antibodies.
*   **The Prozone phenomenon:** This is specifically the lack of visible reaction due to antibody excess. It is commonly encountered in highly reactive sera where antibody titers are extraordinarily high.
*   **Advantage of Quantitative tests:** To rule out false negatives caused by the prozone phenomenon, it is highly recommended to perform a quantitative test rather than relying on a single, undiluted qualitative test. 
*   **Serial dilution:** By making serial dilutions of the patient's sera in normal saline, the antibody concentration is gradually reduced until it reaches the Zone of equivalence, allowing the Ag-Ab reaction to become visible and yielding a reliable antibody titer.

#### 🧠 Mnemonic: Remembering the Zones
To remember which zone corresponds to which excess, use the mnemonic **"PROs make ABs, POSTmen deliver AGs"**:
*   **PRO**zone = **AB** (Antibody) excess 
*   **POST**zone = **AG** (Antigen) excess
*   *Equivalence* naturally sits right in the middle!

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
