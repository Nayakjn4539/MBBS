---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 952
---

# Paget Disease - Osteitis Deformans

# Overview and Definition

Paget disease of bone, also known as osteitis deformans, is an osteolytic and osteosclerotic bone disease of uncertain etiology. First described by Sir James Paget in 1877, this condition is characterized by a localized process involving one or more bones, but it does not involve the entire skeleton. It predominantly affects males over 50 to 60 years of age.

# Etiopathogenesis

The exact cause of the disease remains obscure, but several factors have been strongly implicated:

*   **Viral Infection:** Evidence suggests a slow-virus infection caused by a paramyxovirus (such as [[respiratory syncytial virus]] or [[measles]]) within the [[osteoclasts]]. The virus-infested osteoclasts release [[Cytokines|IL-6]], which induces massive osteoclastic recruitment and leads to severe bone resorption.
*   **Genetic Susceptibility:** An autosomal dominant inheritance pattern is proposed, driven by the observation of a 7 to 10-fold higher disease prevalence among first-degree relatives. The susceptibility gene is located on chromosome 18q and encodes for RANK (receptor activator of nuclear factor-κB), a member of the tumour necrosis factor family.

# Classification and Sites of Involvement

Depending on the number of bones involved, Paget disease is classified into two forms. 

| Feature | Monostotic form | Polyostotic form |
| :--- | :--- | :--- |
| **Bone Involvement** | Involves only a single bone. | Involves multiple bones. |
| **Clinical Presentation** | Usually asymptomatic; often discovered incidentally via radiologic examination. | More widespread; produces bone pain, fractures, and skeletal deformities. |
| **Common Sites** | Tibia, pelvis, femur, skull, and vertebra. | Vertebrae, pelvis, femur, skull, sacrum, and tibia. |

# Clinical Features

Patients may remain asymptomatic, but symptomatic individuals present with distinctive skeletal and systemic manifestations:
*   **Bone pain:** Frequently caused by microfractures within the weakened bone.
*   **Skeletal Deformities:** 
    *   **Increasing hat size:** Commonly reported as the skull is frequently affected and enlarges.
    *   **Leontiasis ossea:** Marked bone overgrowth of the craniofacial skeleton.
    *   **Platybasia:** Flattening of the base of the skull due to the weakened, softened bone.
*   **Fractures:** Patients classically present with "chalkstick type" fractures in the long bones. 
*   **Joint Complications:** Severe secondary [[osteoarthritis]] can develop due to bone deformities and altered weight-bearing mechanics.
*   **Malignant Transformation:** Occasionally, the disease may undergo sarcomatous transformation into highly malignant tumors (e.g., [[osteosarcoma]]).

# Laboratory Findings

*   **[[Alkaline phosphatase]]:** Serum levels are characteristically and markedly elevated due to prominent osteoblastic activity.
*   **[[Calcium]] and [[Phosphorus]]:** Serum calcium levels are typically normal to high.

# Pathological Stages and Morphology

> [!warning] Diagram Alert
> Flowchart illustrating the three sequential stages of Paget disease: initial osteoclastic resorption, mixed osteolytic-osteoblastic phase, and final osteosclerotic phase showing mosaic pattern

The disease evolves through three distinct, sequential histopathologic stages:

1.  **Initial osteolytic stage (Osteoclastic stage):** Characterized by profound bone resorption driven by an increased number of abnormally large, bizarre osteoclasts.
2.  **Mixed osteolytic-osteoblastic stage:** There is a chaotic imbalance between the laying down of new bone by [[osteoblasts]] and ongoing resorption by osteoclasts. The mineralization of this newly laid osteoid matrix significantly lags behind its production.
3.  **Osteoblastic stage (Sclerotic stage):** The end result is thick, sclerotic bone that is structurally unsound and fractures easily. 
    *   *Microscopic Hallmark:* A pathognomonic **mosaic pattern** of lamellar bone (created by haphazardly arranged osteoid seams or cement lines) is fully developed during this final stage.

***

**Mnemonic to remember key features of Paget Disease:** **PAGET**
*   **P** – **Polyostotic** and monostotic variants exist.
*   **A** – **Alkaline phosphatase** levels are markedly elevated.
*   **G** – **Giant osteoclasts** mediate the initial lytic phase.
*   **E** – **Enlarged hat size** due to overgrowth of the skull.
*   **T** – **Thick sclerotic bone** ultimately forms a pathognomonic mosaic pattern.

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
