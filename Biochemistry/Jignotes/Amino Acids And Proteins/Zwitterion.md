---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 91
---

# Zwitterion

### Zwitterion (Dipolar Ion)

The term Zwitterion is derived from the German word *zwitter*, meaning "hybrid". It refers to a dipolar ion—a molecule that contains spatially separated positive and negative ionic groups, resulting in a net electrical charge of zero. 

In the context of biochemistry, [[amino acids]] rarely exist in a neutral, uncharged form (with free $-COOH$ and $-NH_2$ groups) in aqueous solutions. Instead, they exist as zwitterions where the internal transfer of a proton takes place.

#### Behavior of Amino Acids at Different pH Levels
The ionization state of an [[amino acid]] is strictly dictated by the pH of its surrounding environment:

*   **At physiological pH (~7.4):** The carboxyl group donates a proton to become negatively charged ($-COO^-$), and the amino group accepts a proton to become positively charged ($-NH_3^+$). The molecule exists primarily as a Zwitterion with no net charge.
*   **At strongly acidic pH (low pH):** Due to the high concentration of $H^+$ in the medium, both functional groups are protonated ($-COOH$ and $-NH_3^+$). The amino acid carries a net positive charge and acts as a Cation.
*   **At strongly alkaline pH (high pH):** Due to the lack of $H^+$ in the medium, both functional groups are deprotonated ($-COO^-$ and $-NH_2$). The amino acid carries a net negative charge and acts as an Anion.

> [!warning] Diagram Alert
> chemical structures showing the conversion of an amino acid from a cation at low pH to a zwitterion at isoelectric pH to an anion at high pH along with a corresponding titration curve

#### Isoelectric pH (pI)
The specific pH at which an amino acid carries an equal number of positive and negative charges (existing entirely as a Zwitterion) is known as the Isoelectric pH (or pI). 

*   **Calculation of pI:** For a simple monoamino monocarboxylic amino acid, the pI is the arithmetic average of the dissociation constants ($pKa$) of its two ionizable groups. 
    *   **Formula:** $pI = \frac{pK_1 + pK_2}{2}$
*   **Acidic and Basic Amino Acids:** For amino acids with an extra ionizable side chain (like [[Glutamic acid]] or [[Lysine]]), the pI is the average of the $pKa$ values of the two isoionic species (the two groups that dictate the neutral charge state).

#### Properties of Amino Acids at their Isoelectric pH (pI)
When an amino acid or protein is precisely at its Isoelectric pH and exists purely as a Zwitterion, it exhibits very specific physicochemical characteristics vital for laboratory isolation and physiological function:

*   **No mobility in an electric field:** Because the net charge is zero, it will not migrate toward the anode or cathode during [[Biochemistry/Jignotes/Plasma Proteins/Electrophoresis]].
*   **Minimum solubility:** It is least soluble in water and aqueous solvents.
*   **Maximum precipitability:** Because solubility is lowest, it is most easily precipitated out of solution (a principle commonly used to purify proteins).
*   **Minimum buffering capacity:** It cannot effectively resist changes in pH at this exact point. 

**Mnemonic to remember Zwitterion properties at pI:** 
Think of the phrase **"3 M's and a NO"**:
*   **M**inimum solubility
*   **M**aximum precipitability
*   **M**inimum buffering capacity
*   **NO** mobility in an electric field

#### Amphoteric Nature (Ampholytes)
Because amino acids and proteins possess both acidic (proton-donating, $-COOH$) and basic (proton-accepting, $-NH_2$) groups, they can act as either acids or bases depending on the pH of the medium. Substances with this dual capacity are termed Ampholytes (amphoteric electrolytes). This property makes proteins like [[Hemoglobin]] and [[Albumin]] excellent blood buffers.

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
