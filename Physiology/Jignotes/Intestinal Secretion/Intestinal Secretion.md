---
status: pending
tags: []
subject: Physiology
topic: Intestinal Secretion
up: 659
---

# Intestinal Secretion

### Functional Anatomy of Intestinal Glands
The intestinal mucosa is highly modified to increase the surface area for absorption and secretion. The primary structures responsible for intestinal secretion are:

*   **[[Crypts of Lieberkühn]]**: Tubular glands located at the base of the intestinal villi. They secrete an isotonic fluid and contain multiple specialized cells:
    *   **Enterocytes**: Columnar epithelial cells that secrete water and electrolytes in the crypts and primarily absorb nutrients in the villi.
    *   **[[Goblet cells]]**: Mucus-secreting cells interspersed between columnar cells that provide lubrication and protection.
    *   **Paneth cells**: Located at the base of the crypts; they store and secrete antimicrobial agents like defensins and lysozyme.
    *   **Enteroendocrine cells**: Widely distributed cells (e.g., Kulchitsky cells, Enterochromaffin cells, Argentaffin cells) that secrete regulating hormones and peptides like [[serotonin]].
*   **Brunner's glands**: Specialized mucous glands found strictly in the [[Parts of GI System|duodenum]]. They secrete a thick, highly alkaline mucus that protects the duodenal mucosa from the highly acidic gastric chyme emptying from the stomach.

> [!warning] Diagram Alert
> Histological structure of the Crypt of Lieberkuhn showing Paneth cells, Goblet cells, Enterocytes, and Enteroendocrine cells

### Composition of Small Intestinal Secretion (Succus Entericus)
The small intestine secretes about 1 to 2 liters of fluid daily (up to 1800 mL/day). 
*   **Physical Characteristics**: It is an isotonic, watery, and alkaline fluid with a pH of approximately 8.0.
*   **Composition**: Composed of 98.5% water and 1.5% solids.
    *   **Inorganic Solids (Electrolytes)**: Anions include bicarbonate ($HCO_3^-$), chloride ($Cl^-$), [[phosphate]] ($PO_4^{3-}$), and sulfate ($SO_4^{2-}$). Cations include [[sodium]] ($Na^+$), [[potassium]] ($K^+$), [[calcium]] ($Ca^{2+}$), and [[magnesium]] ($Mg^{2+}$).
    *   **Organic Solids**: Includes protective mucin and various digestive enzymes.

#### Intestinal Brush Border Enzymes
Unlike gastric or pancreatic secretions, most intestinal enzymes are not secreted into the lumen but remain attached to the apical brush border of the enterocytes to complete the final stages of digestion.

| Enzyme | Substrate | End Product(s) |
| :--- | :--- | :--- |
| **Enterokinase** | Trypsinogen | [[Trypsin]] (activates pancreatic enzymes) |
| **Maltase** | [[Maltose]] | [[Glucose]] |
| **Sucrase** | [[Sucrose]] | Glucose and [[Fructose]] |
| **Lactase** | [[Lactose]] | Glucose and [[Galactose]] |
| **$\alpha$-dextrinase** | $\alpha$-dextrins | Glucose |
| **Peptidases** | Terminal [[amino acids]] / Peptides | Amino acids |
| **Nucleotidases** | Nucleotides | Nitrogenous bases, pentoses, and phosphates |

*Mnemonic to remember major intestinal brush border enzymes:* **"PLEASE"** 
**P**eptidases, **L**actase, **E**nterokinase, **A**lpha-dextrinase, **S**ucrase, **E**nzymes for nucleotides/maltose.

### Functions of Intestinal Secretion
1.  **Enzymatic Digestion**: Facilitates the final breakdown of carbohydrates, proteins, and nucleotides into absorbable monomers via brush border enzymes.
2.  **Protection**: High bicarbonate content neutralizes acidic gastric chyme, providing an optimal pH for enzyme action and protecting the intestinal mucosa.
3.  **Lubrication**: Mucin forms a protective gel that coats the epithelial surface, preventing mechanical excoriation and trapping bacteria.
4.  **Mixing and Transport**: The watery vehicle thoroughly mixes with chyme and ensures dissolved nutrients are brought into contact with the intestinal microvilli for absorption.

### Regulation of Small Intestinal Secretion
Intestinal secretion is regulated by both neural and hormonal mechanisms:
*   **Neural Regulation**: Local mechanical and chemical stimuli (like the presence of chyme) trigger reflexes. Parasympathetic stimulation via the **vagus nerve** markedly increases intestinal secretion.
*   **Hormonal Regulation**: **Vasoactive intestinal polypeptide (VIP)** is a potent stimulator of intestinal secretion, promoting the release of electrolytes and water.

### Secretion of the Large Intestine (Colon)
The primary function of the large intestine is the absorption of water and electrolytes, but it also secretes specific substances.
*   **Composition**: Colonic secretion lacks digestive enzymes. It is predominantly composed of thick mucus (secreted by abundant goblet cells), bicarbonate ($HCO_3^-$), and potassium ($K^+$). The pH is highly alkaline (~8.0).
*   **Functions**: 
    *   Protects the colonic mucosa against excoriation.
    *   Neutralizes irritating acids formed by the [[intestinal bacterial flora]].
    *   Lubricates the forming feces to facilitate smooth passage and stool formation.
*   **Regulation**: Governed by direct tactile stimulation of the mucosal cells and local neural reflexes.

### Applied Physiology & Clinical Aspects

#### 1. Secretory Diarrhea (e.g., [[Cholera]])
Certain bacterial toxins heavily stimulate intestinal secretion. The cholera toxin acts on the enterocytes by excessively increasing intracellular [[cyclic AMP]] (cAMP) levels. This opens up chloride channels, leading to a massive active secretion of $Cl^-$ and $HCO_3^-$ into the lumen, followed osmotically by water. This results in severe, life-threatening watery diarrhea.

#### 2. VIPoma
A neuroendocrine tumor secreting excessive amounts of Vasoactive intestinal polypeptide (VIP). Because VIP markedly increases intestinal secretion of water and electrolytes, patients present with profound watery diarrhea, [[hypokalemia]], and [[Postural Hypotension|hypotension]].

#### 3. Experimental Physiology: Thiry-Vella Loop
In animal models, intestinal secretion is studied using a surgically created isolated loop of the intestine called a Thiry-Vella loop. Both ends of a resected intestinal segment are brought to the abdominal wall, allowing intact blood and nerve supply while providing access to study the rate, composition, and response of pure intestinal secretions to various stimuli.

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
