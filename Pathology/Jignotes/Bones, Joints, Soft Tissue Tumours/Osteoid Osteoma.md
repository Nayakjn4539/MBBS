---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 957
---

# Osteoid Osteoma

### Definition and Overview
Osteoid Osteoma is a well-demarcated benign tumor originating from [[osteoblasts]], which are cells responsible for producing [[osteoid]]. This tumor is classically characterized by a central radiolucent core (the nidus) surrounded by a thick rim of reactive bone. 

### Epidemiology
*   **Age:** Predominantly occurs in young adults and children who are less than 25 years of age. 
*   **Gender:** More commonly seen in males than in females. 

### Clinical Presentation
*   **Pain Profile:** Patients classically present with highly localized bone pain that tends to be worse at night. 
*   **Relief with Medication:** A hallmark diagnostic feature is that the pain dramatically resolves with the administration of [[aspirin]] or other NSAIDs. 

### Anatomical Location
*   **Target Bones:** The tumor characteristically arises in the cortex of long bones. 
*   **Specific Sites:** The femur and the tibia are among the most frequently affected sites. 

> [!warning] Diagram Alert
> illustration of a long bone showing a cortical radiolucent nidus surrounded by dense sclerotic reactive bone

### Radiologic Features
*   Imaging classically reveals a small bony mass, usually measuring less than 2 cm (often less than 1 cm) in diameter. 
*   The lesion features a central radiolucent core known as the nidus. 
*   The nidus is sharply demarcated and is surrounded by an intense zone of dense sclerotic bone (representing reactive bone formation). 

### Histopathology (Microscopic Features)
*   **Nidus Architecture:** The core lesion consists of randomly interconnecting trabeculae of woven bone and osteoid. 
*   **Cellular Components:** These bony trabeculae are prominently rimmed by benign, plump osteoblasts. 
*   **Stroma:** The intervening space between the trabeculae is filled with a highly vascularised connective tissue stroma. 
*   **Additional Cells:** The stroma may also contain scattered multinucleated giant cells. 
*   **Progression:** Over time, the osteoid trabeculae can become progressively mineralized and calcified. 

### Mnemonic for Osteoid Osteoma
***O.S.T.E.O.***
*   **O** - **O**steoblasts forming **O**steoid (Cellular origin)
*   **S** - **S**mall size (Usually < 2 cm)
*   **T** - **T**ubular/Long bones (Cortex of femur/tibia)
*   **E** - **E**ased by Aspirin/NSAIDs (Classic pain relief)
*   **O** - **O**steosclerosis (Dense reactive bone surrounding the nidus)

### Differential Diagnosis: Osteoid Osteoma vs. Osteoblastoma
While Osteoid Osteoma and [[Osteoblastoma]] share virtually identical histological features, they can be differentiated based on their clinical and radiological profiles. 

| Feature | Osteoid Osteoma | Osteoblastoma |
| :--- | :--- | :--- |
| **Size** | Small, usually < 2 cm (often < 1 cm) | Larger, usually > 2 cm |
| **Location within Bone** | Cortex of long bones | Medulla of vertebrae, ribs, ilium, and long bones |
| **Pain Characteristics** | Severe, localized night pain | Painless or dull ache |
| **Response to Salicylates** | Resolves with aspirin/NSAIDs | Not relieved by NSAIDs |
| **Bone Reaction** | Intense surrounding reactive bone formation | Absence of prominent reactive bone formation |
| **Age Group** | Younger patients (< 25 years) | Tends to affect slightly older patients |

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
