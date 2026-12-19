---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 168
---

# Lactose

### Lactose (Milk Sugar)

Lactose is a physiologically and nutritionally vital disaccharide found exclusively in milk and dairy products, serving as the primary carbohydrate and energy source for nursing infants. 

#### Chemical Composition and Structure
* **Monosaccharide Components:** Composed of one molecule of beta-D-galactose and one molecule of beta-D-glucose.
* **Glycosidic Linkage:** The two sugars are joined by a beta-1,4 glycosidic linkage (specifically, the C-1 of galactose is linked to the C-4 of glucose).
* **Reducing Property:** Because the anomeric carbon of the glucose residue remains free (unlinked), lactose retains a potentially free aldehyde group, making it a reducing sugar.

> [!warning] Diagram Alert
> chemical structure of lactose showing the beta-1,4 glycosidic linkage between a galactose and a glucose molecule

#### Physical and Chemical Properties
* **Rotation and Mutarotation:** It is a dextrorotatory sugar. Because the free anomeric carbon can exist in both alpha and beta configurations, it exhibits [[Stereoisomers of Carbohydrates#Mutarotation|mutarotation]]. At normal body temperature, it exists as an equilibrium mixture of alpha and beta forms in a 2:3 ratio.
* **Solubility:** Less soluble in water compared to other common sugars like sucrose or maltose.
* **Osazone Formation:** Being a reducing sugar, it reacts with phenylhydrazine to form characteristic Lactosazone crystals. Under a microscope, these crystals appear as irregular clusters of fine needles resembling a "powder puff," a "pincushion with pins," or a "hedgehog". 
* **Oxidation:** When treated with concentrated nitric acid (Conc HNO3) and hydrolyzed, it yields mucic acid because of the presence of its galactose moiety.
* **Bacterial Fermentation:** Certain gut bacteria (e.g., E. coli and A. aerogenes) ferment lactose into [[Lactic Acid Formation|lactic acid]], a process responsible for the "souring" of milk. This property is used in microbiology to differentiate lactose-fermenting bacilli from non-fermenting pathogens like the Typhoid bacillus.

#### Biosynthesis
Lactose is synthesized within the mammary gland during lactation. 
* **Enzyme:** The synthesis is catalyzed by lactose synthase, which transfers a galactose unit from [[Fructose and Galactose Metabolism|UDP-galactose]] to glucose.
* **Enzyme Subunits:** Lactose synthase is a complex composed of two proteins:
  * **Protein A:** A galactosyltransferase found in most tissues.
  * **Protein B (alpha-lactalbumin):** Found exclusively in lactating mammary glands. Its synthesis is specifically stimulated by the peptide hormone [[prolactin]]. 

#### Digestion and Absorption
* Dietary lactose is hydrolyzed at the mucosal lining of the small intestine (brush border of [[Absorption of Carbohydrates|enterocytes]]).
* The reaction is catalyzed by lactase (a beta-galactosidase), which cleaves the beta-1,4 bond to release free [[glucose]] and [[galactose]].
* The resulting monosaccharides are then actively absorbed into the portal circulation via specific sodium-dependent transporters like [[SGLT|SGLT-1]].

#### Clinical and Biomedical Significance

| Clinical Condition | Pathophysiology & Features |
| :--- | :--- |
| **[[Lactose Intolerance]]** | Caused by a primary (age-dependent) or secondary (mucosal injury) deficiency of the enzyme lactase. Undigested lactose accumulates in the large intestine, creating an osmotic load that draws water into the lumen, causing osmotic diarrhea. Bacterial fermentation of the unabsorbed lactose produces hydrogen and carbon dioxide gas, leading to flatulence, abdominal cramps, and bloating. Treatment involves a lactose-free diet or yogurt (where fermentation has already hydrolyzed lactose). |
| **[[Galactosemia]]** | An inherited metabolic disorder commonly due to a deficiency in galactose-1-phosphate uridyltransferase. Ingestion of lactose yields galactose, which cannot be metabolized, leading to toxic accumulation of galactose-1-phosphate and galactitol. This causes liver damage, mental retardation, and cataracts. **Lactose is absolutely contraindicated** in these patients. |
| **Lactosuria** | The physiological appearance of lactose in the urine. It is frequently observed in pregnant women (late pregnancy) and lactating mothers. It gives a positive reducing sugar test (Benedict's test) but a negative glucose oxidase test. |

> **Mnemonic for Lactose Composition:**
> **L**actose is **G**allons of **G**oodness!
> **L**actose = **G**alactose + **G**lucose

#### Laboratory Diagnosis
| Diagnostic Test | Result for Lactose | Principle |
| :--- | :--- | :--- |
| **Benedict's Test** | Positive (Color change to green, yellow, orange, or brick-red) | Detects the presence of a free reducing group (anomeric carbon). |
| **Clinitest** | Positive | Copper reduction method; identifies reducing sugars. |
| **Glucose Oxidase Test / Clinistix** | Negative | Highly specific for glucose. Used to distinguish lactosuria from glucosuria in pregnant or lactating patients. |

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
