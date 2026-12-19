---
status: pending
tags: []
subject: Microbiology
topic: Morphology Of Bacteria
up: 43
---

# Nutritional Requirements for Bacterial Growth

For the optimal growth and multiplication of bacteria, specific nutritional and environmental conditions must be met. The minimum nutritional requirements include sources of carbon, nitrogen, hydrogen, oxygen, and various inorganic salts.

## Basic Nutritional Components

*   **Water**: Constitutes about 80% of the total weight of the bacterial cell. It is the principal constituent and an absolute necessity for survival.
*   **Carbon**: Essential for the biologic synthesis of new bacterial organisms. It acts as the structural backbone for all macromolecules.
*   **Nitrogen**: Required for the synthesis of [[amino acids]] and [[nucleic acids]]. Bacteria commonly utilize [[ammonia]] ($NH_3$), amines, or amino acids as their primary nitrogen source.
*   **[[Sulfur]]** and **[[Phosphorus]]**: 
    *   Phosphorus is vital for the generation of [[Adenosine Triphosphate|ATP]] and the synthesis of nucleic acids.
    *   Sulfur is required for the synthesis of sulfur-containing amino acids and coenzymes.
*   **Minerals**:
    *   **Major Minerals**: Required for energetic and catalytic functions, usually provided as ions: [[potassium]] ($K^+$), [[magnesium]] ($Mg^{2+}$), [[calcium]] ($Ca^{2+}$), and [[iron]] ($Fe^{2+}$).
    *   **Iron** is critical for metabolism. Since it forms insoluble hydroxides at a neutral pH, bacteria secrete specialized chelating compounds called **siderophores** to bind and transport iron into the cell as a soluble complex.

> **Mnemonic for Trace Elements:**
> **"Zebra Caught Many Colorful Moths"**
> **Z**inc, **C**opper, **M**anganese, **C**obalt, **M**olybdenum.

## Classification Based on Nutrition and Energy

Bacteria can be classified based on how they derive their energy and carbon sources:

1.  **Phototrophs**: Non-pathogenic bacteria that derive their energy directly from sunlight.
2.  **Chemotrophs**: Require chemical reactions to synthesize energy. They are further subdivided based on their carbon source:
    *   **Autotrophs** (or Lithotrophs): Synthesize their own food utilizing simple atmospheric gases (like $N_2$ and $CO_2$) and do not require preformed organic nutrients.
    *   **Heterotrophs** (or Chemorganotrophs): Require preformed organic compounds (such as glucose or amino acids) to generate energy. **Most pathogenic bacteria belong to this category**.

> [!warning] Diagram Alert
> flowchart showing the classification of bacteria based on their nutritional and energy requirements

## Bacterial Growth Factors (Bacterial Vitamins)

While many bacteria can synthesize all necessary building blocks (like purines, pyrimidines, and amino acids) from basic elements, some cannot. These organisms are known as **fastidious bacteria**. 

*   They do not grow in routine culture media unless specific organic compounds are supplemented.
*   These essential compounds are called **growth factors** or **bacterial vitamins**. 
*   In most cases, these are identical to the vitamins necessary for mammalian nutrition, particularly the vitamin B group (e.g., thiamine, nicotinic acid, riboflavin, pyridoxine, folic acid, and vitamin B12).

### Table: Common Bacterial Vitamins and Their Dependent Bacteria

| **Bacterial Vitamin** | **Bacteria Requiring the Vitamin** |
| :--- | :--- |
| **[[Vitamin B7\|Biotin]]** | *Leuconostoc species* |
| **Cyanocobalamin** (Vitamin B12) | *Lactobacillus species* |
| **[[Folic Acid\|Folic acid]]** | *Enterococcus faecalis* |
| **[[Pantothenic acid]]** | *Morganella morganii* |
| **[[Vitamin B6\|Pyridoxine]]** (Vitamin B6) | *Lactobacillus species* |
| **[[Vitamin B3\|Niacin]]** (Nicotinic acid) | *Brucella abortus*, *[[Haemophilus influenzae]]* |
| **[[Vitamin B2\|Riboflavin]]** (Vitamin B2) | *[[Bacillus anthracis]]* |

## Effect of Moisture and Desiccation

Since 80% of the bacterial cell is composed of water, moisture is an absolute requirement for growth. Desiccation (drying) has varying effects on different microorganisms:
*   Fragile organisms like *[[Treponema pallidum]]* and *[[Neisseria gonorrhoeae]]* die quickly upon drying.
*   Hardy organisms like *[[Mycobacterium tuberculosis]]* and *[[Staphylococcus aureus]]* can survive drying for several weeks.
*   Drying in cold and vacuum conditions (**lyophilization**) is widely utilized for the long-term preservation of microorganisms.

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
