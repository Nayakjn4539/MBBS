---
status: pending
tags: []
subject: Pediatrics
topic: Hematological Disorders
up: 293
---

# Hereditary Spherocytosis

### Etiopathogenesis and Genetics
Hereditary spherocytosis (HS) is one of the most common inherited [[haemolytic anaemias]] encountered in pediatric practice. 
*   **Inheritance Pattern:** It is predominantly inherited as an autosomal dominant trait, although approximately 25% of cases present with neither parent affected, indicating a spontaneous mutation.
*   **Defect:** The primary physiological abnormality is an inherent instability of the red cell membrane. 
*   **Pathophysiology:** Because of the metabolic and structural membrane defect, the [[Red Cells|erythrocytes]] cannot maintain their normal biconcave shape and become spheroidal with a smaller diameter than normal cells. 
*   **Destruction:** These less compliant spherocytes are rapidly trapped and destroyed by macrophages in the spleen (extravascular haemolysis). 

> [!warning] Diagram Alert
> Flowchart illustrating the pathophysiology of Hereditary Spherocytosis, from red cell membrane structural defect to the loss of biconcave shape, leading to trapping and destruction by splenic macrophages

### Clinical Features
The clinical presentation of Hereditary spherocytosis is highly variable in its severity. Most affected children will manifest one or more of the cardinal features of the disease at some point.

*   **Classic Triad:** 
    1.  **[[Definition and Classification of Anemia|Anaemia]]:** Often presenting as pallor and lassitude.
    2.  **[[Jaundice]]:** Caused by elevated [[Bilirubin Metabolism|unconjugated bilirubin]] from excessive red cell breakdown.
    3.  **[[Spleenomegaly and Hypersplenism#Splenomegaly|Splenomegaly]]:** A consistent finding regardless of the degree of active haemolysis, due to splenic trapping and destruction of red cells.
*   **Neonatal Presentation:** It can cause haemolytic icterus (jaundice) in the neonatal period, and although rare, [[Pre-Hepatic Jaundice|kernicterus]] can occur. 
*   **Later Childhood/Adult Presentation:** May present insidiously with pallor and lassitude, or less often with distinct jaundice and highly coloured urine. 
*   **Complications:**
    *   **Acute haemolytic crises:** Characterized by severe anaemia and icterus requiring emergency treatment, though these are relatively uncommon. Crises can be provoked by intercurrent infections, notably parvovirus (causing an aplastic crisis).
    *   **Pigment gallstones:** High bilirubin turnover leads to the formation of biliary pigment stones, which may present as biliary colic in later childhood or adult life.
    *   **Acute Abdomen:** May occur secondary to [[splenic infarcts]].

### Investigations and Diagnosis
The diagnosis relies on evaluating the cellular components, chemistry, and specialized functional assays.

*   **Complete Blood Count (CBC) and Peripheral Blood Film:**
    *   Reveals microspherocytes, which appear smaller in diameter and unduly dark compared to normal biconcave erythrocytes (lacking central pallor).
    *   A significant reticulocytosis is usually present, especially during a crisis.
*   **Biochemical Tests:**
    *   Elevated serum unconjugated bilirubin.
    *   Urine dipstick is typically positive for urobilinogen but negative for bilirubin.
*   **Coombs Test (Direct Antiglobulin Test):** Must be **negative** to exclude autoimmune haemolytic anaemia, which can also present with spherocytes. 
*   **Osmotic Fragility Test:** Shows increased osmotic fragility of the red cells. The test is most reliable when performed quantitatively. 
*   **Imaging:** Routine [[ultrasonography]] of the gallbladder is recommended to detect the development of pigment gallstones. 

| Diagnostic Marker | Expected Finding in Hereditary Spherocytosis |
| :--- | :--- |
| **Haemoglobin** | Decreased (Anaemia) |
| **Reticulocyte count** | Increased |
| **Peripheral Smear** | Presence of microspherocytes and red cell fragments |
| **Coombs Test** | Negative |
| **Osmotic Fragility** | Increased |
| **Unconjugated Bilirubin** | Increased |

### Management 
The management of Hereditary spherocytosis focuses on maintaining adequate erythropoiesis and mitigating the effects of chronic hemolysis. 

#### Medical Management
*   **[[Folic Acid]] Supplementation:** Folic acid requirements are increased due to high red cell turnover, making regular supplementation essential to optimize [[erythropoiesis]]. 
*   **Blood Transfusion:** Chronic anaemia is typically well-tolerated, and transfusions are done as infrequently as symptoms allow. However, emergency blood transfusions are required for acute haemolytic crises or aplastic crises. Neonates may rarely require an [[Neonatal Jaundice#Exchange Transfusion|exchange transfusion]] for rapidly rising bilirubin to prevent kernicterus.

#### Surgical Management
*   **[[Splenectomy]]:** This is the definitive treatment to stop haemolysis. While it does not alter the inherent metabolic defect of the red cells, it results in a return to normal health and relieves symptoms. 
    *   *Timing:* Splenectomy should ideally be postponed until the child is about 5 years old to reduce the profound risk of overwhelming bacterial infections in infancy. Delaying beyond this age is generally not useful and may increase the risk of [[cholelithiasis]]. 
*   **[[Cholecystectomy]]:** Indicated and performed for symptomatic pigment gallstones, often simultaneously with the splenectomy. 

#### Perioperative and Post-Splenectomy Care
Because splenectomy renders the patient highly susceptible to encapsulated bacteria, strict prophylactic measures are mandatory:
*   **Vaccinations:** Patients must receive the polyvalent polysaccharide [[pneumococcal vaccine]], Haemophilus influenzae type B vaccine (HIB), and Meningococcal group C conjugate vaccine at least 2 weeks prior to elective splenectomy. 
*   **Antibiotic Prophylaxis:** Life-long oral prophylactic [[phenoxymethyl penicillin]] (Penicillin V) is prescribed. Erythromycin is used if the patient is allergic to penicillin.
*   **Malaria Precaution:** Children lacking a spleen are at severe risk for complicated malaria; rigorous precautions are necessary if traveling to malarious regions. 

***

### Mnemonic to Remember Hereditary Spherocytosis
**SPHERE**
*   **S** - **Splenomegaly** / **Splenectomy** (Definitive treatment)
*   **P** - **Pigment gallstones** (Common complication)
*   **H** - **Hereditary** (Autosomal Dominant) / **Haemolysis**
*   **E** - **Erythrocyte membrane defect** 
*   **R** - **Reticulocytosis**
*   **E** - **Extra fragile** (Increased osmotic fragility)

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
