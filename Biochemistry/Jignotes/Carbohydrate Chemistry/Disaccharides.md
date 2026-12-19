---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 166
---

# Disaccharides

### Overview of Disaccharides
Disaccharides are carbohydrates composed of two monosaccharide units joined together by a glycosidic bond (or glycosidic linkage). They typically have the general chemical formula C12H22O11. Physically, these molecules are crystalline, water-soluble, and sweet to taste. Upon hydrolysis by acids or specific enzymes, they yield their two constituent monosaccharide building blocks.

> [!warning] Diagram Alert
> diagram showing the structures and glycosidic bonds of maltose, lactose, and sucrose

### Classification Based on Reducing Properties
Depending on the status of their anomeric carbon (the reactive carbonyl carbon), disaccharides are divided into two distinct groups:

1. **Reducing Disaccharides:**
   * Contain a free aldehyde or ketone group.
   * At least one anomeric carbon is free and not involved in the glycosidic bond.
   * *Properties:* They give a positive Benedict's test, exhibit [[Stereoisomers of Carbohydrates#Mutarotation|mutarotation]], and form characteristic crystalline [[osazone]] derivatives.
   * *Examples:* [[Maltose]], [[Lactose]], [[Carbohydrates Classification|Isomaltose]].

2. **Non-Reducing Disaccharides:**
   * Lack a free aldehyde or keto group.
   * Both anomeric carbons are tied up in the glycosidic bond holding the two sugars together.
   * *Properties:* They do not exhibit mutarotation, give a negative Benedict's test, and cannot form osazone crystals.
   * *Examples:* [[Sucrose]], [[Disaccharides#Trehalose|Trehalose]].

> **Mnemonic:** To remember the non-reducing sugars, use **"S.T.o.N.e."** 
> **S**ucrose and **T**rehalose are **N**on-reducing **e**ntities!

### Major Biologically Important Disaccharides

| Feature | Maltose | Lactose | Sucrose |
| :--- | :--- | :--- | :--- |
| **Common Name** | Malt sugar | Milk sugar | Table sugar / Cane sugar / Beet sugar |
| **Composition** | [[glucose]] + glucose | beta-D-galactose + beta-D-glucose | alpha-D-glucose + beta-D-fructose |
| **Linkage** | $\alpha(1 \rightarrow 4)$ glycosidic bond | $\beta(1 \rightarrow 4)$ glycosidic bond | $\alpha(1 \rightarrow 2)$ glycosidic bond |
| **Reducing Property** | Reducing | Reducing | Non-reducing |
| **Osazone Crystal Shape** | Sunflower-petal shaped | Pincushion / Hedgehog / Powder puff shaped | Does not form osazones |
| **Enzyme for Hydrolysis**| Maltase | Lactase (or beta-galactosidase) | Sucrase (or invertase) |

#### 1. Maltose
* **Sources:** Formed as an intermediate product during the digestion of [[starch]] and [[glycogen]] by the enzyme alpha-amylase. Also found in germinating seeds and malt liquors.
* **Digestion:** Readily hydrolyzed in the intestinal tract to two molecules of glucose by the enzyme maltase.
* **Properties:** Highly soluble in water, sweet to taste, and exhibits mutarotation. 

#### 2. Lactose
* **Sources:** Exclusively found in [[milk]] and dairy products, serving as a critical carbohydrate source for young mammals. 
* **Biosynthesis:** Synthesized in the lactating mammary gland from glucose (which is also used to form the galactose moiety).
* **Properties:** Upon oxidation with hot nitric acid, the galactose component yields insoluble mucic acid crystals, which helps in its laboratory identification. It is less soluble and less sweet than sucrose.

#### 3. Sucrose
* **Sources:** Abundant in sugarcane, beets, pineapple, honey, and various fruits.
* **Properties:** The glycosidic bond connects the C1 of glucose to the C2 of fructose, locking both functional groups and rendering it a non-reducing sugar.

### Other Notable Disaccharides

#### Isomaltose
* **Structure:** Composed of two glucose units connected by an $\alpha(1 \rightarrow 6)$ glycosidic bond.
* **Origin:** Derived from the partial digestion of the branch points of glycogen and amylopectin (starch). 
* **Digestion:** Hydrolyzed by the intestinal enzyme isomaltase (also known as oligo-1,6-glucosidase).

#### Lactulose
* **Structure:** A synthetic disaccharide containing [[galactose]] and [[fructose]].
* **Clinical Significance:** 
  * It is neither digested nor absorbed in the human intestinal tract.
  * Fermented by intestinal bacteria, it acts as an osmotic laxative.
  * Widely used in the treatment of hepatic encephalopathy because the fermentation products lower colonic pH, converting toxic [[ammonia]] ($NH_3$) into non-absorbable ammonium ions ($NH_4^+$), thus facilitating its excretion.

#### Trehalose
* **Structure:** Composed of two alpha-D-glucose units linked by an $\alpha(1 \rightarrow 1)$ glycosidic bond.
* **Origin:** Primarily found in young mushrooms, yeast, fungi, and the hemolymph of insects.
* **Properties:** Similar to sucrose, it is a non-reducing disaccharide with no free anomeric carbon.

### Clinical & Biochemical Concepts

* **Inversion and Invert Sugar:** 
  * Sucrose is naturally dextrorotatory (+62.5° to +66.5°).
  * When hydrolyzed by invertase (or dilute acid), it breaks down into glucose and fructose. 
  * Because fructose is strongly levorotatory (-92°), it overpowers the dextrorotatory effect of glucose (+52.5°), resulting in a mixture that is overall levorotatory (-19.5°).
  * This change in optical rotation is called **inversion**, and the resulting equimolar mixture of glucose and fructose is called **invert sugar** (highly abundant in honey).

* **[[Lactose Intolerance]] (Adult-type Hypolactasia):** 
  * An acquired or age-dependent deficiency of the intestinal enzyme lactase results in the inability to digest lactose.
  * Undigested lactose reaches the large intestine where it becomes a substrate for bacterial fermentation, producing copious amounts of carbon dioxide and hydrogen gas.
  * This leads to osmotic diarrhea, bloating, abdominal cramps, and flatulence after the consumption of dairy products.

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
