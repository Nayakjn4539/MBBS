---
status: pending
tags: []
subject: Pathology
topic: Red Blood Cell And Bleeding Disorders
up: 510
---


# Hemophilia B (Christmas Disease)

**Hemophilia B**, historically known as **[[Hemophilia B|Christmas disease]]**, is a severe, inherited **bleeding disorder** characterized by a genetic deficiency or dysfunction of **[[Coagulation Cascade)\|Factor IX]]**. 

### Etiology and Genetics
*   **Inheritance Pattern**: It is an **X-linked recessive disorder**. 
*   **Affected Population**: Due to its genetic linkage, it predominantly affects males, while females act as carriers and rarely manifest severe disease.
*   **Cause**: It is caused by mutations in the gene responsible for synthesizing **Factor IX**, leading to decreased blood levels or functional impairment.

### Pathophysiology
*   **Factor IX** is a critical plasma protein involved in the **[[Hemostasis#Intrinsic Pathway|intrinsic pathway]]** of the **coagulation cascade**. 
*   A deficiency halts the normal enzymatic reactions required to convert prothrombin to thrombin, thereby preventing the formation of a stable **[[Coagulation Cascade)|fibrin clot]]** for secondary hemostasis.
*   Primary hemostasis (platelet plug formation) remains entirely normal, which defines the specific clinical bleeding patterns seen in the disease. 

> [!warning] Diagram Alert
> schematic representation of the intrinsic coagulation pathway highlighting the role of factor ix

### Clinical Features
Clinically, **Hemophilia B** is virtually indistinguishable from **[[Hemophilia A]]**. The severity of the symptoms correlates inversely with the level of functional **Factor IX** in the patient's plasma. 
*   **Hemarthrosis**: Spontaneous and severe bleeding into major joints (knees, elbows, ankles), which can cause crippling deformities over time.
*   **Intramuscular hematomas**: Massive deep tissue bleeding.
*   **Surgical and Traumatic Bleeding**: Life-threatening, prolonged hemorrhage following minor trauma, tooth extractions, circumcisions, or major surgeries.
*   **Mucocutaneous Bleeding**: Large **[[Hemorrhagic Disorders|ecchymoses]]** (bruises) are common, though superficial petechiae are rare.

### Laboratory Diagnosis
The diagnostic workup relies on screening coagulation profiles followed by specific factor assays.

*   **Bleeding time (BT)**: Normal, because platelet function is unaffected.
*   **Platelet count**: Normal.
*   **Prothrombin time (PT)**: Normal, because the extrinsic pathway is intact.
*   **Activated partial thromboplastin time (APTT)**: Prolonged/Increased, reflecting the intrinsic pathway defect.
*   **Clotting time (CT)**: Prolonged.
*   **Specific Factor Assays**: **Factor IX levels** are markedly decreased. **Factor VIII levels** will be strictly normal (which differentiates it from Hemophilia A).

| Test | Result in Hemophilia B |
| :--- | :--- |
| **Bleeding time** | Normal |
| **Platelet count** | Normal |
| **Prothrombin time** | Normal |
| **Activated partial thromboplastin time** | Prolonged |
| **Factor VIII assay** | Normal |
| **Factor IX assay** | Decreased |

### Treatment and Management
*   **Replacement Therapy**: The primary treatment is the infusion of **recombinant Factor IX** or **Factor IX concentrate** to restore hemostatic levels.
*   **[[Blood|Fresh frozen plasma]] (FFP)**: Can be infused if specific concentrates are unavailable, as it contains all coagulation factors.
*   *Note*: **Cryoprecipitate** is *not* used for **Hemophilia B** because it specifically lacks **Factor IX**.
*   **Complications of Therapy**:
    *   **Inhibitor Development**: Patients may develop **alloantibodies** (inhibitors) against the transfused **Factor IX**, neutralizing the therapy and making bleeding harder to control.
    *   **Transfusion-transmitted Infections**: Historically, plasma-derived therapies carried a risk of transmitting **[[Hepatitis virus]]** or **[[Human immunodeficiency virus]]** (HIV). 
    *   **[[Thrombosis]]**: Excessive replacement therapy with plasma-enriched concentrates may inadvertently over-activate the coagulation system, causing **thrombosis** or **[[embolism]]**.

*Mnemonic to remember Hemophilia types:*
*   **Hemophilia A** = Factor **Eigh**t (8)
*   **Hemophilia B** = Factor **Nine** (9) -> "Be-Nine" (Benign)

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
