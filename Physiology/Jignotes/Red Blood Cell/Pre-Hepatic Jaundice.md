---
status: pending
tags: []
subject: Physiology
topic: Red Blood Cell
up: 428
---

# Pre-Hepatic Jaundice

**Pre-hepatic jaundice**, also commonly referred to as **hemolytic jaundice**, is a condition characterized by the excessive destruction of red blood cells (RBCs) prior to the processing of [[bilirubin]] by the liver. The hyper-destruction of erythrocytes overwhelms the liver's normal conjugating capacity, leading to an accumulation of pigment in the bloodstream.

#### Pathophysiology
The normal lifespan of a red blood cell is approximately 120 days. When cells become senescent or abnormal, they undergo destruction primarily via the reticuloendothelial system (extravascular) or within the circulation (intravascular).
1. **Hemoglobin Breakdown**: Excessive hemolysis releases large amounts of [[hemoglobin]] into the plasma, which is then degraded into [[heme]] and globin.
2. **Bilirubin Production**: The porphyrin ring of heme is cleaved by the microsomal enzyme heme oxygenase to yield biliverdin (releasing carbon monoxide). Biliverdin is subsequently reduced to [[Bilirubin Metabolism|unconjugated bilirubin]] by the enzyme biliverdin reductase. 
3. **Transport in Blood**: Unconjugated bilirubin is highly lipid-soluble and water-insoluble, so it circulates tightly bound to plasma [[albumin]].
4. **Hepatic Overload**: The rate of bilirubin production vastly exceeds the rate of hepatic uptake and conjugation by UDP-glucuronosyltransferase. Consequently, unconjugated bilirubin builds up in the systemic circulation.
5. **Increased Excretion Products**: The liver still operates at maximum capacity to conjugate and secrete bilirubin into the biliary tract. This massive delivery of [[Conjugated Billirubin#Conjugated Bilirubin|conjugated bilirubin]] into the intestine leads to vastly increased conversion into stercobilinogen and urobilinogen.

> [!warning] Diagram Alert
> flowchart of bilirubin metabolism and the pathophysiology of pre-hepatic hemolytic jaundice

#### Etiology (Causes)
The causes of pre-hepatic jaundice can be categorized based on the nature of the erythrocyte defect or the external destructive force:

*   **Congenital / Hereditary Defects:**
    *   **Membrane defects:** [[Hereditary spherocytosis]] (mutations in spectrin, ankyrin, or band 3).
    *   **Hemoglobinopathies:** [[Sickle cell anemia]] (formation of hemoglobin S) and [[Thalassemia]] (defective globin chain synthesis).
    *   **Enzymopathies:** [[Glucose-6-phosphate dehydrogenase deficiency]] (G6PD deficiency).
*   **Acquired Defects:**
    *   **Immune-mediated:** [[Auto-immune hemolytic anemia|Autoimmune hemolytic anemia]] and [[Erythroblastosis fetalis]] ([[Hemolytic disease of the newborn]] due to Rh incompatibility).
    *   **Infections:** [[Malaria]] (destruction of RBCs by the parasite).
    *   **Transfusion reactions:** Mismatched blood transfusion causing acute intravascular hemolysis.

> **Mnemonic for Causes of Pre-Hepatic Jaundice:**
> Remember the word **SMASH** to recall the major causes of erythrocyte destruction:
> **S**ickle cell anemia / Spherocytosis
> **M**alaria / Mismatched blood transfusion
> **A**utoimmune hemolytic anemia
> **S**tructural enzyme defects (G6PD)
> **H**emolytic disease of the newborn

#### Clinical Features
*   **Yellowish Discoloration**: Sclera, skin, and mucous membranes turn yellow due to tissue deposition of unconjugated bilirubin.
*   **Dark-Brown Stool**: Caused by the significantly increased excretion of fecal stercobilinogen.
*   **Neurological Risks in Neonates**: Because unconjugated bilirubin is lipid-soluble, massive elevations in newborns can cross the immature Blood-Brain Barrier and deposit in the [[basal ganglia]], causing [[Pre-Hepatic Jaundice\|kernicterus]].
*   **Anemia Symptoms**: Fatigue, pallor, and weakness are common due to the underlying hemolytic anemia.
*   **Organomegaly**: [[Spleenomegaly and Hypersplenism#Splenomegaly|Splenomegaly]] is frequently observed, as the [[spleen]] is the primary site of extravascular clearance of abnormal RBCs.

#### Laboratory Findings
In pre-hepatic jaundice, the primary functional failure is the RBC survival, not hepatic or biliary failure. The laboratory values heavily reflect this isolated hemolysis.

| Diagnostic Parameter | Finding in Pre-Hepatic (Hemolytic) Jaundice |
| :--- | :--- |
| **Serum Total Bilirubin** | Elevated |
| **Serum Unconjugated Bilirubin (Indirect)** | Markedly Elevated |
| **Serum Conjugated Bilirubin (Direct)** | Normal |
| **[[Bilirubin Metabolism\|Van den Bergh reaction]]** | Indirect positive |
| **Urine Bilirubin** | Absent (acholuric jaundice); unconjugated bilirubin is bound to albumin and cannot be filtered by the kidneys |
| **Urine Urobilinogen** | Markedly Increased |
| **Fecal Stercobilinogen** | Markedly Increased (Dark stool) |
| **[[Liver Function Tests]] (AST, ALT, ALP)** | Normal |
| **Reticulocyte Count** | Elevated (Compensatory response by the bone marrow to replace destroyed RBCs) |
| **[[Dengue Syndrome\|Hematocrit]] & Hemoglobin** | Decreased (Indicative of underlying [[Definition and Classification of Anemia\|anemia]]) |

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
