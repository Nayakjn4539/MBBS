---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 292
---

# Lactose Intolerance

Lactose intolerance is a highly common gastrointestinal disorder resulting from the inability to digest [[lactose]] (the primary sugar found in milk and dairy products). It occurs due to the deficiency or absence of the enzyme lactase (also known as beta-galactosidase), which is normally present in the brush border of the [[Absorption of Carbohydrates|enterocytes]] lining the small intestine. 

> [!warning] Diagram Alert
> Flowchart illustrating the pathophysiology of lactose intolerance, contrasting the normal hydrolysis of lactose into glucose and galactose versus the bacterial fermentation of unabsorbed lactose into gases and organic acids in the colon.

#### Pathophysiology 
Under normal conditions, lactase hydrolyzes dietary lactose into absorbable [[monosaccharides]]: [[glucose]] and [[galactose]]. 
When lactase is deficient:
1. **Accumulation:** Unabsorbed lactose accumulates in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] and passes intact into the large intestine. 
2. **Osmotic Effect:** Intraluminal lactose acts as an osmotically active solute, drawing water and [[Normal maintenance fluid and electrolyte requirements|electrolytes]] from the intestinal mucosa into the lumen, leading to osmotic diarrhea. 
3. **Bacterial Fermentation:** In the colon, the normal bacterial flora ferments the undigested lactose. This fermentation yields:
   *   **Gases:** Hydrogen gas ($H_2$) and [[Carbon Dioxide Transport in Blood|Carbon dioxide]] ($CO_2$). 
   *   **Short-chain organic acids:** Acetic acid, propionic acid, and butyric acid. 
4. **Tissue Irritation:** These acidic byproducts further increase the intraluminal osmotic pressure and cause direct irritation to the [[intestinal mucosa]], exacerbating the watery diarrhea. 

#### Etiology and Classification
| Type of Deficiency | Characteristics and Causes |
| :--- | :--- |
| **Primary Lactase Deficiency** <br>*(Adult-type hypolactasia)* | The most common form globally. It represents an age-dependent, progressive loss of lactase activity after childhood. Highly prevalent in populations of Asian, African, and Hispanic descent. |
| **Secondary Lactase Deficiency** <br>*(Acquired)* | Caused by damage to the intestinal mucosa and brush border where the enzyme resides. Seen in severe diarrhea, [[celiac disease]] (gluten enteropathy), tropical sprue, gastroenteritis, or malnutrition. This is often a temporary condition that resolves when the intestinal lining heals. |
| **Congenital Lactase Deficiency** | An extremely rare autosomal recessive genetic disorder where lactase is completely absent from birth. Infants present with severe watery diarrhea immediately upon initiating breastfeeding or formula feeding. |

#### Clinical Manifestations
Symptoms typically appear 30 minutes to 2 hours after the ingestion of milk or lactose-containing foods. 
*   **Abdominal cramps** and pain
*   **Bloating** and severe **flatulence** (due to gas production)
*   **Watery diarrhea** (due to the osmotic pull of water)
*   **[[Metabolic Acidosis|Dehydration]]** (secondary to extensive fluid loss in feces)

> **Mnemonic: LACTOSE**
> **L**iquid stools (osmotic diarrhea)
> **A**bdominal cramps
> **C**O2 and $H_2$ gas production
> **T**olerance test used for diagnosis
> **O**smotic pull of water into the lumen
> **S**econdary or primary etiology
> **E**nzyme (lactase) deficiency

#### Diagnostic Modalities
1. **Hydrogen Breath Test:** The most reliable non-invasive test. Unabsorbed lactose is fermented by colonic bacteria, producing hydrogen gas, which is absorbed into the blood and exhaled. An elevated hydrogen level in the breath after an oral lactose load is diagnostic.
2. **[[Digestion of Carbohydrates|Lactose Tolerance Test]]:** The patient ingests a standardized oral dose of lactose. In a normal individual, blood glucose rises. In a patient with lactose intolerance, blood glucose *does not rise* significantly (increase of < 20 mg/dL) because the lactose is not cleaved into absorbable glucose. 
3. **Urine Reducing Substances:** While mostly used in pediatrics, the urine may test positive for reducing sugars (like lactose or galactose) using Benedict's test/Clinitest, but the specific glucose oxidase test will be negative. 
4. **Small Bowel Biopsy:** Direct assay of lactase activity from tissue obtained via endoscopy. Highly accurate but invasive; rarely necessary for routine diagnosis. 

#### Management and Treatment
*   **Dietary Restriction:** The cornerstone of treatment is the reduction or complete elimination of lactose from the diet (avoiding milk and certain dairy products).
*   **Alternative Dairy Products:** Many patients can tolerate yogurt and curd. These products contain Lactobacillus bacteria, which possess their own internal lactase that aids in the auto-digestion of the lactose content within the gut. 
*   **Enzyme Replacement:** Over-the-counter lactase enzyme supplements can be taken just prior to consuming meals containing dairy to artificially provide the missing enzyme.
*   **Calcium and Vitamin D:** Because dairy is a primary source of these nutrients, patients must ensure adequate intake through alternative dietary sources (e.g., leafy greens, fortified plant milks) or supplements to prevent [[osteoporosis]] and maintaining bone mineral density.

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
