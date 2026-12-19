---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 576
---

# Thalassemia

### Overview of Thalassemia

Thalassemia encompasses a group of hereditary hemolytic anemia disorders characterized by an impairment or imbalance in the synthesis of the globin chains of [[hemoglobin]]. 
* **Nature of the Defect:** Unlike qualitative hemoglobinopathies (such as [[Sickle Cell Anemia|sickle cell anemia]]) where an abnormal protein is formed, thalassemia is a quantitative defect. It presents as "normal hemoglobins in abnormal proportions" because the gene function is altered, decreasing production, but the amino acid sequence of the synthesized polypeptide chains remains normal.
* **Epidemiology:** The disease is most common in populations of Mediterranean, Asian, and African descent.
* **Heterozygote Advantage:** Individuals carrying a heterozygous thalassemia trait show increased resistance to [[malaria]], providing a selective survival advantage in endemic regions.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of thalassemia from globin chain imbalance to precipitation of inclusion bodies, membrane damage, and resultant hemolytic anemia

### Pathophysiology 

Normal hemoglobin (HbA) requires a perfectly coordinated 1:1 ratio of α-globin to β-globin chains (α2β2). 
1. **Chain Imbalance:** When the synthesis of one type of chain is reduced or absent, the unaffected chains continue to be synthesized at normal rates.
2. **Precipitation:** Lacking their complementary partners, the excess chains cannot form stable tetramers. They aggregate and precipitate within the developing [[Red Cells|erythrocytes]], forming [[Pathogenesis of Viral Infections#Inclusion Bodies|inclusion bodies]] (such as Heinz bodies).
3. **Cellular Damage:** These precipitates damage the red blood cell membrane.
4. **Hemolysis:** The membrane damage leads to premature destruction of red cells in the bone marrow (ineffective erythropoiesis) and the spleen (hemolysis), resulting in profound anemia.

---

### Classification of Thalassemias

#### 1. Alpha (α) Thalassemia
α-Thalassemia is caused by the decreased synthesis or complete absence of the α-globin chain.
* **Genetics:** The α-globin chain is encoded by four copies of the α-globin gene, located on chromosome 16 (two on each chromosome).
* **Mechanism:** Most commonly caused by gene deletion.
* The severity depends entirely on the number of missing genes.

| Condition | Defective Genes | Clinical Features & Hemoglobin Type |
| :--- | :--- | :--- |
| **Silent Carrier** | 1 gene deleted (-α/αα) | Completely asymptomatic. No physical manifestations. |
| **α-Thalassemia Trait** | 2 genes deleted (-α/-α or --/αα) | Mild microcytic hypochromic anemia. Generally requires no treatment. |
| **Hemoglobin H Disease** | 3 genes deleted (--/-α) | Moderate to severe hemolytic anemia. Excess β-chains form β4 tetramers, known as Hemoglobin H (HbH). |
| **Hydrops Fetalis** | 4 genes deleted (--/--) | Lethal condition. Fetal death usually occurs in utero or shortly after birth. Excess γ-chains form γ4 tetramers, known as Hemoglobin Barts. |

> **Mnemonic for α-Thalassemia Progression:**
> **S**ome **T**halassemias **H**ave **H**ydrops 
> (**S**ilent carrier [1 gene] ➔ **T**rait [2 genes] ➔ **H**bH Disease [3 genes] ➔ **H**ydrops fetalis [4 genes])

#### 2. Beta (β) Thalassemia
β-Thalassemia is caused by decreased (β+) or absent (β0) synthesis of the β-globin chain.
* **Genetics:** The β-globin chain is encoded by two copies of the β-globin gene, located on chromosome 11 (one on each chromosome).
* **Mechanism:** Unlike α-thalassemia, β-thalassemia is primarily caused by point mutations affecting promoter regions, RNA processing (splicing defects), or resulting in premature chain termination (nonsense mutations/frameshifts).

| Condition | Genetics | Clinical Features & Hemoglobin Type |
| :--- | :--- | :--- |
| **β-Thalassemia Minor (Trait)** | Heterozygous (One defective gene) | Usually asymptomatic or mild anemia. Compensatory increase in HbA2 (α2δ2) and sometimes HbF (α2γ2). |
| **β-Thalassemia Major (Cooley's Anemia)** | Homozygous (Two defective genes) | Severe anemia manifesting months after birth (once protective HbF levels fall). Massive excess of α-chains precipitate. Requires lifelong transfusions. |

---

### Clinical Features & Laboratory Findings

**Clinical Manifestations (Primarily in Thalassemia Major):**
* **Severe Anemia:** Manifests typically in the first or second year of life.
* **Extramedullary Hematopoiesis:** The body attempts to compensate for extreme anemia by expanding bone marrow into flat bones. 
  * Results in characteristic "Mongoloid features" (prominent forehead, malar eminences) and stunted growth. 
  * X-ray of the skull reveals a classic "hair-on-end" appearance.
* **Organomegaly:** Massive hepatosplenomegaly and hypersplenism due to red cell destruction and extramedullary blood production.

**Laboratory Investigations:**
* **Blood Smear:** Reveals microcytic hypochromic anemia, marked anisopoikilocytosis, target cells, basophilic stippling, and nucleated red blood cells.
* **Hemoglobin Electrophoresis:** 
  * In β-thalassemia minor/major: Elevations in HbA2 and HbF, with decreased or absent HbA.
  * In α-thalassemia: Presence of Hemoglobin H (β4) or Hemoglobin Barts (γ4).

---

### Management & Treatment

* **Blood Transfusions:** Regular transfusions are the primary therapy for severe forms (e.g., Thalassemia Major) to correct the severe anemia and suppress ineffective marrow expansion.
* **Management of Complications:** 
  * **Iron Overload:** Repeated blood transfusions inevitably lead to iron overload, causing hemosiderosis which damages the liver, heart, and endocrine organs. This condition requires lifelong iron chelation therapy to prevent fatal organ failure.
* **Surgical:** [[Splenectomy]] may be considered to reduce the destruction of transfused and native red blood cells (reducing the degree of anemia).
* **Curative Therapy:** [[Hematopoietic Growth Factors|Hematopoietic stem cell transplantation]] (or [[Bone Marrow Examination and Biopsy\|bone marrow transplantation]]) remains the only definitively curative option available for severe cases.
* **Gene Therapy:** Undergoing trials, using viral vectors to replace defective globin genes or utilizing [[CRISPR-Cas9]] tools for genomic editing in stem cells.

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
