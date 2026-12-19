---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 972
---

# Juvenile Idiopathic Arthritis

*(Note: The provided sources specifically detail the features of Adult Still's disease, which is explicitly classified as **Adult juvenile rheumatoid arthritis**. Information regarding the classical pediatric variants of Juvenile Idiopathic Arthritis is not present in the sources; therefore, the standard medical context surrounding the pediatric form has been supplemented. You may want to independently verify the supplemented pediatric information, while the specific manifestations listed below are directly sourced from the provided text.)*

### Overview of Juvenile Idiopathic Arthritis and Adult Still's Disease

**Juvenile Idiopathic Arthritis (JIA)**, historically referred to as **Juvenile Rheumatoid Arthritis**, encompasses a group of idiopathic chronic inflammatory joint disorders presenting in childhood. 

When the systemic-onset variant of this disease presents in an older demographic, it is specifically termed **Adult Still's disease** (also known as **Adult juvenile rheumatoid arthritis**). It is a rare systemic autoinflammatory disease characterized by a classic triad of spiking fevers, joint pain, and a characteristic rash, accompanied by profound systemic inflammatory laboratory markers.

> [!warning] Diagram Alert
> Flowchart illustrating the systemic pathogenesis, clinical presentation triad, and corresponding laboratory markers of Adult juvenile rheumatoid arthritis (Still's disease)

### Clinical Presentation and Clues

The clinical manifestations of Adult juvenile rheumatoid arthritis are highly systemic and extend far beyond joint involvement. Patients typically present with the following classical clinical clues:

*   **Double quotidian fever**: A highly characteristic fever pattern featuring two distinct high temperature spikes per day (typically returning to normal between spikes). 
*   **Arthralgia**: Severe joint pain that can be debilitating and may progress to frank destructive arthritis over time.
*   **[[Anterior Uveitis|Uveitis]]** and **Eye pain**: Inflammatory involvement of the uveal tract of the eye, which can present with significant pain and requires prompt ophthalmologic evaluation.
*   **Headache**: A common accompanying neurological symptom during severe inflammatory flare-ups.
*   **Adenopathy**: Widespread enlargement of lymph nodes mimicking infectious or lymphoproliferative disorders.
*   **[[Spleenomegaly and Hypersplenism#Splenomegaly|Splenomegaly]]**: Enlargement of the spleen due to systemic macrophage and lymphoid hyperactivation.

### Laboratory Pointers

The laboratory profile in Adult Still's disease reflects a state of massive, uncontrolled systemic inflammation. Key laboratory pointers include:

*   **Marked [[leukocytosis]]**: A significantly elevated white blood cell count, often with a neutrophil predominance, mimicking a severe bacterial infection.
*   **Markedly raised ESR (ESR)**: A non-specific but highly sensitive marker of profound acute-phase response.
*   **Raised serum ferritin**: A massively elevated ferritin level is considered a hallmark diagnostic pointer for this condition and correlates with disease activity.
*   **Raised [[alkaline phosphatase]]**: Elevated levels of this enzyme can indicate hepatic or bony involvement driven by systemic inflammation.

### Summary of Diagnostic Findings

| Category | Key Findings |
| :--- | :--- |
| **Clinical Signs** | Double quotidian fever, arthralgia, uveitis, eye pain, headache |
| **Organomegaly** | Adenopathy, splenomegaly |
| **Haematology** | Marked leukocytosis, markedly raised erythrocyte sedimentation rate |
| **Biochemistry** | Raised serum ferritin, raised alkaline phosphatase |

### Easy-to-Remember Mnemonic

To remember the classic clinical and laboratory features of **Adult Still's disease** / **Adult juvenile rheumatoid arthritis**, use the mnemonic **"STILL HAS FEVER"**:

*   **S** - **Splenomegaly**
*   **T** - Tall white cell count (Marked **leukocytosis**)
*   **I** - Inflammatory markers up (Raised **erythrocyte sedimentation rate**)
*   **L** - Lymph **adenopathy**
*   **L** - Liver/bone enzyme up (Raised **alkaline phosphatase**)
*   **HAS** - **Headache**, **Arthralgia**, **Serum ferritin** (raised)
*   **FEVER** - **Double quotidian fever** & Eye signs (**uveitis** / **eye pain**)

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
