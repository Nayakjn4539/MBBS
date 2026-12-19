---
status: pending
tags: []
subject: Physiology
topic: Blood Groups And Blood Transfusion
up: 448
---

# Erythroblastosis Fetalis

#### Overview and Etiology
*   **Definition:** Erythroblastosis fetalis is a severe, often fatal, condition characterized by the destruction of fetal red blood cells due to a maternal-fetal blood group mismatch. 
*   **Primary Cause:** It is primarily caused by Rh incompatibility.
*   **Maternal-Fetal Mismatch:** This condition develops when a mother with an Rh-negative blood group carries a fetus with an Rh-positive blood group during pregnancy.

#### Pathophysiology
*   **Initial Exposure:** Unlike the [[ABO blood group system]] where agglutinins develop spontaneously, anti-Rh agglutinins almost never occur naturally. A person must first be massively exposed to the Rh antigen to develop antibodies.
*   **Sensitization:** If fetal Rh-positive blood enters the maternal circulation (usually during the delivery of an Rh-positive firstborn), the mother's immune system is sensitized and begins actively producing maternal anti-Rh agglutinins.
*   **Subsequent Pregnancies:** During a subsequent pregnancy with another Rh-positive fetus, these maternal antibodies cross the placental barrier and attack the fetal red blood cells.
*   **Hemolysis:** The antigen-antibody reaction leads to massive erythrocyte destruction and severe [[Definition and Classification of Anemia|anemia]] in the developing fetus.

> [!warning] Diagram Alert
> flowchart illustrating the pathogenesis of erythroblastosis fetalis from maternal sensitization in the first pregnancy to fetal red blood cell hemolysis in subsequent pregnancies

#### Clinical Features and Complications
| Feature / Complication | Description |
| :--- | :--- |
| **Severe Anemia** | Massive destruction of fetal RBCs leads to profound anemia, which is a primary cause of fetal or neonatal death. |
| **[[Hereditary Hyperbillirubinemia\|Hyperbilirubinemia]]** | RBC breakdown releases large amounts of [[bilirubin]] into the fetal circulation. |
| **[[Pre-Hepatic Jaundice\|Kernicterus]]** | Precipitation of excess bilirubin in the neuronal cells of the brain. |
| **Neurological Damage** | Destruction of neuronal cells leads to permanent mental impairment and severe damage to the motor areas of the brain. |

*Mnemonic for Rh Incompatibility Risk:* 
**R**isk **H**igher when **M**om is **M**inus (Negative) and **B**aby is **P**lus (Positive).

#### Treatment and Management
*   **[[Neonatal Jaundice#Exchange Transfusion|Exchange Transfusion]]:** The primary, life-saving treatment for affected neonates is to replace the neonate's blood with Rh-negative blood.
*   **Procedure Details:**
    *   The donor Rh-negative blood is infused slowly over a period of 1.5 or more hours.
    *   Simultaneously, the neonate's own Rh-positive blood (which is being targeted by maternal antibodies) is removed.
*   **Treatment Goals:**
    *   To relieve the severe anemia.
    *   To keep the bilirubin level low and specifically prevent the development of kernicterus.
*   **Timeline & Resolution:** This transfusion procedure may be repeated several times during the first few weeks of life. Over a period of about 6 weeks, the transfused Rh-negative cells are eventually replaced by the infant's own newly produced Rh-positive cells. By this time, the dangerous maternal anti-Rh agglutinins will have been completely destroyed.

#### Prevention
*   **[[Passive Immunization]]:** The condition is effectively prevented by administering anti-D antibody to the Rh-negative mother. This passive immunization prevents the mother's immune system from actively recognizing the Rh antigen and developing her own permanent antibodies against future pregnancies.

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
