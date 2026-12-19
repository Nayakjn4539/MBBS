---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 712
---

# Thrombotic Microangiopathies

### Thrombotic Microangiopathies (TMAs) of the Kidney

Thrombotic microangiopathies encompass a spectrum of clinical syndromes characterized by the formation of microvascular thrombi within capillaries and arterioles, leading to microangiopathic hemolytic anemia (MAHA), consumptive [[Drug Induced Thrombocytopenia|thrombocytopenia]], and ischemic organ damage, particularly affecting the kidneys and the [[central nervous system]].

#### Pathophysiology and Core Mechanisms
The fundamental pathologic event is endothelial cell injury and activation, which triggers widespread intravascular thrombosis. 
* As red blood cells pass through these partially occluded and narrowed microvascular channels, they are subjected to extreme shear stress.
* This mechanical destruction leads to the formation of fragmented red cells known as schistocytes or helmet cells.
* The ongoing formation of fibrin thrombi rapidly consumes [[platelets]], leading to thrombocytopenia. 

> [!warning] Diagram Alert
> Pathophysiologic flowchart of Thrombotic Microangiopathies showing endothelial injury, subsequent microvascular thrombus formation, mechanical shearing of passing red blood cells, and resulting target organ ischemia

#### Major Clinical Syndromes

**1. [[Hemolytic Uremic Syndrome]] (HUS)**
Primarily affects children and is the most common cause of [[acute renal failure]] in the pediatric age group. Renal involvement is the dominant feature.
* **Typical HUS (Epidemic/Diarrhea-associated):** Strongly associated with gastrointestinal infection by Shiga-like toxin-producing bacteria, most notably **Escherichia coli O157:H7**. The toxin directly damages the renal endothelial cells.
* **Atypical HUS:** Non-epidemic form not associated with diarrhea. Caused by inherited mutations or acquired autoantibodies leading to dysregulation of the alternative complement pathway (e.g., Factor H deficiency), causing uncontrolled complement-mediated endothelial damage.

**2. [[Thrombotic Thrombocytopenic Purpura]] (TTP)**
Typically affects adults and is characterized by a prominent central nervous system involvement, although renal manifestations also occur. 
* **Pathogenesis:** Caused by a deficiency or acquired autoantibody against **ADAMTS-13**, a specific metalloproteinase. 
* **Mechanism:** Normally, ADAMTS-13 cleaves ultra-large von Willebrand factor (vWF) multimers. Without this enzyme, these massive vWF multimers accumulate in plasma and promote spontaneous, widespread platelet aggregation and microthrombi formation.

**3. Disseminated Intravascular Coagulation (DIC)**
A secondary complication of obstetric emergencies, sepsis, or advanced malignancies resulting in systemic activation of the coagulation cascade, widespread fibrin deposition, and subsequent depletion of coagulation factors.

#### Clinical Presentation

To easily remember the classic presentation of TMAs (specifically TTP), use the following mnemonic:

> **Mnemonic: FAT RN** 
> * **F**ever
> * **A**nemia (Microangiopathic hemolytic anemia)
> * **T**hrombocytopenia (petechiae, purpura, bleeding)
> * **R**enal abnormalities (More prominent in Hemolytic Uremic Syndrome)
> * **N**eurological abnormalities (More prominent in Thrombotic Thrombocytopenic Purpura)

*(Note: While the full pentad is classically taught for TTP, many patients present with only a triad of MAHA, thrombocytopenia, and organ dysfunction).*

#### Morphology of Renal Lesions

* **Gross Pathology:** 
  * The kidneys may be normal-sized or slightly enlarged. 
  * The cortical surface often shows tiny petechial hemorrhages, occasionally described as a flea-bitten kidney.
  * In severe cases, extensive ischemia can lead to renal cortical necrosis.
* **Microscopic Pathology:**
  * **Glomeruli:** Capillary loops are thickened and occluded by characteristic fibrin thrombi and aggregated platelets. 
  * **[[Blood Vessels]]:** Afferent arterioles and interlobular arteries show fibrinoid necrosis and intimal hyperplasia (an "onion-skin" appearance in chronic/healing phases).
  * **Renal Tubules:** Ischemic changes leading to [[Acute kidney Injury|acute tubular necrosis]] (ATN) and the presence of hyaline casts or pigmented casts (due to hemoglobinuria).

> [!warning] Diagram Alert
> Microscopic cross-section of a renal glomerulus showing capillary loops occluded by pink, amorphous fibrin thrombi, alongside fragmented schistocytes

#### Laboratory Diagnosis

Accurate laboratory evaluation is crucial for distinguishing between the different forms of TMAs and guiding immediate therapy.

| Parameter | Thrombotic Thrombocytopenic Purpura (TTP) | Hemolytic Uremic Syndrome (HUS) | Disseminated Intravascular Coagulation (DIC) |
| :--- | :--- | :--- | :--- |
| **[[Myelophthisic Anemia#Peripheral Blood Smear\|Peripheral Blood Smear]]** | Prominent schistocytes | Prominent schistocytes | Prominent schistocytes |
| **Platelet Count** | Markedly decreased | Decreased | Decreased |
| **[[Abnormalities of Coagulation\|Prothrombin Time]] (PT)** | Normal | Normal | **Prolonged** |
| **[[Activated Partial Thromboplastin Time\|Activated Partial Thromboplastin Time]] (aPTT)** | Normal | Normal | **Prolonged** |
| **Fibrin Degradation Products / D-dimer** | Normal / mildly elevated | Normal / mildly elevated | **Markedly elevated** |
| **Specific Defect** | Severe ADAMTS-13 deficiency | Shiga-toxin or Complement mutation | Systemic activation of coagulation |

**Other Supporting Hematological Findings:**
* **Hemolysis markers:** Increased serum lactate dehydrogenase (LDH), increased [[Bilirubin Metabolism|unconjugated bilirubin]], and decreased serum haptoglobin.
* **Urinalysis:** [[Hematuria]], [[proteinuria]], and occasionally hemoglobinuria.
* **Renal Function Tests:** Elevated blood urea nitrogen (BUN) and serum creatinine (marked elevation in HUS).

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
