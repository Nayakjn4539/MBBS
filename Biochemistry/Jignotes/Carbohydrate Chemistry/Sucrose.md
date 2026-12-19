---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 167
---

# Sucrose

### Structure and Chemistry
* Sucrose is a major dietary disaccharide, commonly known as table sugar, cane sugar, or beet sugar. 
* It is composed of one molecule of [[glucose]] and one molecule of [[fructose]].
* **Linkage:** The two monosaccharide units are joined by an **$\alpha(1\rightarrow2)\beta$ glycosidic bond**. 
* **Non-reducing nature:** Because the anomeric carbon of both glucose (C1) and fructose (C2) are involved in the glycosidic bond, there are no free aldehyde or ketone groups available. Therefore, sucrose is a strictly **non-reducing sugar**. 

> [!warning] Diagram Alert
> Chemical structure of sucrose showing the alpha 1 to 2 beta glycosidic linkage between a glucose and fructose molecule

### Digestion and Absorption
* **Enzyme:** Sucrose is digested at the brush border of the small intestine by the enzyme **sucrase** (also referred to as invertase).
* **Products:** It is hydrolyzed into equimolar amounts of free glucose and fructose, which are subsequently absorbed by the intestinal mucosal cells and transported via the portal circulation to the liver.

### Inversion of Sucrose (Invert Sugar)
* **Optical Rotation:** Intact sucrose is dextrorotatory, with a specific rotation of +66.5° (or +62.5°).
* **Hydrolysis:** When hydrolyzed, it yields glucose (which is dextrorotatory) and fructose (which is strongly levorotatory at -19.5°).
* **The Inversion Process:** Because the strong levorotation of fructose outweighs the dextrorotation of glucose, the resulting equimolar mixture becomes net **levorotatory**. This change in the optical rotation from dextro to levo is known as **inversion**, and the resulting mixture is called **invert sugar**.
* *Note:* Honey is largely composed of naturally occurring invert sugar, and the presence of free fructose accounts for its much greater sweetness compared to intact sucrose.

### Identification and Laboratory Tests
| Test | Result for Sucrose | Reason / Principle |
| :--- | :--- | :--- |
| **Benedict's test** | Negative | It is a non-reducing sugar, lacking a free anomeric carbon. |
| **Specific Sucrose Test** | Positive | If sucrose is first hydrolyzed (using acid or enzyme), the resulting free glucose and fructose will then give a positive Benedict's test. |
| **[[Osazone]] Formation** | Negative | Lacks free carbonyl groups to react with phenylhydrazine; does not form osazone crystals. |

### Clinical and Biomedical Significance
* **Sucrose Intolerance (Sucrase-Isomaltase Deficiency):** A genetic defect where the brush border enzyme sucrase is deficient, leading to disaccharide intolerance. Ingestion of foods containing sucrose leads to its accumulation in the gut lumen, causing bacterial fermentation, flatulence, abdominal cramps, and **osmotic diarrhea**. Treatment involves completely removing sucrose from the diet.
* **[[Fluorosis|Dental Caries]]:** Sucrose is highly cariogenic. Oral bacteria (like *Streptococcus mutans*) utilize dietary sucrose to synthesize insoluble, sticky polysaccharides called **dextrans** (catalyzed by the bacterial enzyme dextran-sucrase). This forms dental plaque, which provides an environment for acid-producing bacteria to erode tooth enamel. 
* **[[Diabetes Mellitus]] and Obesity:** High consumption of sucrose provides rapid calories, contributing to weight gain and triggering increased plasma lipids (like hypertriglyceridemia). It must be strictly restricted in patients with diabetes mellitus and those on weight reduction diets.

### Memory Aid / Mnemonic
To easily remember the composition of the major disaccharides, use this simple mnemonic:
**"Lengthy Girls Get Sweet Friendly Guys"**
* **L**actose = **G**alactose + **G**lucose
* **S**ucrose = **F**ructose + **G**lucose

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
