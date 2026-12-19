---
status: pending
tags: []
subject: Physiology
topic: Hemoglobin And Blood Indices
up: 433
---

# Types of Hemoglobin

### Normal Physiological Hemoglobins

In normal physiology, [[hemoglobin]] exists in several structurally distinct forms based on the combination of specific polypeptide chains (globins) paired with [[heme]] groups.

*   **Hemoglobin A (HbA):** 
    *   **Structure:** Composed of two alpha chains and two beta chains ($Î±_2Î²_2$).
    *   **Prevalence:** Constitutes about 97% of total hemoglobin in a normal adult.
*   **Hemoglobin A2 (HbA2):** 
    *   **Structure:** Composed of two alpha chains and two delta chains ($Î±_2Î´_2$).
    *   **Prevalence:** Constitutes about 2.5% to 3% of the total hemoglobin in a normal adult.
*   **Hemoglobin F (HbF / Fetal Hemoglobin):** 
    *   **Structure:** Composed of two alpha chains and two gamma chains ($Î±_2Î³_2$).
    *   **Clinical Significance:** The major hemoglobin during intrauterine life. It has a much higher affinity for oxygen compared to HbA, which confers a survival advantage for the fetus extracting oxygen from maternal blood. In conditions like [[sickle cell disease]], increasing HbF levels (e.g., with hydroxyurea) is therapeutically beneficial because it decreases the polymerization of deoxygenated HbS.

> [!warning] Diagram Alert
> pie chart showing the percentage distribution of normal physiological hemoglobins in a healthy adult

### Hemoglobin Ligands and Complexes

Depending on the specific gases or metabolic chemicals bound to the hemoglobin molecule, several normal and pathological complexes are formed:

*   **Oxyhemoglobin (HbO2):** Hemoglobin reversibly bound to oxygen. The iron atom in the heme ring remains in the ferrous ($Fe^{2+}$) state (oxygenation, not oxidation).
*   **Deoxyhemoglobin (Reduced Hemoglobin):** Hemoglobin that has released its oxygen to the tissues. It is responsible for the dark, bluish color of venous blood; levels > 5 g/dL lead to clinical [[Cyanosis in newborn|cyanosis]].
*   **Carbaminohemoglobin:** Hemoglobin bound directly to carbon dioxide ($CO_2$), aiding in the transport of $CO_2$ from the tissues back to the lungs.
*   **Carboxyhemoglobin (COHb):** 
    *   Formed when [[carbon monoxide]] (CO) binds to hemoglobin.
    *   **Pathology:** CO has an affinity for hemoglobin 210 times greater than that of oxygen. It severely impairs oxygen transport by preventing $O_2$ binding and shifting the [[oxygen-hemoglobin dissociation curve]] to the left.
    *   **Clinical Sign:** Patients often exhibit a characteristic cherry-red color in their skin, nail beds, and mucous membranes.
*   **[[Methemoglobinemia|Methemoglobin]]:** 
    *   Formed when the ferrous iron ($Fe^{2+}$) in the heme molecule is oxidized to the ferric state ($Fe^{3+}$).
    *   **Pathology:** Methemoglobin cannot bind oxygen. It occurs spontaneously in small amounts but is rapidly reduced back to Hb by the enzyme methemoglobin reductase. Excessive amounts (due to drugs like [[sulfonamides]] or nitrites) cause dark-colored blood and [[hypoxia]].
*   **[[Glycated Hemoglobin]] (HbA1c):**
    *   Formed by the non-enzymatic attachment of [[glucose]] to the terminal valine of the beta chains.
    *   **Clinical Significance:** Elevated in poorly controlled [[diabetes mellitus]]. Because the lifespan of a red blood cell is about 120 days, HbA1c provides a reliable index of the average [[Blood glucose homeostasis|blood glucose]] concentration over the preceding 3 months.
*   **Other Trace Complexes:** Include sulfhemoglobin, cyanmethemoglobin, and nitrosohemoglobin.

*Mnemonic for Hemoglobin Complexes:* **O**nly **D**octors **C**an **C**ure **M**y **G**lucose
(**O**xyhemoglobin, **D**eoxyhemoglobin, **C**arboxyhemoglobin, **C**arbaminohemoglobin, **M**ethemoglobin, **G**lycated hemoglobin)

### Abnormal Hemoglobins (Hemoglobinopathies)

Genetic mutations in the genes coding for globin chains result in abnormal hemoglobin variants, leading to [[hemoglobinopathies]]. The most clinically significant substitutions occur on the beta chain.

| Abnormal Hemoglobin | Gene Mutation / Amino Acid Substitution | Clinical Significance |
| :--- | :--- | :--- |
| **Hemoglobin S (HbS)** | [[Valine]] replaces [[Glutamic acid]] at position 6 on the $\beta$ chain. | Causes [[Sickle Cell Anemia\|sickle cell anemia]]. Deoxygenated HbS transforms into a stiff, gelatinous polymer that distorts the red blood cell into a crescent (sickle) shape, leading to vascular occlusion, [[infarction]], and severe pain. |
| **Hemoglobin C (HbC)** | [[Lysine]] replaces Glutamic acid at position 6 on the $\beta$ chain. | Causes a mild hemolytic anemia and leads to the formation of target cells and crystals within the [[Red Cells\|erythrocytes]]. |
| **Hemoglobin E (HbE)** | Lysine replaces Glutamic acid at position 26 on the $\beta$ chain. | Common in Southeast Asian populations; causes a mild [[Hypochromic Microcytic Anemia\|microcytic anemia]] and can interact severely with [[thalassemia]] traits. |
| **Hemoglobin M variants** | Multiple variants (e.g., $M_{Saskatoon}$, $M_{Milwaukee}$). | Substitutions (e.g., Tyrosine or Glutamic acid) stabilize the iron atom in the $Fe^{3+}$ state, leading to congenital methemoglobinemia and chronic cyanosis. |

> [!warning] Diagram Alert
> flowchart comparing the amino acid sequence of normal hemoglobin A beta chain with the sickle cell hemoglobin S beta chain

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
