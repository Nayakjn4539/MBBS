---
status: pending
tags: []
subject: Biochemistry
topic: Energy Metabolism And Nutrition
up: 697
---
# Biochemical Alterations in PEM

### Biochemical Alterations in [[Kwashiorkor|Protein-Energy Malnutrition]] (PEM)

Protein-Energy Malnutrition (PEM) is a spectrum of severe nutritional deficiency disorders primarily affecting infants and children in developing nations. The two extreme clinical forms are Kwashiorkor (primarily a protein deficiency with adequate calories) and [[Marasmus]] (a severe deficiency of both calories and proteins). The biochemical alterations in these conditions reflect the body's attempt to adapt to [[starvation]] and the failure of normal metabolic processes.

> [!warning] Diagram Alert
> flowchart showing the metabolic shift from glycogenolysis to gluconeogenesis and lipolysis during starvation and the progression to PEM

#### 1. Alterations in Protein Metabolism and [[Plasma Proteins]]
The hallmark of PEM, particularly Kwashiorkor, is a severe derangement in protein synthesis.
*   **Hypoalbuminemia:** A severe drop in [[Albumin\|serum albumin]] (< 2 g/dL) is the most defining biochemical feature of Kwashiorkor. It leads to a decrease in intravascular colloid osmotic pressure, resulting in classic pitting [[edema]]. In Marasmus, albumin levels are only slightly reduced or normal (2–3 g/dL).
*   **Total Serum Proteins:** Markedly reduced in Kwashiorkor (often 5 to 6 g/dL). 
*   **A:G ratio (Albumin to Globulin Ratio):** The ratio is frequently reversed in Kwashiorkor because albumin falls drastically while $\gamma$-globulins often remain high (due to concurrent infections). The ratio is maintained in Marasmus.
*   **Amino Acid Pool:** Plasma levels of [[proteins#Essential Amino Acids|essential amino acids]] drop significantly, impairing the synthesis of structural proteins and enzymes. 

#### 2. Alterations in Lipid Metabolism
*   **[[Fatty Liver]] (Hepatic Steatosis):** Prominently seen in Kwashiorkor but rare in Marasmus. The biochemical basis is the severe deficiency of [[amino acids]], which impairs the synthesis of [[apolipoproteins]]. Without apolipoproteins, the liver cannot package and export triacylglycerol as Very Low-Density Lipoprotein (VLDL). This results in the entrapment and accumulation of fat in the [[Bilirubin Metabolism|hepatocytes]].
*   **[[Plasma Lipids]]:** In Kwashiorkor, there is a marked fall in the plasma levels of [[cholesterol]], triacylglycerol, and $\beta$-lipoproteins. In Marasmus, lipid levels are usually not heavily affected as the body continuously mobilizes fat stores for energy.

#### 3. Alterations in Carbohydrate Metabolism
*   **Fasting Hypoglycemia:** Frequently observed in Kwashiorkor due to depleted [[glycogen]] stores and impaired [[gluconeogenesis]] (arising from a lack of glucogenic amino acid precursors and liver dysfunction). Hypoglycemia is less constant in Marasmus because the body successfully adapts by mobilizing muscle proteins for gluconeogenesis.

#### 4. Hormonal Alterations
*   **Serum Cortisol:** Markedly **increased** in Marasmus as an adaptive stress response to mobilize muscle proteins and fat stores. It is **decreased** or normal in Kwashiorkor, which explains the failure of the body to adapt and mobilize tissue reserves effectively.
*   **[[Insulin]]:** Levels are generally low in both conditions due to reduced carbohydrate intake, although in Kwashiorkor, the presence of dietary carbohydrates might intermittently stimulate insulin secretion, further inhibiting [[lipolysis]] and muscle proteolysis (preventing adaptation).

#### 5. Alterations in Electrolytes and Water Balance
*   **Potassium Depletion:** A marked intracellular depletion of [[potassium]] is a constant and dangerous alteration in Kwashiorkor, often exacerbated by chronic [[Epidemiology & control of acute diarrheal disease|diarrhea]]. 
*   **Other Electrolytes:** Severe depletion of [[magnesium]] and inorganic phosphorus is also highly characteristic of Kwashiorkor. 

#### 6. Enzymatic and Hematological Alterations
*   **Serum Enzymes:** The activity of various circulating and digestive enzymes, including amylase, [[alkaline phosphatase]], [[lipase]], and intestinal disaccharidases, is frequently reduced in Kwashiorkor due to the lack of amino acids for their synthesis.
*   **[[Basal Metabolic Rate]] (BMR):** Usually subnormal in both conditions due to the loss of lean tissue and adaptive down-regulation of metabolism.
*   **[[Definition and Classification of Anemia|Anemia]]:** Mild to moderate anemia is a constant finding. It is mostly due to the deficiency of [[iron]], [[copper]], and protein required for [[hemoglobin]] synthesis.

---

### Comparative Biochemical Features: Marasmus vs. Kwashiorkor

| Biochemical Parameter | Marasmus | Kwashiorkor |
| :--- | :--- | :--- |
| **Serum albumin** | Normal or slightly decreased (2–3 g/dL) | Severely decreased (< 2 g/dL) |
| **Total Serum Proteins** | Reduced, but A:G ratio is maintained | Severely reduced, A:G ratio is reversed |
| **Serum Cortisol** | Increased | Normal or Decreased |
| **Fasting Blood Glucose** | Decreased (but hypoglycemia is not constant) | Decreased (hypoglycemia is very common) |
| **Fatty Liver** | Absent/Not common | Present (due to apolipoprotein deficiency) |
| **Plasma Lipids** | Not significantly altered | Decreased cholesterol, triacylglycerol |
| **Electrolytes (K+, Mg2+)** | Normal or mild loss | Marked intracellular depletion |
| **Serum Enzymes** | Not much alteration | Significantly reduced (e.g., amylase, alkaline phosphatase) |

> [!warning] Diagram Alert
> Tabular or side-by-side visual comparison of a marasmic child (muscle wasting, absent subcutaneous fat) versus a kwashiorkor child (edema, hepatomegaly, flaky skin)

### Mnemonic for Kwashiorkor Biochemical & Clinical Features
To remember the major hallmarks of Kwashiorkor, use the mnemonic **FLAKE**:
*   **F** - **Fatty liver** (due to decreased apolipoproteins)
*   **L** - **Lethargy** and apathy
*   **A** - **[[Albumin]]** is extremely low (Hypoalbuminemia)
*   **K** - **K+ (Potassium)** depletion
*   **E** - **Edema** (pitting type, due to low oncotic pressure)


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
