---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Infancy And Childhood
up: 337
---


# Fetal Growth Restriction (FGR)

## Definition and Overview
Fetal Growth Restriction (FGR), previously referred to as Intrauterine Growth Restriction (IUGR), is defined as an infant whose birth weight is below the 10th percentile for their gestational age. It is a critical pediatric and obstetric condition representing a failure of the fetus to reach its intrinsic growth potential. 

FGR is distinct from being constitutionally small. A constitutionally small fetus is small but healthy, whereas a fetus with FGR has a pathologic restriction in growth, making the infant highly susceptible to perinatal morbidity and mortality, including [[cerebral palsy]], [[hypothermia]], [[Hypoglycemia in neonate|hypoglycemia]], and [[polycythemia]].

## Classification and Etiologies
The pathogenesis of Fetal Growth Restriction is traditionally subdivided into three broad categories: fetal, placental, and maternal factors. 

> [!warning] Diagram Alert
> flowchart illustrating the etiology of Fetal Growth Restriction divided into Fetal, Placental, and Maternal causes

### 1. Fetal Factors
Fetal factors involve intrinsic abnormalities in the fetus that compromise its inherent growth potential. These insults typically occur early in pregnancy.
*   **[[Chromosomal abnormalities]]:** Such as Trisomy 18 (Edwards syndrome), Trisomy 13 (Patau syndrome), and Trisomy 21 (Down syndrome).
*   **[[Congenital anomalies]]:** Structural malformations affecting major organs.
*   **[[Congenital infections]]:** Particularly the TORCH complex (Toxoplasmosis, Other [Syphilis, Parvovirus B19], Rubella, Cytomegalovirus, Herpes simplex). These infections induce extensive fetal damage and multisystem anomalies.

### 2. Placental Factors
These factors compromise the uteroplacental supply line, leading to inadequate delivery of nutrients and oxygen to the developing fetus.
*   **Placental insufficiency:** Due to poor maternal vascular remodeling.
*   **Vascular anomalies:** Such as a single umbilical artery, velamentous umbilical cord insertion, or umbilical cord knots.
*   **Placental pathology:** Placental abruption, [[placenta previa]], or [[Abnormalities of Placenta#Placental Infarction|placental infarction]].
*   **Multiple gestations:** Competing for placental resources, including conditions like Twin-to-twin transfusion syndrome occurring through anastomoses between two circulations.
*   **Confined placental mosaicism:** Genetic mutations present in the placenta but not in the fetus, leading to poor placental function.

### 3. Maternal Factors
Maternal factors are the most common cause of FGR. They typically result in decreased placental blood flow or decreased maternal blood oxygenation.
*   **Vascular diseases:** [[Pre-eclampsia]] and chronic [[Systemic hypertension|hypertension]] cause defective spiral artery remodeling, impairing blood flow.
*   **Maternal medical conditions:** [[Chronic kidney disease]], [[cyanotic heart disease]], and severe [[Definition and Classification of Anemia|anemia]].
*   **Toxins and Drugs:** Cigarette smoke-derived nicotine is a major factor; babies born to mothers who smoke often have a low birth weight and may be prone to [[sudden infant death syndrome]]. Consumption of alcohol leading to fetal alcohol syndrome, or use of illicit drugs (e.g., cocaine) heavily impairs growth.
*   **Maternal undernutrition:** Severe caloric or protein restriction during gestation.

---

## Symmetric vs. Asymmetric FGR

Understanding the morphological pattern of growth restriction is vital for identifying the underlying cause. FGR manifests in two primary forms:

| Feature | Symmetric FGR | Asymmetric FGR |
| :--- | :--- | :--- |
| **Onset** | Early in gestation (First trimester) | Later in gestation (Second/Third trimester) |
| **Head-to-Body Proportions** | Head and body are proportionally small | Head size is preserved (brain-sparing effect); abdomen/limbs are thin |
| **Pathogenesis** | Global impairment of cellular division | Preferential shunting of oxygenated blood to the brain and heart |
| **Cellular Defect** | Decreased cell number (Hypoplasia) | Decreased cell size (Hypotrophy) |
| **Classic Causes** | Fetal factors (e.g., Chromosomal abnormalities, [[Congenital Malformations of Newborn#TORCH Infections\|TORCH infections]]) | Maternal factors and Placental factors (e.g., Pre-eclampsia, Maternal smoking) |

> **💡 Mnemonic for FGR Types:**
> *   **F**etal causes = **F**irst trimester = **F**airly **S**ymmetric (Entire body is proportionally small).
> *   **M**aternal/Placental causes = **M**id-to-late pregnancy = **A**symmetric (Head is spared, abdomen is small).

## Pathological Consequences and Complications
Neonates with FGR are not just physically small; they suffer from multisystem physiological distress due to chronic in utero hypoxia and nutrient deprivation.
1.  **[[Perinatal Asphyxia]]:** Reduced placental reserves make the fetus highly vulnerable to the stresses of labor.
2.  **[[Meconium Aspiration Syndrome]]:** Intrauterine hypoxia stimulates fetal bowel movement and gasping, leading to meconium aspiration.
3.  **Hypothermia:** Due to a lack of subcutaneous fat and high surface-area-to-volume ratio.
4.  **Hypoglycemia:** Resulting from depleted hepatic glycogen stores and impaired gluconeogenesis.
5.  **Polycythemia:** Chronic intrauterine hypoxia stimulates increased [[erythropoietin]] production, leading to an elevated red blood cell mass.

*(Please note: The comprehensive classification of Fetal Growth Restriction detailed above utilizes standard pathological frameworks as the provided excerpts contain only fragmented text on this specific topic; independent verification of the external standard medical classifications is recommended.)*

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
