---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Infancy And Childhood
up: 343
---

# Non-Immune Hydrops

**Definition and Overview**
Non-immune hydrops (NIH) refers to the accumulation of excess fluid in fetal tissues and serous cavities (edema), occurring independently of maternal-fetal blood group incompatibility (such as Rh or ABO incompatibility). Currently, NIH accounts for the overwhelming majority of fetal hydrops cases in the Western world.

**Major Etiological Categories**
The three major causes of non-immune hydrops include cardiovascular defects, chromosomal anomalies, and fetal anemia. Other significant contributors include twin pregnancies and idiopathic causes.

#### 1. Cardiovascular Defects
*   **Mechanisms:** Both structural anomalies and functional defects (such as [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]]) can precipitate intrauterine cardiac failure and subsequent hydrops.
*   **Consequence:** The failing fetal heart is unable to maintain adequate venous return, leading to severe systemic venous congestion and massive transudation of fluid into fetal tissues.

#### 2. Chromosomal Anomalies
*   **[[Turner syndrome]] (45,X karyotype):** A classic and frequent cause of NIH. It is frequently associated with abnormalities of [[Tumors of Hypopharynx#Lymphatic Drainage|lymphatic drainage]] from the neck, which leads to postnuchal fluid accumulation known clinically as cystic hygromas. It is also highly associated with structural cardiac anomalies that directly contribute to hydrops.
*   **[[Chromosomal Abnormalities|Trisomy 21]] and Trisomy 18:** These chromosomal aberrations frequently feature severe structural cardiac anomalies, culminating in intrauterine cardiac failure and hydrops.

#### 3. Fetal Anemia
Severe fetal anemia (independent of immune haemolysis) can lead to high-output cardiac failure, tissue hypoxia, endothelial damage, and subsequent fluid leakage.
*   **Homozygous α-thalassemia:** The deletion of all four α-globin genes results in profound anemia. This is arguably the most common cause of non-immune hydrops in regions like Southeast Asia.
*   **[[Parvovirus infection|Parvovirus B19]] Infection:** This virus can cross the placenta and cause severe transplacental infection.
    *   *Pathogenesis:* The virus gains preferential entry into erythroid precursors (normoblasts).
    *   *Cellular Effect:* Viral replication leads to [[apoptosis]] of red cell progenitors, resulting in an isolated red cell aplasia.
    *   *Microscopic Finding:* Characteristic parvoviral intranuclear inclusions can be visualized within circulating and marrow erythroid precursors.

#### 4. Twin-to-Twin Transfusion
*   Approximately 10% of non-immune hydrops cases occur in the setting of monozygous twin pregnancies.
*   The condition is driven by vascular anastomoses between the two fetal circulations, leading to unequal volume distribution. This causes severe volume overload (and resulting hydrops) in one twin.

#### 5. Idiopathic Causes
*   In up to 20% of cases, the underlying cause of non-immune hydrops remains unknown despite extensive investigation.

> [!warning] Diagram Alert
> flowchart showing the major etiologies of non immune hydrops including cardiovascular defects chromosomal anomalies fetal anemia and twin to twin transfusion all converging on intrauterine cardiac failure and massive fetal edema

**Summary of Etiopathogenesis in Non-Immune Hydrops**

| Etiologic Category | Primary Examples/Mechanisms | Key Pathophysiologic Consequence |
| :--- | :--- | :--- |
| **Cardiovascular** | Structural malformations, arrhythmias | Intrauterine cardiac failure leading to systemic venous congestion. |
| **Chromosomal** | Turner syndrome (45,X), Trisomy 21, Trisomy 18 | Cardiac anomalies; lymphatic drainage defects causing cystic hygromas. |
| **Fetal Anemia** | Homozygous α-thalassemia, Parvovirus B19 | Hypoxia, high-output failure, red cell aplasia. |
| **Multifetal Gestation** | Monozygous twin pregnancies | Twin-to-twin transfusion due to vascular anastomoses. |
| **Idiopathic** | Unknown | Unidentified mechanisms leading to edema (up to 20% of cases). |

*Mnemonic for Major Causes of Non-Immune Hydrops:* **C C F T I**
*   **C**ardiovascular defects
*   **C**hromosomal anomalies
*   **F**etal anemia
*   **T**win-to-twin transfusion
*   **I**diopathic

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
