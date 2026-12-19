---
status: pending
tags: []
subject: Dermatology
topic: Vascular Disorders
up: 165
---
# Thrombotic Thrombocytopenic Purpura and HUS)

### Overview of Primary Thrombotic Vasculopathies
Both [[Thrombotic Thrombocytopenic Purpura]] (TTP) and [[Hemolytic Uremic Syndrome]] (HUS) belong to a group of non-inflammatory vascular disorders known as vasculopathies. In a vasculopathy, the primary pathological process is intravascular thrombosis typically caused by an underlying hypercoagulable state. Because these conditions alter cutaneous blood flow and compromise vessel competence, they frequently present with cutaneous signs such as livedo racemosa, retiform purpura, petechiae, and skin ulceration. 

> [!warning] Diagram Alert
> flowchart comparing the pathogenesis of vasculitis (inflammation leading to thrombosis) versus vasculopathy (primary thrombosis leading to secondary inflammation)

---

### Thrombotic Thrombocytopenic Purpura (TTP)

#### Pathogenesis
The underlying cause of TTP is a congenital or acquired deficiency of the vWF-cleaving protease, known as ADAMTS13. 
*   Normally, [[Platelets\|von Willebrand factor]] (vWF) is secreted by [[Mechanisms maintining Fluidity of Blood|endothelial cells]] as long multimers.
*   These long multimers are supposed to be cleaved into smaller monomers by ADAMTS13 before being released into the circulation.
*   In the absence of functional ADAMTS13, unusually large vWF multimers circulate and extend from the surface of the microvasculature.
*   [[Platelets]] readily adhere to these uncleaved multimers and the endothelial cell surface, leading to widespread microvascular thrombosis.

#### Clinical and Laboratory Findings
*   **Hematologic abnormalities:** Patients present with microangiopathic hemolytic anemia and [[Drug Induced Thrombocytopenia|thrombocytopenia]]. 
*   **Laboratory markers:** Tests typically show a decreased hematocrit, decreased platelets, an elevated [[lactate dehydrogenase]] (LDH), and elevated indirect bilirubin. 
*   **Histopathology:** Skin biopsies demonstrate hemorrhage and fibrin occlusion of vessels. A notable lack of [[inflammation]] helps distinguish it from true [[vasculitis]].
*   **Cutaneous signs:** Cutaneous manifestations may include [[Hemorrhagic Disorders|purpura]] and petechiae.

> **Mnemonic for TTP Lab Findings:**
> Remember the acronym **HALT**:
> **H**ematocrit (decreased)
> **A**nemia (Microangiopathic hemolytic)
> **L**DH (elevated)
> **T**hrombocytopenia

#### Management and Prognosis
*   A delay in the diagnosis of TTP can lead to a mortality rate as high as 90%. 
*   The presence of microangiopathic hemolytic anemia and thrombocytopenia without an obvious alternative cause (such as disseminated intravascular coagulation) provides sufficient justification to initiate empiric therapy immediately. 
*   First-line management heavily relies on therapeutic plasma exchange. 
*   Salvage therapies for severe or acquired cases include [[splenectomy]], [[cyclophosphamide]], and the anti-CD20 monoclonal antibody [[rituximab]]. 

---

### Hemolytic Uremic Syndrome (HUS)

#### Pathogenesis
HUS is divided into typical and atypical (familial) variants, both of which center around endothelial damage and unchecked complement activation.
*   **Typical HUS:** The pathogenic mechanism involves endothelial damage triggered directly by a bacterial toxin (such as the Shiga-toxin produced by *Escherichia coli* O104:H4). This is followed by robust complement activation on the endothelial surface.
*   **Atypical HUS:** This form is driven by genetic or acquired defects leading to complement activation via the alternative pathway (specifically through C3b) directly on endothelial surfaces.
*   **Vascular consequences:** In both forms, affected vessels become thickened, endothelial cells detach, and the vascular lumen narrows until it is occluded by platelet thrombi. 

#### Clinical and Laboratory Findings
*   **Renal Disease:** Renal insufficiency occurs in all patients and represents the absolute hallmark of HUS. The renal vessels are uniquely vulnerable because their subendothelial membrane is exposed to complement-mediated damage. 
*   **Systemic Symptoms:** Unlike many other infectious or inflammatory conditions, [[fever]] is usually absent in HUS. 
*   **Cutaneous and Neurologic signs:** Neurologic involvement is generally unusual in HUS, but it can present alongside cutaneous findings like retiform purpura and petechiae.

#### Management and Prognosis
*   **Atypical HUS Treatments:** Medical therapy often includes [[Topical and Systemic Corticosteroids|corticosteroids]], [[azathioprine]], [[vincristine]], [[mycophenolate mofetil]] (MMF), and rituximab. 
*   **Targeted Biologicals:** Eculizumab, a terminal complement inhibitor, is highly effective in halting the complement-mediated destruction seen in atypical HUS.
*   **Surgical Options:** The role of [[kidney transplantation]] remains unclear due to a high rate of disease recurrence and subsequent loss of the renal graft. The likelihood of a successful transplant outcome is heavily dependent on the specific mutation type the patient carries.

---

### Comparative Summary Table

| Feature | Thrombotic Thrombocytopenic Purpura (TTP) | Hemolytic Uremic Syndrome (HUS) |
| :--- | :--- | :--- |
| **Primary Pathophysiology** | Deficiency of ADAMTS13 leading to uncleaved vWF multimers. | Toxin-induced or alternative pathway complement activation causing endothelial damage. |
| **Hallmark Organ Involvement** | Widespread microvascular thrombosis. | Universal renal insufficiency due to vulnerable renal vessels. |
| **Fever** | Can be present (part of systemic illness). | Usually absent. |
| **Key Cutaneous Findings** | Purpura, petechiae, and [[Hemorrhagic Disorders\|ecchymoses]]. | Retiform purpura and petechiae. |
| **Key Laboratory Markers** | Elevated lactate dehydrogenase, elevated indirect bilirubin, decreased hematocrit. | Markers of microangiopathic hemolytic anemia and thrombocytopenia. |
| **Targeted Therapy** | Plasma exchange, rituximab, cyclophosphamide, splenectomy. | Eculizumab, corticosteroids, mycophenolate mofetil. |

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
