---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 714
---

# Atypical Hemolytic Uremic Syndrome

### Atypical Hemolytic Uremic Syndrome (aHUS)

*(Disclaimer: The provided sources primarily detail typical Hemolytic Uremic Syndrome and general microangiopathic processes. Specific genetic and complement-mediated details regarding Atypical HUS are drawn from external medical expertise and should be independently verified.)*

**Atypical Hemolytic Uremic Syndrome** (aHUS) is a rare, life-threatening, progressive genetic disorder characterized by complement-mediated thrombotic microangiopathy (TMA). It predominantly affects the kidney and leads to severe organ damage.

#### Classic Triad of Hemolytic Uremic Syndrome
Regardless of the subtype (typical or atypical), the presentation is defined by a classic clinical triad:
1.  **Microangiopathic hemolytic anemia** (MAHA)
2.  **Thrombocytopenia**
3.  **[[Acute renal failure]]**

---

#### Aetiopathogenesis

**Typical HUS vs. Atypical HUS**
*   **Typical HUS:** Primarily occurs in children and is usually caused by an infection with **Escherichia coli serotype 0157:H7** (Shiga toxin-producing E. coli). 
*   **Atypical HUS (aHUS):** Not driven by Shiga toxin *(external information)*. It is driven by genetic mutations in the **alternative complement pathway** (e.g., mutations in Complement Factor H, Factor I, Membrane Cofactor Protein). This leads to uncontrolled complement activation.

**Mechanism of Vascular Injury**
*   The uncontrolled complement activation (in aHUS) or Shiga toxin (in typical HUS) triggers massive **endothelial injury**.
*   This injury at the **arteriole-capillary junctions** leads to the activation and consumption of **[[platelets]]**.
*   The ultimate result is the widespread formation of **microthrombi** (fibrin and platelet-rich clots) occluding the microvasculature.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of atypical hemolytic uremic syndrome from alternative complement pathway dysregulation to endothelial injury platelet activation and microthrombi formation in renal vessels

---

#### Morphological Features

**Gross Pathology**
*   The kidneys may appear pale with patchy areas of hemorrhage.
*   In severe cases, **renal cortical necrosis** may develop due to widespread ischemic infarction of the renal parenchyma.

**Microscopic Pathology (Kidney Biopsy)**
*   **Glomeruli:** Show features of **thrombotic microangiopathy**. Capillary loops are narrowed or occluded by **fibrin thrombi**.
*   **Blood Vessels:** Arterioles demonstrate fibrinoid necrosis and intimal swelling. 
*   **Interstitium & Tubules:** Ischemic changes, including [[Acute kidney Injury|acute tubular necrosis]], may be observed secondary to the upstream microvascular occlusion.

**Peripheral Blood Smear**
The mechanical damage to red blood cells as they are forced through narrowed, thrombus-filled microvessels results in characteristic morphological changes:
*   **Schistocytes**
*   **Helmet cells**
*   **Fragmented red cells**

---

#### Clinical Features & Diagnosis

Unlike typical HUS, which frequently presents with a prodrome of bloody diarrhea, aHUS can present insidiously or abruptly at any age without a diarrheal prodrome *(external information)*.

**Laboratory Findings:**
*   **Hematology:** Decreased [[hemoglobin]] (anemia) and decreased platelet count.
*   **Blood Smear:** Presence of schistocytes and fragmented red cells.
*   **Biochemistry:** 
    *   Markedly elevated serum creatinine and blood urea nitrogen indicating acute renal failure.
    *   Signs of [[Pre-Hepatic Jaundice|intravascular hemolysis]]: Elevated [[lactate dehydrogenase]], increased indirect [[Bilirubin\|serum bilirubin]], and decreased haptoglobin.

**Differential Diagnosis Table**

| Feature | Typical HUS | Atypical HUS (aHUS) | TTP |
| :--- | :--- | :--- | :--- |
| **Primary Trigger** | Escherichia coli serotype 0157:H7 | Genetic complement pathway dysregulation | ADAMTS-13 mutation |
| **Prodrome** | Bloody diarrhea | Often none (or non-specific trigger) | None |
| **Dominant Organ** | Kidney | Kidney | Brain / CNS |
| **Patient Age** | Predominantly children | Any age | Usually adults |

---

#### Mnemonics for Recall

To remember the classic triad of HUS/aHUS, remember that microthrombi make the kidney an **ART** piece:
*   **A** - **[[Definition and Classification of Anemia|Anemia]]** (Microangiopathic hemolytic type)
*   **R** - **Renal failure** (Acute)
*   **T** - **Thrombocytopenia**

To differentiate between TTP and HUS, use the classic pentad mnemonic **FAT RN**:
*   **F**ever
*   **A**nemia
*   **T**hrombocytopenia
*   **R**enal features (Dominant in **HUS**)
*   **N**eurological features (Dominant in **TTP**)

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
