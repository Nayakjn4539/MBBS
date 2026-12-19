---
status: pending
tags: []
subject: Pathology
topic: Red Blood Cell And Bleeding Disorders
up: 505
---

# Hemolytic Uremic Syndrome

### **Hemolytic Uremic Syndrome (HUS)**

**Definition and Overview**
Hemolytic uremic syndrome (HUS) is a serious disorder characterized by the formation of microthrombi in the microvasculature, leading to the mechanical destruction of red blood cells. It is one of the major causes of microangiopathic hemolytic anemia (MAHA) and primarily occurs in children. 

**Etiology and Pathogenesis**
*   **Causative Organisms:** HUS is most commonly caused by an infection with **Escherichia coli serotype O157:H7** or **[[Shigella]]**.
*   **Mechanism of Injury:**
    1.  The pathogenic bacteria release Shiga-like toxins into the bloodstream.
    2.  These toxins cause severe endothelial injury, particularly at the arteriole-capillary junctions of target organs like the kidneys.
    3.  The endothelial damage triggers the localized activation and consumption of [[platelets]], leading to the formation of widespread microthrombi.
    4.  As normal red blood cells squeeze through these narrowed and partially occluded blood vessels, they undergo mechanical trauma and shear stress.
    5.  This physical shearing results in [[Pre-Hepatic Jaundice|intravascular hemolysis]] and the production of fragmented red cells known as schistocytes.

**Clinical Features**
Patients with HUS classically present with a distinct **Clinical Triad**:
1.  **Microangiopathic hemolytic anemia**: Resulting from the physical fragmentation of RBCs.
2.  **Thrombocytopenia**: Caused by the massive consumption of circulating platelets incorporated into the microthrombi.
3.  **[[Acute renal failure]]**: Caused by the occlusion of the renal microvasculature by thrombi, leading to ischemic damage to the kidneys.

*(Note: While HUS shares features with [[Thrombotic Thrombocytopenic Purpura]] (TTP), which presents with a pentad including neurological abnormalities and fever, HUS is predominantly distinguished by the severity of its **renal abnormalities**).*

**Laboratory Findings**
*   **[[Myelophthisic Anemia#Peripheral Blood Smear|Peripheral Blood Smear]]**: The diagnostic hallmark is the presence of numerous **fragmented red cells** or **schistocytes** (often appearing as helmet cells, burr cells, or triangular cells). Polychromasia and nucleated red blood cells may be observed due to compensatory erythroid hyperplasia.
*   **Platelet Count**: Markedly decreased, confirming thrombocytopenia.
*   **RBC Parameters**: Decreased [[hemoglobin]] and hematocrit confirming anemia.
*   **Markers of Intravascular Hemolysis**:
    *   Increased serum unconjugated bilirubin (jaundice).
    *   Increased [[lactate dehydrogenase]] (LDH).
    *   Decreased serum haptoglobin.
    *   Presence of hemoglobinuria and hemosiderinuria.
*   **[[Renal Function Tests]]**: Elevated blood urea/blood urea nitrogen (BUN) and serum creatinine, reflecting acute renal impairment.
*   **Coagulation Profile**: Unlike in Disseminated Intravascular Coagulation (DIC), the [[Abnormalities of Coagulation|prothrombin time]] (PT) and activated partial thromboplastin time (APTT) in HUS are typically normal.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of HUS starting from E. coli O157:H7 infection to the release of Shiga-like toxins, endothelial injury, microthrombi formation, and the resulting clinical triad of MAHA, thrombocytopenia, and acute renal failure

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
