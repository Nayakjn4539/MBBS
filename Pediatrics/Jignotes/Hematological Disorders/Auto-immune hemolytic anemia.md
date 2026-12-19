---
status: pending
tags: []
subject: Pediatrics
topic: Hematological Disorders
up: 295
---

# Auto-immune hemolytic anemia

# Autoimmune Hemolytic Anemia (AIHA)

## Definition and Etiology
[[Auto-immune hemolytic anemia|Autoimmune hemolytic anemia]] (AIHA) is an acquired form of hemolytic anemia characterized by a shortened red blood cell lifespan due to immune-mediated destruction. This destruction is driven by autoantibodies directed against the patient's own red cell antigens. While individually uncommon in pediatric practice, it can present as an acute, life-threatening emergency. 

AIHA is broadly classified into two major types based on the optimal temperature at which the autoantibodies bind to the [[Red Cells|erythrocytes]]:

### 1. Warm Antibody-Induced Hemolytic Anemia
*   **Antibody Type:** Mediated primarily by **IgG antibodies**.
*   **Optimal Temperature:** Maximal activity occurs at normal body temperature (**37°C**).
*   **Clinical Context:** This is the most common form and can be severe or life-threatening.
*   **Associations:**
    *   **Idiopathic** (occurring without an apparent underlying disease).
    *   Secondary to connective tissue diseases like **[[systemic lupus erythematosus]] (SLE)** or **[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]**.
    *   Secondary to exposure to certain **drugs**.

### 2. Cold Hemagglutinin Disease
*   **Antibody Type:** Mediated primarily by **IgM antibodies**.
*   **Optimal Temperature:** High affinity for red cell antigens in cold environments (**0°–10°C**).
*   **Associations:** Most commonly arises secondary to underlying infections, notably:
    *   **[[Mycoplasma pneumoniae]]**
    *   **[[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]]** (CMV)
    *   **[[Epstein-Barr virus]]** (causing **[[infectious mononucleosis]]**)
    *   **[[Mumps]]**

### Table: Comparison of Warm vs. Cold AIHA

| Feature | Warm Autoimmune Hemolytic Anemia | Cold Hemagglutinin Disease |
| :--- | :--- | :--- |
| **Antibody Class** | IgG antibodies | IgM antibodies |
| **Optimal Temperature** | 37°C | 0°–10°C |
| **Common Etiologies** | Idiopathic, Systemic lupus erythematosus, Rheumatoid arthritis, Drugs | Mycoplasma pneumoniae, Cytomegalovirus, Mumps, Infectious mononucleosis |
| **Severity** | Often severe and life-threatening | Generally milder |

## Clinical Features
The presentation of AIHA is highly variable and can manifest acutely or progressively over time.

**Acute Presentation:**
*   Rapidly progressive **pallor** and **[[Bilirubin Metabolism|icterus]]** (jaundice).
*   Constitutional symptoms such as [[fever]], backache, and limb pains.
*   Gastrointestinal symptoms including [[Chronic abdominal pain|abdominal pain]], vomiting, and [[Epidemiology & control of acute diarrheal disease\|diarrhea]].
*   **Hemoglobinuria** (passing dark or red urine) and **oliguria**.

**Insidious Presentation:**
*   Gradual development of listlessness, lethargy, and pallor.
*   Mild icterus.

**Physical Examination Findings:**
*   **[[Spleenomegaly and Hypersplenism#Splenomegaly|Splenomegaly]]** is a common and prominent finding regardless of the severity of hemolysis.

## Laboratory Investigations and Diagnosis
The diagnosis of AIHA requires confirming the presence of hemolysis and identifying the immune-mediated mechanism.

*   **Complete Blood Count (CBC):**
    *   Reduced [[hemoglobin]] levels indicating [[Definition and Classification of Anemia|anemia]].
    *   Marked **reticulocytosis** (reflecting compensatory [[erythropoiesis]]).
*   **[[Myelophthisic Anemia#Peripheral Blood Smear|Peripheral Blood Smear]]:**
    *   Reveals **microspherocytes** (spheroidal red cells with a smaller diameter, lacking central pallor).
    *   Presence of **erythroblasts** (nucleated red blood cells).
*   **Direct Coombs Test (Direct Antiglobulin Test):**
    *   **Positive** result is the diagnostic hallmark, demonstrating [[antibodies]] and/or [[Complement System|complement]] coating the erythrocytes. *Note: This differentiates AIHA from [[hereditary spherocytosis]], which presents with a negative Coombs test.*
*   **Biochemical Markers of Hemolysis:**
    *   Elevated serum **unconjugated bilirubin**.
    *   Excess **urobilinogen** in the urine, giving it a dark color.
    *   Increased **osmotic fragility** of the red cells (similar to hereditary spherocytosis).

> [!warning] Diagram Alert
> Flowchart demonstrating the diagnostic algorithm for hemolytic anemia differentiating immune (Coombs positive) from non-immune (Coombs negative) causes and subsequent typing.

## Management and Treatment
The therapeutic approach depends on the severity of the anemia and the rate of hemolysis.

**1. Supportive Care and Transfusion:**
*   Mild cases may not require any specific therapeutic intervention.
*   In children presenting with significant or acute anemia, emergency **[[Cross Matching and Principles of Blood Transfusion|blood transfusion]]** (packed red cells) may be life-saving. Cross-matching can be technically challenging due to the presence of autoantibodies. 

**2. Pharmacotherapy:**
*   **Corticosteroids** are the first-line therapy, particularly for warm-type AIHA.
*   **Dosage:** Oral **[[prednisolone]]** at **2 mg/kg/day** is given until the hemolysis is adequately controlled.
*   **Maintenance:** The dose is progressively tapered to the lowest possible maintenance dose that sustains a reasonable hemoglobin concentration (**10–12 g/dL**).
*   **Adverse Effects:** Prolonged corticosteroid use requires careful monitoring for side effects such as [[osteoporosis]], [[diabetes mellitus]], and [[immunosuppression]]. Patients on prolonged steroids are at high risk for severe infections (e.g., severe [[chickenpox]]) and should receive passive immunization with **varicella-zoster immune globulin** if exposed.

**3. Surgical Intervention:**
*   **[[Splenectomy]]** is considered in refractory cases where hemolysis cannot be controlled with a reasonable dosage of corticosteroids or if the side effects of steroids become unacceptable. 

## Mnemonic
To easily remember the characteristics of the two main types of antibodies in AIHA:
*   **WARM** weather is **G**reat = Ig**G** binds at 37°C (**warm**).
*   **COLD** weather makes me **M**iserable = Ig**M** binds at 0–10°C (**cold**) and is associated with **M**ycoplasma, **M**umps, and **M**ononucleosis.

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
