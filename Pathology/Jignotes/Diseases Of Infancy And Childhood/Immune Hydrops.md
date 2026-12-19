---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Infancy And Childhood
up: 342
---

# Immune Hydrops

### Immune Hydrops and [[Hemolytic Disease of the Newborn]]

**Pathogenesis and Etiology**
*   **Hemolytic disease of the newborn (HDN)** is the primary underlying mechanism of immune hydrops. It is defined as an **alloimmune hemolytic anemia** that develops in the fetus and the newborn infant.
*   The condition is triggered when maternal **IgG antibodies** are produced against a foreign blood group antigen present on the fetal red blood cells. 
*   Because IgG antibodies are capable of crossing the placenta, they enter the fetal circulation and coat the fetal erythrocytes. The destruction of these antibody-coated red blood cells predominantly occurs via **[[Fate of Destroyed Red Cells#Extravascular Hemolysis|extravascular hemolysis]]**.

**Morphology and Hematological Findings**
*   **Leukoerythroblastic reaction**: Severe fetal hemolysis, classically termed **[[erythroblastosis fetalis]]**, prompts a massive compensatory release of immature cells from the bone marrow. This produces a leukoerythroblastic blood picture characterized by circulating immature myeloid cells and nucleated red blood cells.
*   **Spherocytosis**: In specific forms of HDN, such as **ABO hemolytic disease of the newborn**, the peripheral blood smear characteristically reveals the presence of spherocytes (spheroidal red blood cells lacking their normal central pallor).

**Laboratory Diagnosis and Assessment**
*   **Direct Coombs' test**: Also known as the direct antiglobulin test, this is the hallmark diagnostic test. It is positive in HDN, successfully demonstrating the presence of maternal antibodies bound *in vivo* to the fetal red blood cells.
*   **Amniotic fluid bilirubin**: **Liley's graph** is a diagnostic tool utilized to assess the severity of HDN. It evaluates the optical density of amniotic fluid bilirubin in direct correlation with the gestational age of the fetus.

**Non-Immune Causes of Hydrops Fetalis**
While immune hydrops is driven by maternal alloimmunization, hydrops fetalis can also be non-immune in origin. Important causes documented include:
*   **Alpha-Thalassemia Major**: A complete deletion of all four alpha-globin genes (--/--) results in the formation of **Hb Barts** (γ4 tetramers), comprising 80-100% of the hemoglobin at birth. The inability of Hb Barts to release oxygen leads to severe fetal hypoxia and fatal fetal hydrops, which is incompatible with life.
*   **Viral Infections**: In utero viral infections, specifically by **[[Parvovirus infection|Parvovirus B19]]**, can cause **[[pure red cell aplasia]]** (a profound hypoproliferative anemia) by suppressing red blood cell production.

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
