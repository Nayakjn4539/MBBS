---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 353
---

# Mention four principles of artificial feeding

### Principles of Artificial Feeding

When artificial feeding becomes necessary due to the failure of breast milk, prolonged illness, or the death of the mother, the nutritional needs of the infant must be strictly met using breast-milk substitutes. 

Here are the core principles to follow when planning an artificial feed:

1. **<u>E</u>nergy Requirement:** Infants require an average of **100 kcal of energy per kg of body weight per day**. This translates to approximately 150 ml of milk per kg of body weight each day.
2. **<u>P</u>rotein Requirement:** The estimated protein requirement is about **2 g/kg of body weight** during the first 6 months of life. This requirement gradually declines to about 1.5 g/kg by the end of one year. This ensures the infant receives 13-14 g of protein daily during the first year, meaning 8 to 10 percent of total calories are provided as protein.
3. **<u>C</u>arbohydrate Requirement:** The daily carbohydrate requirement is approximately **10 g/kg of body weight**. 
4. **<u>F</u>eeding Frequency and Preparation:** Infants require feeding at frequent intervals, typically **6-8 times a day**, while older babies need feeding about 5 times a day. It is also important to note that after 4 months of age, *undiluted boiled and cooled milk* should be given. 
5. **<u>I</u>llness Adaptations:** During episodes of illness (such as fevers), the child's caloric needs are significantly increased and must be adequately met to prevent weight loss.

***

### 🧠 Mnemonic to Remember the Principles

To quickly recall the key parameters of artificial feeding, remember the funny phrase: 
**"*<u>E</u>very <u>P</u>enguin <u>C</u>raves <u>F</u>requent <u>I</u>ce-cream*"**

* **E**very ➔ **E**nergy (100 kcal/kg/day)
* **P**enguin ➔ **P**rotein (2 g/kg/day)
* **C**raves ➔ **C**arbohydrates (10 g/kg/day)
* **F**requent ➔ **F**requency (6-8 times a day)
* **I**ce-cream ➔ **I**llness (Increase calories during fevers)

***

### 🩺 Clinical Relevance 

Artificial feeding is considered a highly hazardous procedure in poor socio-economic households. The two major risks associated with it are **contamination** and **over-dilution** of the feed. 
* **Contamination** can introduce pathogens leading to severe diarrheal diseases.
* **Over-dilution** (often done by mothers to make expensive milk powders last longer) severely drops the caloric and protein density, directly leading to *Protein-Energy Malnutrition (PEM)*, specifically marasmus. 

> [!warning] Diagram Alert
> A flowchart showing the consequences of improper artificial feeding: Improper weaning/feeding -> Contamination -> Diarrhea -> Growth Failure -> Marasmus/Immunodeficiency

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
