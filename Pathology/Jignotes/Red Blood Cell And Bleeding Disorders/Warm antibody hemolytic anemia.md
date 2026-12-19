---
status: pending
tags: []
subject: Pathology
topic: Red Blood Cell And Bleeding Disorders
up: 489
---

# Warm antibody hemolytic anemia

### **Warm Antibody Autoimmune Hemolytic Anemia (AIHA)**

**Overview**
*   Warm antibody autoimmune hemolytic anemia accounts for approximately 80% of all cases of [[immunohemolytic anemia]].
*   It is characterized by the production of autoantibodies (most commonly IgG antibodies, and occasionally IgA antibodies) that bind stably to red blood cells at normal body temperature (37°C).
*   The condition primarily results in **[[Fate of Destroyed Red Cells#Extravascular Hemolysis|extravascular hemolysis]]** rather than intravascular destruction.

**Aetiology and Classification**
The disorder is broadly divided into primary (idiopathic) and secondary causes based on the presence or absence of an underlying condition.

*   **Primary (Idiopathic):** Accounts for roughly 50% of cases, where no underlying disease or trigger can be identified.
*   **Secondary Causes:** 
    *   **Autoimmune disorders:** [[Systemic lupus erythematosus]] (SLE) is the most common and classic autoimmune cause.
    *   **Hematologic malignancies:** [[Chronic lymphocytic leukemia]] (CLL) and various [[Lymphoma|lymphomas]] are frequently associated.
    *   **Drugs:** Classically associated with medications such as penicillin, cephalosporins, methyldopa, and quinidine. These drugs can act by altering the red cell membrane or acting as haptens.
    *   **Infections:** Certain viral and bacterial infections can trigger the autoimmune process.

> *Mnemonic for Secondary Causes of Warm AIHA:*
> **WARM CD’S**
> *   **C**LL
> *   **D**rugs (Penicillin, Cephalosporins, Methyldopa)
> *   **S**LE

> *Mnemonic for Antibody Type:*
> **Warm is Great (IgG)**: Warm AIHA is mediated by IgG antibodies which react at warm core temperatures. (Conversely, Cold is Miserable (IgM) for Cold AIHA).

**Pathogenesis**
The destruction of red blood cells in warm AIHA is predominantly extravascular, occurring primarily within the [[spleen]].
1.  **Antibody Binding:** IgG antibodies bind to surface antigens on the red blood cell membrane optimally at 37°C in the central circulation.
2.  **Macrophage Recognition:** The coated RBCs travel through the splenic cords, where the Fc portion of the attached IgG is recognized by **Fc receptors** on splenic macrophages. The presence of complement (C3) on the cell surface can further enhance this red cell-leukocyte interaction.
3.  **Partial Phagocytosis:** Instead of engulfing the entire cell, the macrophages "bite" off portions of the antibody-coated cell membrane during a process of "partial" phagocytosis.
4.  **Spherocyte Formation:** The loss of membrane forces the red cells to lose their normal biconcave disc shape and undergo a spherical transformation, becoming **spherocytes** (acquired spherocytosis).
5.  **Splenic Trapping:** These spherocytes are rigid and less deformable. As they attempt to pass through the splenic microcirculation again, they are trapped and completely destroyed by the reticuloendothelial system, leading to extravascular hemolysis.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Warm AIHA, starting from IgG binding to RBCs at 37°C, followed by macrophage Fc receptor interaction in the spleen, partial phagocytosis, formation of spherocytes, and ultimate destruction via extravascular hemolysis

**Clinical Features**
*   **Age of Onset:** Occurs most commonly in individuals over 50 years of age, though secondary forms (like those due to SLE) can present in much younger patients.
*   **Symptoms of Anemia:** Patients present with symptoms of reduced oxygen-carrying capacity, including fatigue, pallor, and weakness.
*   **[[Jaundice]]:** Mild jaundice is a common clinical finding due to increased unconjugated bilirubin from accelerated red cell breakdown.
*   **[[Spleenomegaly and Hypersplenism#Splenomegaly|Splenomegaly]]:** Moderate enlargement of the spleen is usually present due to the marked hyperplasia of splenic phagocytes that are actively engaged in destroying red cells.

**Laboratory Diagnosis**
Diagnosis requires demonstrating evidence of hemolysis alongside confirmation of an immune-mediated mechanism.

| Diagnostic Category | Expected Findings |
| :--- | :--- |
| **Peripheral Blood Smear** | Presence of **spherocytes** (smaller, hyperchromatic red cells lacking central pallor). Polychromasia (reticulocytosis) is also seen, reflecting a compensatory increase in bone marrow production. |
| **Direct Antiglobulin Test (DAT) / Coombs test** | **Positive**. This is the definitive diagnostic test, which directly detects the presence of IgG and/or complement bound to the surface of the patient's red blood cells *in vivo*. |
| **Hemolysis Markers** | Decreased serum haptoglobin, elevated lactate dehydrogenase (LDH), and elevated unconjugated bilirubin point to red cell destruction. Features of intravascular hemolysis (hemoglobinemia, hemoglobinuria, hemosiderinuria) are characteristically *absent* since the hemolysis is extravascular. |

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
