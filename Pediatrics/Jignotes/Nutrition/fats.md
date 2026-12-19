---
status: pending
tags: []
subject: Pediatrics
topic: Nutrition
up: 67
---

# fats

### Functions of Fats and [[Lipids]]
* Provide a concentrated source of energy, yielding **9 kcal per gram**.
* Serve as structural components of [[Cell Membrane|cell membranes]].
* Act as a vehicle for the absorption and transport of [[Vitamins (Fat Soluble - A, D, E, K)|fat-soluble vitamins]] (Vitamins A, D, E, and K).
* Function as precursors for the synthesis of [[prostaglandins]] and [[steroid hormones]].

### Dietary Requirements
* **Normal Children:** Approximately **25-30%** of total energy intake should be derived from fat. 
* **Malnourished Children:** Up to **45%** of energy can be safely provided from fat.
* **Breakdown of Fat Intake:**
  * **<7%** from saturated fat.
  * **10%** from polyunsaturated fat.
  * **13%** from monounsaturated fat.
  * A minimum of **3%** of energy should come from linoleic acid and **0.3%** from alpha-linolenic acid.

**Types of Dietary Fat:**
* **Invisible fat:** Naturally present in food but cannot be separated. Found in [[milk]], egg, meat, and nuts. Provides 10-15% of the total energy. Cereals, pulses, and vegetables contain negligible amounts.
* **Visible fat:** Fats added during cooking, such as edible vegetable oils and ghee. No single oil has the ideal composition, so a blend of two or more vegetable oils is recommended.

### Classification of [[Fatty acids]]
Fatty acids are primarily classified into three main groups:

> [!warning] Diagram Alert
> Flowchart of classification of fats showing simple lipids divided into saturated and unsaturated fatty acids, further branching into MUFA, PUFA, and essential fatty acids

**1. [[Saturated fatty acids]] (SFAs):**
* Consist of straight, even-numbered chains of 4-24 carbon atoms.
* Can be synthesized in the body as well as obtained from the diet.
* **Types:** Short-chain (C<10), medium-chain (C12:0), and long-chain (C16:0-C24:0) fatty acids.
* **Physical state:** The degree of saturation determines whether the fat is solid or liquid at room temperature (e.g., ghee and butter have a higher degree of saturation compared to coconut oil and are harder/more solid).

**2. [[Unsaturated fatty acids]]:**
* Contain double bonds in *cis* or *trans* configuration. 
* *Cis* configurations are nutritionally beneficial, while *trans* configurations ([[trans fatty acids]]) are harmful.
* **Trans fats:** Occur naturally in small quantities. Artificial trans fats are created by passing hydrogen through liquid vegetable oils to solidify them (e.g., 'vanaspati'). Found in baked foods, pizzas, and burgers. They increase the risk of coronary artery disease by elevating low density lipoproteins (LDL) and lowering [[High Density Lipoprotein|high density lipoproteins]] (HDL).

**Unsaturated fatty acids are further subdivided into:**
* **Monounsaturated fatty acids (MUFAs):** Include olive oil, palm oil, groundnut oil, and mustard oil.
* **Polyunsaturated fatty acids (PUFAs):** Include corn oil, soybean oil, and sunflower oil. PUFAs are grouped into two series based on the position of the double bond: linoleic acid and alpha-linolenic acid.

### [[Essential fatty acids]] (EFAs)
Essential fatty acids cannot be synthesized in the human body and must be supplied through dietary sources. 

**Major EFAs (both are PUFAs):**
1. **Linoleic acid (LA):** Metabolized in the body to [[arachidonic acid]] (AA).
2. **Alpha-linolenic acid (ALA):** Metabolized to eicosapentaenoic acid (EPA), docosapentaenoic acid (DPA), and [[docosahexaenoic acid]] (DHA). EPA and DHA are critical components of the gray matter of the brain.

**Clinical Features of EFA deficiency:**
* Growth retardation
* [[Alopecia Areata|Alopecia]]
* [[Acute Diarrhoeal Diseases|Diarrhea]]
* Impaired wound healing
* Decreased calcium absorption and decreased calcium deposition in bones, leading to decreased bone strength

### Medium-chain triglycerides (MCTs)
MCTs are a specialized form of fat that serve as an immediate source of energy. 

* **Metabolism:** Transported directly from the small intestine to the liver through the portal vein and metabolized immediately.
* **Sources:** Coconut oil, palm kernel oil, and butter (contains ~15% MCT).
* **Benefits:** Improve endurance performance, promote fat metabolism, spare muscle glycogen, increase metabolic rate, maintain muscle mass, and lower blood cholesterol levels.
* **Caution:** Prolonged exclusive use of MCTs in excess can lead to [[Poly Unsaturated Fatty Acids#Essential Fatty Acid Deficiency|essential fatty acid deficiency]]. They should ideally be used in combination with long chain triglycerides (LCTs).

| Indications for MCT Oil Supplementation |
| :--- |
| [[Cystic fibrosis]] |
| Pancreatic insufficiency |
| Fat malabsorption |
| Idiopathic cholestasis |
| Short bowel syndrome |
| [[Cholelithiasis\|Gallstones]] |
| [[Epilepsy]] |
| [[Obesity]] |

### Cholesterol
* An important component of the cell membrane.
* Enables the body to produce steroid hormones and [[bile acids]].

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
