---
status: pending
tags: []
subject: Pediatrics
topic: Hematological Disorders
up: 294
---

# Abnormalities is Red cell glycolysis

# Abnormalities in Red Cell Glycolysis and Metabolism

Mature red blood cells (RBCs) lack mitochondria and rely exclusively on anaerobic metabolism for their energy and survival. The primary pathways involved in red cell metabolism are the Embden-Meyerhof glycolytic pathway, which generates [[Adenosine Triphosphate|ATP]], and the hexose monophosphate pathway (HMP shunt), which protects the cell from [[oxidative stress]]. Metabolic abnormalities involving the enzymes of these pathways lead to premature red cell destruction and haemolytic anaemia. 

> [!warning] Diagram Alert
> Flowchart of the Embden-Meyerhof glycolytic pathway and Hexose Monophosphate shunt highlighting the enzymatic blocks in Pyruvate Kinase deficiency and G6PD deficiency

### Pyruvate Kinase Deficiency
Pyruvate kinase deficiency is the most common red cell enzyme deficiency involving the glycolytic pathway and is particularly prevalent in North European populations. 

**Pathophysiology**
*   A defect in the pyruvate kinase enzyme disrupts the final step of [[glycolysis]], leading to a failure to generate adequate ATP.
*   The lack of energy compromises the structural integrity of the red cell membrane, resulting in premature destruction and chronic haemolysis. 

**Clinical Features**
*   Presents most commonly in the neonatal period with [[Definition and Classification of Anemia|anaemia]] and [[jaundice]].
*   The degree of haemolysis varies greatly among affected individuals; some may have well-compensated disease, while others suffer from severe, life-threatening anaemia.

**Diagnosis**
*   Diagnosis requires the direct measurement of pyruvate kinase activity in the red blood cells.
*   It presents as a normocytic anaemia without a positive direct Coombs test (DAT).

**Management**
*   **Supportive Care**: Severe cases may require frequent red blood cell transfusions to maintain adequate haemoglobin levels.
*   **Surgical Intervention**: Patients with significant disease often show a highly beneficial response to [[splenectomy]], which removes the primary site of red cell destruction. 
*   **Supplementation**: [[Folic Acid|Folic acid]] requirements are increased due to the high turnover of red cells and must be supplemented.

---

### [[Glucose-6-Phosphate Dehydrogenase Deficiency]] (G6PD Deficiency)
While technically a defect of the hexose monophosphate pathway rather than main glycolysis, glucose-6-phosphate dehydrogenase deficiency is routinely grouped with glycolytic defects as it is the most common red blood cell enzyme abnormality worldwide, causing episodic or chronic haemolysis.

**Epidemiology and Genetics**
*   It is inherited as an **X-linked recessive trait**, meaning it primarily affects males, while females are usually asymptomatic carriers.
*   Highest incidence is found in individuals originating from Africa, Asia, Oceania, and Southern Europe. 
*   Over 300 variants exist; the G-6-PD A variant is found in 10–15% of African-Americans, while the G-6-PD Mediterranean and G-6-PD Canton variants affect Caucasian and Asian populations, respectively. 
*   The trait is believed to provide a selective advantage by increasing resistance to [[Malaria|falciparum malaria]].

**Pathophysiology**
*   [[Glucose-6-phosphate dehydrogenase|G6PD]] is critical for generating reducing power (via NADPH) to protect RBCs against oxidant stress. 
*   Deficient cells exposed to oxidative triggers suffer irreversible oxidative damage to haemoglobin, leading to precipitation of proteins and subsequent intravascular haemolysis.

**Clinical Features**
*   **Acute Haemolytic Anaemia**: Most patients are asymptomatic until exposed to an exogenous oxidant stressor (drugs, infections, or toxins). This triggers sudden haemolysis presenting with pallor, jaundice, and the passage of dark red or brown urine due to haemoglobinuria.
*   **Favism**: A specific severe reaction caused by the ingestion of fava beans (broad beans), especially when eaten raw; this reaction can be particularly severe in children.
*   **Neonatal Presentation**: In the neonatal period, infants may present with severe jaundice putting them at risk for [[Pre-Hepatic Jaundice|kernicterus]], even in the absence of significant active haemolysis (the jaundice is often of hepatic origin).

**Diagnosis**
*   Suspect in any child presenting with a **Coomb's negative haemolytic anaemia** associated with a recent drug ingestion or infection. 
*   **[[Myelophthisic Anemia#Peripheral Blood Smear|Peripheral Blood Smear]]**: May reveal Heinz bodies (precipitated haemoglobin) and bite cells during acute haemolytic episodes.
*   **Confirmation**: Specific diagnosis is made via spectrophotometric enzyme measurements determining the activity of G6PD in the blood.

**Management**
*   There is no specific cure; management revolves entirely around the **avoidance of known oxidative triggers**. 
*   In acute, severe haemolytic crises, supportive care with blood transfusions may be required.

**Table: Common Drugs and Agents to Avoid in G6PD Deficiency**
| Drug Class / Category | Specific Agents |
| :--- | :--- |
| **[[Antimalarial drugs]]** | [[Primaquine]], Pamaquine, [[Quinine]], [[Chloroquine]] |
| **Antibiotics (Sulphonamides)** | Sulphanilamide, Sulphapyridine, Sulphamethoxazole, Salazopyrin |
| **Other Antibacterial Drugs** | Septrin (Co-trimoxazole), [[Dapsone]], [[Nitrofurantoin]], Nalidixic acid |
| **Miscellaneous Toxins/Agents** | Naphthalene (mothballs), Menadione (Vitamin K analogue), Methylene blue, Rasburicase |

*Mnemonic for common G6PD triggers: **"S-P-A-N-D"***
*   **S**ulphonamides
*   **P**rimaquine / Antimalarials
*   **A**nalgesics (some NSAIDs, historically aspirin in high doses, though less strictly avoided than others)
*   **N**itrofurantoin / Nalidixic acid / Naphthalene
*   **D**apsone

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
