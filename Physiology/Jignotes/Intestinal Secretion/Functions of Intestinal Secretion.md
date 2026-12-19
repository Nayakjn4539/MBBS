---
status: pending
tags: []
subject: Physiology
topic: Intestinal Secretion
up: 660
---

# Functions of Intestinal Secretion

### Overview of Intestinal Secretion 
Intestinal secretion, also known as succus entericus, is the fluid produced by the glands of the small intestine, primarily the [[crypts of Lieberkühn]] and Brunner's glands. 
*   **Volume:** 1 to 2 liters per day.
*   **Characteristics:** Isotonic, watery, and alkaline (pH ~8.0).
*   **Composition:** Contains 98.5% water and 1.5% solids (including bicarbonate, chloride, [[calcium]], [[sodium]], and digestive enzymes).

> [!warning] Diagram Alert
> Flowchart illustrating the components of intestinal secretion, highlighting water, electrolytes, mucus, and brush border enzymes

### Functions of Intestinal Secretion

The functions of succus entericus are critical for the terminal stages of digestion and the protection of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. 

**1. Provision of a Fluid Solvent (Mixing & Absorption)**
*   **Aqueous Vehicle:** The continuous flow of watery fluid from the intestinal crypts into the intestinal villi provides an essential aqueous vehicle.
*   **Mixing:** It helps in the proper mixing of chyme with pancreatic and biliary secretions.
*   **Optimal Fluidity:** Secretion ensures that the intestinal contents remain appropriately fluid while the processes of digestion and absorption are actively ongoing.

**2. Protective and Lubricating Function**
*   **Mucosal Protection:** Mucin, primarily secreted by the numerous goblet cells, forms a thick gel layer that covers and shields the mucosal epithelium from mechanical and chemical damage.
*   **Smooth Propulsion:** The copious mucus acts as a highly effective lubricant, allowing for the smooth passage of chyme and food particles along the length of the intestinal lumen.

**3. Neutralization of Acidic Chyme**
*   **Alkaline Buffer:** The secretions from Brunner's glands in the [[Parts of GI System|duodenum]] are thick and rich in bicarbonate ions ($HCO_3^-$). 
*   **Acid Neutralization:** This highly alkaline mucus neutralizes the highly acidic gastric chyme emptying from the stomach, thereby protecting the delicate duodenal mucosa from ulceration.

**4. Enzymatic Digestion**
*   The small intestine secretes numerous highly specific enzymes that complete the breakdown of carbohydrates, proteins, and nucleic acids into their absorbable monomeric forms. (See table below for specific enzymes).
*   **Activation of Pancreatic Enzymes:** One of the most critical components of intestinal secretion is [[Digestion of Proteins|enterokinase]] (enteropeptidase), which converts inactive trypsinogen from the [[pancreas]] into active [[trypsin]], thereby initiating the cascade of protein digestion. 

**5. Immunological and Defensive Function**
*   **Pathogen Trapping:** The secreted mucus physically traps pathogenic bacteria and prevents them from adhering to the intestinal epithelium.
*   **Immunoglobulin Delivery:** The mucous layer holds [[immunoglobulins]] (like Secretory IgA), providing targeted local immunity.
*   **Antimicrobial Peptides:** Paneth cells, located at the base of the crypts of Lieberkühn, secrete antimicrobial proteins such as defensins and lysozymes into the intestinal fluid.

**6. Support of the Intestinal Microbiome**
*   Intestinal secretions interact closely with the normal bacterial flora of the gut. These intestinal bacteria facilitate the final processes of digestion, salvage unabsorbed nutrients, and synthesize essential vitamins (e.g., [[Vitamin K]]).

---

### Mnemonic for the Functions of Intestinal Secretion

To easily remember the core functions, use the mnemonic **PLEASE**:
*   **P**rotection of the mucosa (Mucus layer)
*   **L**ubrication of chyme (Mucin)
*   **E**nzymatic digestion (Brush border enzymes)
*   **A**lkalinization / Neutralization (Bicarbonate)
*   **S**olvent for mixing and absorption (Watery vehicle)
*   **E**nteric immunity (IgA, Lysozyme, Defensins)

---

### Key Enzymes in Intestinal Secretion

The intestinal enzymes (often located on the brush border and shed into the secretion) are responsible for final macronutrient hydrolysis. 

| **Enzyme** | **Substrate** | **Product(s)** |
| :--- | :--- | :--- |
| **Enterokinase** | Trypsinogen | Active Trypsin |
| **Maltase** | [[Maltose]] | [[Glucose]] |
| **Sucrase** | [[Sucrose]] | Glucose and [[Fructose]] |
| **Lactase** | [[Lactose]] | Glucose and [[Galactose]] |
| **$\alpha$-Dextrinase** | $\alpha$-Dextrins | Glucose |
| **Peptidases** | Terminal [[amino acids]] of peptides | Peptides and free amino acids |
| **Nucleotidases** | Nucleotides | Nitrogenous bases, pentoses, and phosphates |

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
