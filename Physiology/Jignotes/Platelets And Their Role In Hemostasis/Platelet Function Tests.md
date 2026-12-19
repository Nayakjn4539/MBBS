---
status: pending
tags: []
subject: Physiology
topic: Platelets And Their Role In Hemostasis
up: 467
---

# Platelet Function Tests

Platelet function tests are essential laboratory investigations used to evaluate the integrity of primary hemostasis and to detect defects in the formation of the temporary hemostatic plug. These tests assess both the quantity and the functional capability of platelets.

#### 1. Platelet Count
*   **Purpose:** Measures the total number of circulating platelets to rule out quantitative defects like [[Drug Induced Thrombocytopenia|thrombocytopenia]].
*   **Normal Range:** 1.5–4 lakhs/mm³ (150,000–400,000/mm³) of blood.
*   **Critical Count:** A count of less than 50,000/mm³ is considered the critical platelet count. Below this level, spontaneous bleeding can occur, and there is a significant prolongation of the bleeding time.
*   **Clinical Significance:** While not routinely ordered in basic checkups, it is an absolute necessity for assessing the integrity of hemostatic mechanisms and diagnosing any bleeding disorder.

#### 2. Bleeding Time (BT)
*   **Purpose:** An in vivo test that assesses both platelet number and platelet function in forming a temporary hemostatic plug following a minor standardized vascular injury.
*   **Methods and Normal Values:**
    *   **[[Duke method]]:** 1 to 5 minutes.
    *   **[[Ivy method]]:** 5 to 11 minutes.
*   **Clinical Significance:** A prolonged bleeding time with a normal platelet count highly suggests a qualitative platelet defect (e.g., [[von Willebrand disease]] or medication effect like aspirin).

#### 3. Capillary Fragility Test 
*   **Purpose:** Measures the ability of the capillaries to withstand increased pressure and stress. It helps identify capillary weakness or functional platelet defects.
*   **Procedure:** A blood pressure cuff is applied over the subject's arm and inflated to a maximum pressure of 100 mm Hg. The pressure is maintained for about 5 minutes.
*   **Interpretation:** 
    *   **Normal:** 0 to 10 petechiae (tiny red/purple hemorrhagic spots) appear in the forearm.
    *   **Abnormal:** The appearance of more than 10 petechiae indicates increased fragility of the vascular endothelium or inadequate platelet function.

#### 4. Platelet Adhesiveness Test
*   **Purpose:** Evaluates the ability of platelets to stick to non-endothelial, foreign surfaces (a reflection of platelet adhesion).
*   **Procedure:** Blood is drawn and passed through a specialized glass bead column. The number of platelets retained in the column is measured.
*   **Normal Range:** 75% to 95% of platelet retention.
*   **Clinical Significance:** This test is highly sensitive but relatively nonspecific; it yields abnormal results in several platelet functional disorders.

#### 5. Platelet Aggregation Test
*   **Purpose:** Evaluates the ability of platelets to clump together ([[Platelets|platelet aggregation]]) in response to specific chemical agonists (like ADP, collagen, epinephrine, or ristocetin).
*   **Clinical Significance:** Used to pinpoint specific qualitative defects in the platelet membrane receptors or intracellular signaling pathways.

---

### Summary of Platelet Function Tests

| Test Name | Major Parameter Assessed | Normal Value / Range |
| :--- | :--- | :--- |
| **Platelet Count** | Absolute platelet quantity | 150,000–400,000/mm³ |
| **Bleeding Time (Duke)** | In vivo plug formation | 1 to 5 minutes |
| **Bleeding Time (Ivy)** | In vivo plug formation | 5 to 11 minutes |
| **Capillary Fragility Test** | Capillary strength & platelet support | 0 to 10 petechiae |
| **Platelet Adhesiveness Test** | Adhesion to foreign surfaces | 75% to 95% retention |

> [!warning] Diagram Alert
> Flowchart illustrating the step-by-step diagnostic approach to a patient with a suspected bleeding disorder, starting from Platelet Count and Bleeding Time down to specific Aggregation and Adhesiveness tests

---

**Mnemonic for Platelet Function Tests:**
To remember the tests for the temporary hemostatic plug, think of **"P-C-B-A-A"** (**P**latelets **C**an **B**leed, **A**ggregate, & **A**dhere):
*   **P** = **Platelet count**
*   **C** = **Capillary fragility test**
*   **B** = **Bleeding time**
*   **A** = **Platelet aggregation test**
*   **A** = **Platelet adhesiveness test**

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
