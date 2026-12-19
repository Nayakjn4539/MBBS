---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 190
---

# Furfurals

### Mechanism of Formation ([[Metabolic Acidosis|Dehydration]])
*   [[Monosaccharides]] are generally stable in hot dilute mineral acids but undergo rapid dehydration when treated with concentrated strong acids (such as Concentrated sulfuric acid or Concentrated hydrochloric acid).
*   The strong acid removes three molecules of water from the sugar molecule, resulting in the formation of a cyclic compound known as a furfural ring. 

### Types of Furfurals Based on Sugar Source
The specific type of furfural derivative formed depends entirely on the number of carbon atoms present in the parent sugar:
*   **From [[Pentoses]] (5-carbon sugars):** Dehydration yields Furfural (also known as furfuraldehyde).
*   **From [[Common Sugar Substrates#Hexoses|Hexoses]] (6-carbon sugars):** Dehydration yields Hydroxymethyl furfural.

> [!warning] Diagram Alert
> Flowchart illustrating the dehydration of pentoses and hexoses by strong concentrated acids to form furfurals and hydroxymethyl furfurals followed by condensation with phenolic compounds to yield colored products

### Biochemical and Clinical Significance
Furfurals and Hydroxymethyl furfurals have a unique chemical property: they readily condense with various phenolic compounds (such as alpha-naphthol, resorcinol, orcinol, and thymol) to form highly specific coloured complexes. 

This property is the foundation for several qualitative colorimetric tests used in the clinical biochemistry laboratory to detect, characterize, and differentiate different classes of [[carbohydrates]] in biological samples (like urine or tissue extracts).

### Key Colorimetric Tests Based on Furfural Condensation

| Test Name | Phenolic Reagent | Specificity/Target | End Product/Observation | Principle |
| :--- | :--- | :--- | :--- | :--- |
| **Molisch Test** | Alpha-naphthol in alcohol | General test for all Carbohydrates | Purple/violet ring at the junction of two liquids | Concentrated acid dehydrates the sugar to a furfural derivative, which then condenses with alpha-naphthol. |
| **Seliwanoff's Test** | Resorcinol in HCl | Specific for Ketohexoses (e.g., [[Fructose]]) | Cherry-red color | Ketoses undergo dehydration much more rapidly than Aldoses to yield hydroxymethyl furfural, which condenses with resorcinol. |
| **Bial's Test** | Orcinol with Ferric ions | Specific for Pentoses (e.g., Ribose, Xylose) | Green color | Pentoses dehydrate to yield furfural, which subsequently condenses with orcinol in the presence of iron. |

*Mnemonic for Seliwanoff's Test:* **S**eliwanoff's helps you **S**ee **S**weet **Fructose** (a Ketohexose) turn **Cherry Red**!
*Mnemonic for Bial's Test:* **B**ial's **B**oils **P**entoses into a **G**reen **P**ool (Pentose $\rightarrow$ Green color).

### Differentiation of Aldoses and Ketoses
*   While both aldohexoses (like [[Glucose]]) and ketohexoses (like Fructose) can be dehydrated to form Hydroxymethyl furfural, **Ketoses** are structurally predisposed to dehydrate much more rapidly.
*   This vital kinetic difference is exploited in Seliwanoff's test. When the reagent is applied, Fructose will yield a rapid, crisp positive (cherry red) result within a short boiling time. Conversely, Glucose requires prolonged boiling to yield the same derivative, effectively allowing the differentiation of a ketose from an aldose in a clinical sample.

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
